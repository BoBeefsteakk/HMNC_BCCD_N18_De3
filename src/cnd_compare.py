"""R2 (T029) — So sánh mô hình với dự báo chính thức của CND và các mô hình cơ sở (Đỗ Minh Huấn).

Khối chấm: R2 (0,25 điểm), Câu hỏi nghiên cứu 1, mục 6.3 của báo cáo.
Chức năng:
  - Tính đủ các chỉ số theo tuần và trung bình các tuần: MAPE (%), MAE (MWh), RMSE (MWh),
    sai số đỉnh tuần, sai số đáy tuần, sai số năng lượng tuần (MWh và %) theo [7].
  - Tính 3 mô hình cơ sở quy định của đề trên cùng các tuần đánh giá:
      (1) du_bao_cnd: dự báo điều độ tuần của CND đã căn thời điểm (`config.CND_SHIFT_HOURS`)
      (2) co_so_tre_336: phụ tải cùng giờ cách đây 336 giờ (`config.BASELINE_LAG_HOURS`)
      (3) co_so_tb_tuan_2_4: trung bình cùng giờ các tuần thứ 2, 3, 4 trước (`config.FEATURE_LAGS_HOURS`)
  - Tính chỉ số kỹ năng `Skill = 1 - MAPE(mô hình) / MAPE(cơ sở)` và số tuần tốt hơn CND.
  - Hỗ trợ cả tập kiểm định (`val`, phát triển) và hai tập kiểm tra (`test_a`, `test_b` — CHỈ mở
    khi `final=True` qua `guards.open_test_set(final)` do Phi chạy ở B9.1).

Cách dùng:
    python -m src.cnd_compare           # chỉ chạy trên val (26 tuần), lưu bảng 6_3 và 6_4
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

from . import config, data_prep, evaluate, features, guards, mlp, optim_linear

CND_KEY = "du_bao_cnd"
LAG336_KEY = "co_so_tre_336"
AVG24_KEY = "co_so_tb_tuan_2_4"
BEST_MLP_CFG_IDX = 6  # ((64, 64, 32), "sigmoid", "xavier") — cấu hình tốt nhất trên val từ T013


def skill_score(mape_model: float, mape_baseline: float) -> float:
    """Chỉ số kỹ năng = 1 - MAPE(mô hình) / MAPE(cơ sở) (docs/CONVENTIONS.md mục 4)."""
    if mape_baseline <= 0.0:
        raise ValueError("mape_baseline phải dương để tính chỉ số kỹ năng")
    return float(1.0 - float(mape_model) / float(mape_baseline))


def weekly_metrics(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    week_idx: np.ndarray,
) -> pd.DataFrame:
    """Tính MAPE, MAE, RMSE và sai số đỉnh/đáy/năng lượng cho TỪNG tuần (theo [7])."""
    y_t = np.asarray(y_true, dtype=np.float64).ravel()
    y_p = np.asarray(y_pred, dtype=np.float64).ravel()
    w_arr = np.asarray(week_idx).ravel()
    if not (len(y_t) == len(y_p) == len(w_arr)):
        raise ValueError("y_true, y_pred và week_idx phải cùng độ dài")
    if len(y_t) == 0:
        raise ValueError("Dữ liệu đánh giá rỗng")
    if np.any(~np.isfinite(y_t)) or np.any(~np.isfinite(y_p)):
        raise ValueError("y_true hoặc y_pred chứa NaN/Inf")
    if np.any(y_t <= 0.0):
        raise ValueError("y_true phải dương để tính MAPE")

    rows: list[dict] = []
    for w in np.unique(w_arr):
        m = w_arr == w
        yt = y_t[m]
        yp = y_p[m]
        diff = yt - yp
        abs_diff = np.abs(diff)
        peak_t, peak_p = float(np.max(yt)), float(np.max(yp))
        trough_t, trough_p = float(np.min(yt)), float(np.min(yp))
        energy_t, energy_p = float(np.sum(yt)), float(np.sum(yp))

        peak_err = abs(peak_t - peak_p)
        trough_err = abs(trough_t - trough_p)
        energy_err = abs(energy_t - energy_p)
        rows.append(
            {
                "week_idx": int(w),
                "so_gio": int(len(yt)),
                "mape_pct": float(100.0 * np.mean(abs_diff / yt)),
                "mae_mwh": float(np.mean(abs_diff)),
                "rmse_mwh": float(np.sqrt(np.mean(diff ** 2))),
                "sai_so_dinh_mwh": float(peak_err),
                "sai_so_dinh_pct": float(100.0 * peak_err / peak_t),
                "sai_so_day_mwh": float(trough_err),
                "sai_so_day_pct": float(100.0 * trough_err / trough_t),
                "sai_so_nang_luong_mwh": float(energy_err),
                "sai_so_nang_luong_pct": float(100.0 * energy_err / energy_t),
            }
        )
    return pd.DataFrame(rows)


def baseline_predictions(
    df_full: pd.DataFrame,
    target_mask: np.ndarray,
    cnd_df: pd.DataFrame | None = None,
    shift_hours: int = config.CND_SHIFT_HOURS,
) -> dict[str, np.ndarray]:
    """Tính 3 dự báo cơ sở của đề trên vùng `target_mask` từ chuỗi liên tục `df_full`."""
    mask = np.asarray(target_mask, dtype=bool)
    if len(mask) != len(df_full) or not mask.any():
        raise ValueError("target_mask không hợp lệ")

    s_target = df_full[config.TARGET_COL]
    lag336 = s_target.shift(config.BASELINE_LAG_HOURS).to_numpy(dtype=np.float64)[mask]
    avg24_cols = [s_target.shift(lag).to_numpy(dtype=np.float64)[mask] for lag in config.FEATURE_LAGS_HOURS]
    avg24 = np.mean(np.vstack(avg24_cols), axis=0)

    cnd_loaded = data_prep.load_cnd() if cnd_df is None else cnd_df
    aligned = data_prep.align_cnd(df_full.loc[mask], cnd_loaded, shift_hours=shift_hours)
    cnd_pred = aligned[data_prep.CND_COL].to_numpy(dtype=np.float64)

    preds = {
        CND_KEY: cnd_pred,
        LAG336_KEY: lag336,
        AVG24_KEY: avg24,
    }
    for name, arr in preds.items():
        if np.any(~np.isfinite(arr)):
            raise ValueError(f"Mô hình cơ sở '{name}' có giá trị thiếu/NaN trên tập đánh giá")
    return preds


def compare_models(
    y_true: np.ndarray,
    predictions: dict[str, np.ndarray],
    week_idx: np.ndarray,
    cnd_key: str = CND_KEY,
    lag336_key: str = LAG336_KEY,
    avg24_key: str = AVG24_KEY,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """So sánh mọi mô hình trong `predictions` trên cùng các tuần đánh giá.

    Trả về `(summary_df, weekly_df)`:
      - `summary_df`: trung bình các tuần cho từng mô hình + Skill Score + số tuần tốt hơn CND.
      - `weekly_df`: chi tiết từng tuần cho từng mô hình + cờ `tot_hon_cnd`.
    """
    if cnd_key not in predictions:
        raise KeyError(f"predictions phải chứa khóa dự báo CND '{cnd_key}'")

    per_model_weekly: dict[str, pd.DataFrame] = {}
    for name, y_pred in predictions.items():
        df_w = weekly_metrics(y_true, y_pred, week_idx)
        df_w.insert(0, "mo_hinh", name)
        per_model_weekly[name] = df_w

    cnd_weekly_mape = per_model_weekly[cnd_key].set_index("week_idx")["mape_pct"]
    mape_cnd_avg = float(cnd_weekly_mape.mean())
    mape_336_avg = float(per_model_weekly[lag336_key]["mape_pct"].mean()) if lag336_key in per_model_weekly else np.nan
    mape_24_avg = float(per_model_weekly[avg24_key]["mape_pct"].mean()) if avg24_key in per_model_weekly else np.nan

    weekly_frames: list[pd.DataFrame] = []
    summary_rows: list[dict] = []

    for name, df_w in per_model_weekly.items():
        aligned_cnd = df_w["week_idx"].map(cnd_weekly_mape)
        better_mask = (df_w["mape_pct"] < aligned_cnd) if name != cnd_key else pd.Series(False, index=df_w.index)
        df_w = df_w.copy()
        df_w["mape_cnd_tuan_pct"] = aligned_cnd.to_numpy(dtype=np.float64)
        df_w["chenh_mape_vs_cnd_pct"] = df_w["mape_pct"] - df_w["mape_cnd_tuan_pct"]
        df_w["tot_hon_cnd"] = better_mask.astype(bool)
        weekly_frames.append(df_w)

        n_weeks = int(len(df_w))
        mape_avg = float(df_w["mape_pct"].mean())
        wins = int(better_mask.sum())
        summary_rows.append(
            {
                "mo_hinh": name,
                "so_tuan": n_weeks,
                "mape_pct": mape_avg,
                "mae_mwh": float(df_w["mae_mwh"].mean()),
                "rmse_mwh": float(df_w["rmse_mwh"].mean()),
                "sai_so_dinh_mwh": float(df_w["sai_so_dinh_mwh"].mean()),
                "sai_so_dinh_pct": float(df_w["sai_so_dinh_pct"].mean()),
                "sai_so_day_mwh": float(df_w["sai_so_day_mwh"].mean()),
                "sai_so_day_pct": float(df_w["sai_so_day_pct"].mean()),
                "sai_so_nang_luong_mwh": float(df_w["sai_so_nang_luong_mwh"].mean()),
                "sai_so_nang_luong_pct": float(df_w["sai_so_nang_luong_pct"].mean()),
                "skill_vs_cnd": skill_score(mape_avg, mape_cnd_avg),
                "skill_vs_tre_336": skill_score(mape_avg, mape_336_avg) if np.isfinite(mape_336_avg) else np.nan,
                "skill_vs_tb_tuan_2_4": skill_score(mape_avg, mape_24_avg) if np.isfinite(mape_24_avg) else np.nan,
                "so_tuan_tot_hon_cnd": wins,
                "ty_le_tuan_tot_hon_cnd_pct": float(100.0 * wins / n_weeks),
            }
        )

    summary_df = pd.DataFrame(summary_rows)
    weekly_df = pd.concat(weekly_frames, ignore_index=True)
    return summary_df, weekly_df


def _prepare_split_context(
    parts: dict[str, pd.DataFrame],
    split_name: str,
) -> tuple[pd.DataFrame, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Tạo chuỗi ngữ cảnh liên tục và ma trận đặc trưng (fit chỉ trên train) cho `split_name`."""
    if split_name == "val":
        order = ["train", "val"]
    elif split_name == "test_a":
        order = ["train", "val", "test_a"]
    elif split_name == "test_b":
        order = ["train", "val", "test_a", "test_b"]
    else:
        raise ValueError(f"split_name không hợp lệ: {split_name} (chỉ nhận 'val', 'test_a', 'test_b')")

    frames = []
    split_tags = []
    for key in order:
        part = parts[key].copy()
        frames.append(part)
        split_tags.append(np.full(len(part), key, dtype=object))
    df_full = pd.concat(frames, ignore_index=True)
    tags = np.concatenate(split_tags)

    tref = features.tref_grid(features.t_mean(parts["train"]), config.TREF_QUANTILES)
    feat_tbl = pd.concat([df_full[list(config.MODEL_BASE_COLS)], features.make_new_features(df_full, tref)], axis=1)

    X_all = feat_tbl.to_numpy(dtype=np.float64)
    y_all = df_full[config.TARGET_COL].to_numpy(dtype=np.float64)
    week_all = df_full["week_idx"].to_numpy()

    train_mask = (tags == "train") & (week_all >= config.WARMUP_WEEKS)
    eval_mask = tags == split_name

    X_tr, X_ev = evaluate.zscore_by_train(X_all[train_mask], X_all[eval_mask])
    return df_full, eval_mask, X_tr, y_all[train_mask], X_ev, y_all[eval_mask], week_all[eval_mask]


