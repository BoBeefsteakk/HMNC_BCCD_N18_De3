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


def bootstrap_ci(per_week, n_boot=config.BOOTSTRAP_ITERS, seed=None, level=config.BOOTSTRAP_CI):
    """CI phân vị cho trung bình các tuần: lấy lại mẫu THEO TUẦN (có hoàn lại) n_boot lần (B9.1)."""
    per_week = np.asarray(per_week, dtype=np.float64).ravel()
    rng = np.random.default_rng(config.get_seed() if seed is None else seed)
    means = per_week[rng.integers(0, len(per_week), size=(n_boot, len(per_week)))].mean(axis=1)
    tail = (1 - level) / 2
    return float(np.quantile(means, tail)), float(np.quantile(means, 1 - tail))


def per_week_mape(y, y_hat, week_idx):
    """MAPE (%) của từng tuần, theo thứ tự tuần tăng dần; trung bình của mảng này chính là weekly_mape."""
    y, y_hat, week_idx = (np.asarray(a).ravel() for a in (y, y_hat, week_idx))
    ape = np.abs(y - y_hat) / y
    return np.array([100 * ape[week_idx == w].mean() for w in np.unique(week_idx)])


def pca_k(Z_train, threshold=config.PCA_VAR_THRESHOLD):
    """Số thành phần chính nhỏ nhất có phương sai tích lũy >= threshold (tính trên train đã z-score)."""
    lam = features.pca(Z_train, Z_train.shape[1])["eigvals"]
    return int(np.searchsorted(np.cumsum(lam) / lam.sum(), threshold) + 1)


def filter_select(Z_train, label, k=config.SELECT_FILTER_K, corr_max=config.SELECT_CORR_MAX):
    """Chọn đặc trưng họ lọc, chỉ dùng train: xếp theo điểm Fisher (nhãn giờ cao điểm) giảm dần, bỏ đặc trưng có
    |r| > corr_max với một đặc trưng đã giữ, dừng khi đủ k. Trả chỉ số cột đã giữ theo thứ tự được chọn."""
    scores = np.array([features.fisher_score(Z_train[:, j], label) for j in range(Z_train.shape[1])])
    corr = np.nan_to_num(np.abs(np.corrcoef(Z_train, rowvar=False)))  # cột hằng: r không xác định, coi là 0
    kept = []
    for j in np.argsort(-scores, kind="stable"):
        if all(corr[j, i] <= corr_max for i in kept):
            kept.append(int(j))
        if len(kept) == k:
            break
    return kept


def feature_sets(data):
    """Bốn bộ đặc trưng của B6.5, mọi phép biến đổi chỉ học trên train. Trả dict tên -> (Z_tr, Z_va, mô tả)."""
    (X_tr, y_tr, _), (X_va, _, _) = data["train"], data["val"]
    cols = data["cot"]
    n_base = len(config.MODEL_BASE_COLS)
    Z_tr, Z_va = zscore_by_train(X_tr, X_va)
    weather = [cols.index(c) for c in config.WEATHER_COLS]  # PCA như mục 3.3: chỉ trên 12 biến thời tiết
    rest = [j for j in range(len(cols)) if j not in weather]
    k = pca_k(Z_tr[:, weather])
    res = features.pca(Z_tr[:, weather], k)
    P_tr, P_va = ((Z[:, weather] - res["mean"]) @ res["components"].T for Z in (Z_tr, Z_va))
    P_tr, P_va = np.column_stack([P_tr, Z_tr[:, rest]]), np.column_stack([P_va, Z_va[:, rest]])
    label = data_prep.peak_label(y_tr, np.ones(len(y_tr), dtype=bool))
    kept = filter_select(Z_tr, label)
    return {
        "(i) gốc": (Z_tr[:, :n_base], Z_va[:, :n_base], ", ".join(cols[:n_base])),
        "(ii) gốc + mới": (Z_tr, Z_va, f"{len(cols)} cột"),
        f"(iii) PCA thời tiết k = {k}": (P_tr, P_va, f"{k} thành phần chính thay 12 biến thời tiết, giữ "
                                         f"{len(rest)} cột còn lại"),
        "(iv) chọn lọc": (Z_tr[:, kept], Z_va[:, kept], ", ".join(cols[j] for j in kept)),
    }


def learning_curve(data, fractions=config.B65_LC_FRACTIONS):
    """Đường cong học (B6.5): ridge (B3) trên từng bộ đặc trưng, huấn luyện bằng phần tuần train GẦN val nhất
    (giữ thứ tự thời gian); MAPE train đo trên chính phần đã học, MAPE val đo trên toàn bộ val."""
    import pandas as pd

    (_, y_tr, w_tr), (_, y_va, w_va) = data["train"], data["val"]
    weeks = np.unique(w_tr)
    rows = []
    for name, (Z_tr, Z_va, _) in feature_sets(data).items():
        A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))
        for f in fractions:
            n_weeks = max(1, int(round(f * len(weeks))))
            m = w_tr >= weeks[-n_weeks]
            w = optim_linear.ridge_closed_form(A_tr[m], y_tr[m], config.B3_LAMBDA)
            rows.append({"bo_dac_trung": name, "so_chieu": Z_tr.shape[1], "ti_le_train": f, "so_tuan_train": n_weeks,
                         "so_mau_train": int(m.sum()), "mape_train_pct": weekly_mape(y_tr[m], A_tr[m] @ w, w_tr[m]),
                         "mape_val_pct": weekly_mape(y_va, A_va @ w, w_va)})
    return pd.DataFrame(rows)


