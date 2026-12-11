"""Chỉ số đánh giá và tập kiểm tra (B1.1, B9, R2).

Chỉ số chính: MAPE theo giờ của từng tuần kiểm tra, lấy trung bình các tuần. Phụ: MAE, RMSE (MWh);
sai số đỉnh tuần, đáy tuần, năng lượng tuần [7]. Chỉ số kỹ năng = 1 - MAPE_mô_hình / MAPE_cơ_sở.
Được dùng scikit-learn để tính chỉ số (đề mục 2.4).

Hàm cần có:
  mape / mae / rmse (theo từng tuần, rồi trung bình tuần)
  skill_score(mape_model, mape_baseline)
  bootstrap_ci(per_week_errors, n_boot=config.BOOTSTRAP_ITERS, seed)  # CI 95% (config.BOOTSTRAP_CI), lấy lại mẫu THEO TUẦN (B9.1)
Tập kiểm tra: BẮT BUỘC đi qua src.guards.open_test_set(final) — chỉ mở một lần, ở cuối (đề mục 3.1d, 6.4).
"""
from __future__ import annotations

import numpy as np

from . import config, data_prep, features, guards, optim_linear


def weekly_mape(y, y_hat, week_idx) -> float:
    """MAPE (%): tính trung bình |y - y_hat| / y trong TỪNG tuần, rồi trung bình các tuần (CONVENTIONS mục 4)."""
    y = np.asarray(y, dtype=np.float64).ravel()
    y_hat = np.asarray(y_hat, dtype=np.float64).ravel()
    week_idx = np.asarray(week_idx).ravel()
    ape = np.abs(y - y_hat) / y
    per_week = [ape[week_idx == w].mean() for w in np.unique(week_idx)]
    return float(100 * np.mean(per_week))


def model_tables(extra_lags=()):
    """Bảng đặc trưng của train (đã bỏ tuần khởi động) và val. KHÔNG đọc tập kiểm tra.

    Cột: config.MODEL_BASE_COLS + đặc trưng mới của B6.2; extra_lags thêm cột L(h - lag) (chỉ dùng cho thí nghiệm rò rỉ).
    Trả dict {"train": (X, y, week_idx), "val": (X, y, week_idx), "cot": [tên cột]}; X, y còn ở thang gốc.
    """
    import pandas as pd

    parts = data_prep.split_weeks(data_prep.load_raw())
    # Nối train + val để đặc trưng trễ của val có đủ lịch sử
    df = pd.concat([parts["train"], parts["val"]], ignore_index=True)
    n_train = len(parts["train"])
    tref = features.tref_grid(features.t_mean(parts["train"]), config.TREF_QUANTILES)  # Tref chỉ từ train
    table = pd.concat([df[list(config.MODEL_BASE_COLS)], features.make_new_features(df, tref)], axis=1)
    for lag in extra_lags:
        table[f"ro_ri_tre_{lag}"] = df[config.TARGET_COL].shift(lag)

    y = df[config.TARGET_COL].to_numpy(dtype=np.float64)
    week = df["week_idx"].to_numpy()
    is_train = np.arange(len(df)) < n_train
    masks = {"train": is_train & (week >= config.WARMUP_WEEKS), "val": ~is_train}
    out = {name: (table.to_numpy(dtype=np.float64)[m], y[m], week[m]) for name, m in masks.items()}
    out["cot"] = list(table.columns)
    return out


def zscore_by_train(X_train, X_other):
    """Chuẩn hóa z-score bằng trung bình, độ lệch chuẩn của TRAIN; cột hằng giữ độ lệch 1 để không chia cho 0."""
    mean = X_train.mean(axis=0)
    std = X_train.std(axis=0)
    std = np.where(std == 0, 1.0, std)
    return (X_train - mean) / std, (X_other - mean) / std


def lag_table():
    """Bảng R1: mỗi đặc trưng của mô hình, độ trễ phụ tải nhỏ nhất và vì sao hợp lệ."""
    import pandas as pd

    info = features.new_feature_info(config.TREF_QUANTILES)
    need = guards.min_safe_lag()
    rows = []
    for name in [*config.MODEL_BASE_COLS, *info]:
        lag = info[name]["tre"] if name in info else None
        if lag is not None:
            ok = guards.is_lag_valid(lag)
            reason = f"trễ {lag} giờ >= {need} giờ nên giờ nào trong tuần dự báo cũng đã biết"
        elif name in config.WEATHER_COLS or name.startswith(("t_tb", "cdh_")):
            ok, reason = True, "không dùng phụ tải; thời tiết giả định dự báo hoàn hảo (hạn chế của dữ liệu)"
        else:
            ok, reason = True, "không dùng phụ tải; lịch biết trước"
        rows.append({"dac_trung": name, "tre_nho_nhat_gio": "" if lag is None else lag, "hop_le": ok, "vi_sao": reason})
    return pd.DataFrame(rows)


def leakage_experiment():
    """Bảng R1: cùng mô hình hồi quy ridge, có và không có đặc trưng rò rỉ; MAPE đo trên val."""
    import pandas as pd

    short, long = config.LEAK_LAGS_HOURS
    scenarios = [("sạch", ()), (f"thêm L(h−{long})", (long,)), (f"thêm L(h−{short})", (short,)),
                 ("thêm cả hai", (short, long))]
    rows = []
    for label, lags in scenarios:
        data = model_tables(extra_lags=lags)
        (X_tr, y_tr, w_tr), (X_va, y_va, w_va) = data["train"], data["val"]
        Z_tr, Z_va = zscore_by_train(X_tr, X_va)
        Z_tr = np.column_stack([Z_tr, np.ones(len(Z_tr))])  # cột 1 đặt cuối (CONVENTIONS)
        Z_va = np.column_stack([Z_va, np.ones(len(Z_va))])
        w = optim_linear.ridge_closed_form(Z_tr, y_tr, config.B3_LAMBDA)
        rows.append({
            "kich_ban": label,
            "hop_le": not lags,
            "so_dac_trung": len(data["cot"]),
            "mape_train_pct": weekly_mape(y_tr, Z_tr @ w, w_tr),
            "mape_val_pct": weekly_mape(y_va, Z_va @ w, w_va),
        })
    return pd.DataFrame(rows)


def run(seed: int, final: bool = False) -> None:
    """R1 (T015): ghi bảng độ trễ và thí nghiệm rò rỉ. B9 (tập kiểm tra) chưa cài đặt nên cuối hàm báo TODO."""
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    lags = lag_table()
    leak = leakage_experiment()
    lags.to_csv(config.TABLE_DIR / "6_1_do_tre_dac_trung.csv", index=False)
    leak.to_csv(config.TABLE_DIR / "6_2_thi_nghiem_ro_ri.csv", index=False, float_format="%.4f")
    print(leak.to_string(index=False))
    raise NotImplementedError("B9: evaluate (R1 đã chạy)")