def fit_and_predict_models(
    X_tr: np.ndarray,
    y_tr: np.ndarray,
    X_ev: np.ndarray,
    seed: int,
) -> dict[str, np.ndarray]:
    """Huấn luyện mô hình tuyến tính Ridge và MLP (tự cài đặt) trên `train`, dự báo trên `X_ev`."""
    # 1. Hồi quy tuyến tính Ridge (nghiệm giải tích, cột 1 ở cuối theo CONVENTIONS mục 2)
    Z_tr_aug = np.column_stack([X_tr, np.ones(len(X_tr), dtype=np.float64)])
    Z_ev_aug = np.column_stack([X_ev, np.ones(len(X_ev), dtype=np.float64)])
    w_ridge = optim_linear.ridge_closed_form(Z_tr_aug, y_tr, config.B3_LAMBDA)
    y_hat_ridge = Z_ev_aug @ w_ridge

    # 2. Mạng MLP tự cài đặt với cấu hình tốt nhất đã chọn trên val ở T013
    hidden_layers, activation, init = config.B5_ARCH_CONFIGS[BEST_MLP_CFG_IDX]
    y_mean = float(np.mean(y_tr))
    y_std = float(np.std(y_tr))
    t_tr = ((y_tr - y_mean) / y_std)[:, None]
    net = mlp.MLP([X_tr.shape[1], *hidden_layers, 1], hidden=activation, init=init, seed=seed)
    net.fit(
        X_tr,
        t_tr,
        lr=config.B5_LR,
        epochs=config.B5_EPOCHS,
        batch_size=config.B5_BATCH_SIZE,
        optimizer="momentum",
        l2=config.B5_L2_GRID[0],
    )
    y_hat_mlp = np.ravel(net.predict(X_ev)) * y_std + y_mean

    return {
        "ridge_29_dac_trung": y_hat_ridge,
        "mlp_momentum": y_hat_mlp,
    }