def plot_learning_curve(table, path):
    """Hình 3.3: MAPE train (nét đứt) và val (nét liền) của ridge theo số tuần train, mỗi bộ đặc trưng một màu."""
    from matplotlib.figure import Figure

    fig = Figure(figsize=(8, 5), layout="constrained")
    ax = fig.subplots()
    for i, (name, g) in enumerate(table.groupby("bo_dac_trung", sort=False)):
        color = f"C{i}"
        ax.plot(g["so_tuan_train"], g["mape_val_pct"], "-o", color=color, label=f"{name}: val")
        ax.plot(g["so_tuan_train"], g["mape_train_pct"], "--", color=color, alpha=0.7, label=f"{name}: train")
    ax.set_xlabel("Số tuần train dùng để học (tuần gần val nhất)")
    ax.set_ylabel("MAPE theo tuần (%)")
    ax.set_title("Đường cong học của ridge (B3) trên bốn bộ đặc trưng")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, ncol=2)
    fig.savefig(path, dpi=120)


def feature_set_comparison(seed=None):
    """B6.5: cùng ridge (B3) và cùng MLP (bảng 5.4) trên bốn bộ đặc trưng; chỉ train/val.

    MAPE val: ridge tất định nên độ lệch chuẩn = 0; MLP chạy config.N_RUN_SEEDS hạt giống, báo trung bình ± độ lệch
    chuẩn (ddof = 1). CI 95%: bootstrap theo tuần trên MAPE từng tuần (MLP: trung bình qua các hạt giống)."""
    import pandas as pd
    from . import mlp

    seed = config.get_seed() if seed is None else seed
    data = model_tables()
    (_, y_tr, w_tr), (_, y_va, w_va) = data["train"], data["val"]
    y_mean, y_std = y_tr.mean(), y_tr.std()
    hidden, act, init = config.B65_MLP_CONFIG
    rows = []
    for name, (Z_tr, Z_va, desc) in feature_sets(data).items():
        A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))
        w = optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA)
        runs = {"ridge (B3)": [(A_tr @ w, A_va @ w)]}
        d = {"X_tr": Z_tr, "X_va": Z_va, "t_tr": ((y_tr - y_mean) / y_std)[:, None],
             "t_va": ((y_va - y_mean) / y_std)[:, None]}
        runs["MLP " + "-".join(map(str, hidden)) + " " + act] = []
        for s in config.get_run_seeds():
            net = mlp.MLP([Z_tr.shape[1], *hidden, 1], hidden=act, init=init, seed=s)
            net.fit(Z_tr, d["t_tr"], config.B5_LR, config.B5_EPOCHS, config.B5_BATCH_SIZE, optimizer="momentum",
                    X_val=Z_va, y_val=d["t_va"])
            runs[list(runs)[-1]].append(tuple(np.ravel(net.predict(Z)) * y_std + y_mean for Z in (Z_tr, Z_va)))
        for model, preds in runs.items():
            tr = [weekly_mape(y_tr, p_tr, w_tr) for p_tr, _ in preds]
            va_weeks = np.array([per_week_mape(y_va, p_va, w_va) for _, p_va in preds])
            va = va_weeks.mean(axis=1)
            lo, hi = bootstrap_ci(va_weeks.mean(axis=0), seed=seed)
            rows.append({
                "bo_dac_trung": name, "so_chieu": Z_tr.shape[1], "mo_hinh": model, "so_lan_chay": len(preds),
                "mape_train_pct": float(np.mean(tr)), "mape_val_pct": float(np.mean(va)),
                "do_lech_chuan_val": float(np.std(va, ddof=1)) if len(va) > 1 else 0.0,
                "ci95_duoi": lo, "ci95_tren": hi, "dac_trung": desc,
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
    b65 = feature_set_comparison(seed)
    b65.to_csv(config.TABLE_DIR / "3_7_so_sanh_bo_dac_trung.csv", index=False, float_format="%.4f")
    print(b65.drop(columns="dac_trung").to_string(index=False))
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    curve = learning_curve(model_tables())
    curve.to_csv(config.TABLE_DIR / "3_8_duong_cong_hoc.csv", index=False, float_format="%.4f")
    plot_learning_curve(curve, config.FIG_DIR / "3_3_duong_cong_hoc.png")
    raise NotImplementedError("B9: evaluate (R1 đã chạy)")