def evaluate_split(
    split_name: str,
    seed: int | None = None,
    final: bool = False,
    extra_models: dict[str, np.ndarray] | None = None,
    check_lock: bool = True,
    lock_path: Path | None = None,
    include_low_load_note: bool = False,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Đánh giá R2 cho `val` (phát triển) hoặc `test_a`/`test_b` (chỉ khi `final=True`)."""
    if split_name in ("test_a", "test_b"):
        if not final:
            raise guards.TestSetLockError("Tập kiểm tra chỉ mở với cờ --final (đề mục 3.1d).")
        if check_lock:
            guards.open_test_set(final=final, lock_path=lock_path)

    s = config.get_seed() if seed is None else int(seed)
    raw = data_prep.load_raw()
    parts = data_prep.split_weeks(raw)
    cnd = data_prep.load_cnd()

    df_full, eval_mask, X_tr, y_tr, X_ev, y_ev, week_ev = _prepare_split_context(parts, split_name)
    preds = baseline_predictions(df_full, eval_mask, cnd_df=cnd)
    preds.update(fit_and_predict_models(X_tr, y_tr, X_ev, seed=s))
    if extra_models:
        preds.update(extra_models)

    summary_df, weekly_df = compare_models(y_ev, preds, week_ev)
    summary_df.insert(0, "tap", split_name)
    weekly_df.insert(0, "tap", split_name)

    if include_low_load_note:
        ref_med = float(parts["train"][config.TARGET_COL].median())
        normal_mask = y_ev >= config.LOW_LOAD_FRACTION * ref_med
        mape_no_low = []
        for name in summary_df["mo_hinh"]:
            mape_no_low.append(evaluate.weekly_mape(y_ev[normal_mask], preds[name][normal_mask], week_ev[normal_mask]))
        summary_df["mape_khong_tai_thap_pct"] = mape_no_low

    return summary_df, weekly_df


def run(seed: int, final: bool = False) -> None:
    """Chạy R2: mặc định chỉ trên `val` (lưu `6_3` và `6_4`); khi `final=True` mở tập test 1 lần."""
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    if not final:
        summary_val, weekly_val = evaluate_split(
            "val",
            seed=seed,
            final=False,
            include_low_load_note=True,
        )
        p_sum = config.TABLE_DIR / "6_3_cnd_compare_val.csv"
        p_wk = config.TABLE_DIR / "6_3b_cnd_compare_weekly_val.csv"
        summary_val.to_csv(p_sum, index=False, float_format="%.4f")
        weekly_val.to_csv(p_wk, index=False, float_format="%.4f")
        print("R2 (tập kiểm định val — 26 tuần):")
        cols = [
            "mo_hinh",
            "mape_pct",
            "mape_khong_tai_thap_pct",
            "rmse_mwh",
            "sai_so_dinh_mwh",
            "sai_so_day_mwh",
            "sai_so_nang_luong_pct",
            "skill_vs_cnd",
            "so_tuan_tot_hon_cnd",
        ]
        print(summary_val[cols].to_string(index=False))
        print(f"R2: Đã lưu {p_sum} và {p_wk}")
        return

    # Chạy cuối cùng (--final): mở khóa tập kiểm tra ĐÚNG MỘT LẦN rồi đánh giá cả test_a và test_b
    guards.open_test_set(final=True)
    sum_a, wk_a = evaluate_split("test_a", seed=seed, final=True, check_lock=False)
    sum_b, wk_b = evaluate_split("test_b", seed=seed, final=True, check_lock=False)
    sum_all = pd.concat([sum_a, sum_b], ignore_index=True)
    wk_all = pd.concat([wk_a, wk_b], ignore_index=True)
    p_sum = config.TABLE_DIR / "6_3_cnd_compare_test.csv"
    p_wk = config.TABLE_DIR / "6_3b_cnd_compare_weekly_test.csv"
    sum_all.to_csv(p_sum, index=False, float_format="%.4f")
    wk_all.to_csv(p_wk, index=False, float_format="%.4f")
    print(f"R2 (--final): Đã lưu {p_sum} và {p_wk}")


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="R2: So sánh mô hình với CND và mô hình cơ sở")
    ap.add_argument("--seed", type=int, default=None, help="mặc định lấy config.get_seed()")
    ap.add_argument("--final", action="store_true", help="chỉ bật khi chạy cuối cùng mở tập kiểm tra 1 lần")
    args = ap.parse_args()
    run(seed=config.get_seed() if args.seed is None else args.seed, final=args.final)
