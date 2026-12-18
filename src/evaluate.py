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


# --- B4.4 (T027): perceptron so với tuyến tính (B3) và MLP (B5) trên cùng val -----------------------------------
def classification_scores(label, pred):
    """Chỉ số phân loại cho nhãn ±1 (lớp +1 = giờ cao điểm, chỉ khoảng 10 % số giờ nên báo thêm precision, recall, F1)."""
    label, pred = np.asarray(label).ravel(), np.asarray(pred).ravel()
    tp = int(np.sum((pred == 1) & (label == 1)))
    fp = int(np.sum((pred == 1) & (label == -1)))
    fn = int(np.sum((pred == -1) & (label == 1)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"ti_le_loi_pct": 100 * float(np.mean(pred != label)), "precision": precision, "recall": recall, "f1": f1}


def perceptron_loss_parts(w, Xa, label):
    """Hàm mất mát perceptron J_P = Σ_{i sai} −y_i·g_i (chia n), và số mẫu ĐÚNG nằm sát biên (0 < y·g < 1 sau khi
    chia g cho ‖w̃‖): J_P không phạt các mẫu này, còn bình phương sai số thì có (B4.4)."""
    g = Xa @ w
    margin = label * g
    near = margin / (np.linalg.norm(w) or 1.0)
    return {"j_p_tren_n": float(np.sum(-margin[margin <= 0]) / len(label)),
            "so_mau_dung_sat_bien": int(np.sum((near > 0) & (near < 1)))}


def _sign(v):
    """Dấu theo quy ước B4.1: g = 0 tính là sai nên gán −1 (không phải cao điểm)."""
    return np.where(np.ravel(v) > 0, 1, -1)


def perceptron_comparison(seed=None):
    """B4.4: cùng nhãn "giờ cao điểm" (ngưỡng từ train), cùng 29 đặc trưng z-score, đo trên val.

    Mô hình: PLA và Pocket (x̃ = (z, 1), w̃(0) = 0, duyệt cố định); ridge (B3) dự báo phụ tải rồi so với ngưỡng;
    ridge hồi quy thẳng lên nhãn ±1 (bình phương sai số làm hàm mất mát phân loại); MLP (B5, bảng 5.4) dự báo phụ tải
    rồi so với ngưỡng. Trả bảng và dữ liệu đã chuẩn bị (để vẽ vùng quyết định)."""
    import pandas as pd
    from . import mlp, perceptron

    seed = config.get_seed() if seed is None else seed
    data = model_tables()
    (X_tr, y_tr, _), (X_va, y_va, _) = data["train"], data["val"]
    thr = data_prep.peak_threshold(y_tr)
    lab_tr, lab_va = np.where(y_tr > thr, 1, -1), np.where(y_va > thr, 1, -1)
    Z_tr, Z_va = zscore_by_train(X_tr, X_va)
    A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))

    rows = []

    def add(name, loss, pred_va, extra=None):
        rows.append({"mo_hinh": name, "ham_mat_mat": loss, **classification_scores(lab_va, pred_va), **(extra or {})})

    epochs = config.PERCEPTRON_MAX_EPOCHS
    w_pla, _ = perceptron.pla(A_tr, lab_tr, max_epochs=epochs)
    w_pocket, _ = perceptron.pocket(A_tr, lab_tr, max_epochs=epochs)
    add("PLA (w cuối)", "J_P", _sign(A_va @ w_pla), perceptron_loss_parts(w_pla, A_va, lab_va))
    add("Pocket", "J_P + giữ w ít lỗi nhất", _sign(A_va @ w_pocket), perceptron_loss_parts(w_pocket, A_va, lab_va))
    w_lab = optim_linear.ridge_closed_form(A_tr, lab_tr.astype(float), config.B3_LAMBDA)
    add("ridge trên nhãn ±1", "bình phương sai số + L2", _sign(A_va @ w_lab), perceptron_loss_parts(w_lab, A_va, lab_va))
    w_load = optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA)
    add("ridge (B3) dự báo tải > ngưỡng", "bình phương sai số + L2 (trên MWh)", _sign(A_va @ w_load - thr))
    hidden, act, init = config.B65_MLP_CONFIG
    y_mean, y_std = y_tr.mean(), y_tr.std()
    net = mlp.MLP([Z_tr.shape[1], *hidden, 1], hidden=act, init=init, seed=seed)
    net.fit(Z_tr, ((y_tr - y_mean) / y_std)[:, None], config.B5_LR, config.B5_EPOCHS, config.B5_BATCH_SIZE,
            optimizer="momentum")
    add("MLP (B5) dự báo tải > ngưỡng", "bình phương sai số (trên tải chuẩn hóa)",
        _sign(np.ravel(net.predict(Z_va)) * y_std + y_mean - thr))
    table = pd.DataFrame(rows)
    table.insert(1, "so_dac_trung", Z_tr.shape[1])
    return table, {"Z_tr": Z_tr, "Z_va": Z_va, "lab_tr": lab_tr, "lab_va": lab_va, "cot": data["cot"]}


def decision_plane(prep, seed=None):
    """B4.4: Pocket và MLP phân loại (hồi quy lên nhãn ±1, lấy dấu) chỉ trên 2 đặc trưng config.B44_PLANE_FEATURES.
    Trả (các dòng bảng cho 2 mô hình 2 chiều, hàm dự đoán của từng mô hình, dữ liệu 2 chiều)."""
    from . import mlp, perceptron

    seed = config.get_seed() if seed is None else seed
    idx = [prep["cot"].index(c) for c in config.B44_PLANE_FEATURES]
    P_tr, P_va = prep["Z_tr"][:, idx], prep["Z_va"][:, idx]
    lab_tr, lab_va = prep["lab_tr"], prep["lab_va"]
    w, _ = perceptron.pocket(np.column_stack([P_tr, np.ones(len(P_tr))]), lab_tr, max_epochs=config.PERCEPTRON_MAX_EPOCHS)
    hidden, act, init = config.B65_MLP_CONFIG
    net = mlp.MLP([2, *hidden, 1], hidden=act, init=init, seed=seed)
    net.fit(P_tr, lab_tr.astype(float)[:, None], config.B5_LR, config.B5_EPOCHS, config.B5_BATCH_SIZE,
            optimizer="momentum")
    predict = {"Pocket": lambda P: _sign(np.column_stack([P, np.ones(len(P))]) @ w),
               "MLP": lambda P: _sign(net.predict(P))}
    name = " và ".join(config.B44_PLANE_FEATURES)
    rows = [{"mo_hinh": f"{m} (2 đặc trưng: {name})", "so_dac_trung": 2,
             "ham_mat_mat": "J_P + giữ w ít lỗi nhất" if m == "Pocket" else "bình phương sai số trên nhãn ±1",
             **classification_scores(lab_va, f(P_va))} for m, f in predict.items()]
    return rows, predict, (P_va, lab_va)


def plot_decision_plane(predict, val, path, seed=None):
    """Hình 4.5: vùng quyết định của Pocket (biên thẳng) và MLP (biên cong) trên 2 đặc trưng z-score, kèm giờ val."""
    from matplotlib.colors import ListedColormap
    from matplotlib.figure import Figure

    P_va, lab_va = val
    rng = np.random.default_rng(config.get_seed() if seed is None else seed)
    show = rng.choice(len(P_va), size=min(config.B44_PLOT_POINTS, len(P_va)), replace=False)
    lo, hi = P_va.min(axis=0) - 0.5, P_va.max(axis=0) + 0.5
    g0, g1 = (np.linspace(lo[j], hi[j], config.B44_GRID_POINTS) for j in range(2))
    G0, G1 = np.meshgrid(g0, g1)
    grid = np.column_stack([G0.ravel(), G1.ravel()])
    fig = Figure(figsize=(11, 4.8), layout="constrained")
    for ax, (name, f) in zip(fig.subplots(1, 2, sharey=True), predict.items()):
        ax.contourf(G0, G1, f(grid).reshape(G0.shape), levels=[-2, 0, 2], cmap=ListedColormap(["#dbe9f6", "#f7d9d4"]))
        for c, color, label in ((-1, "#2b6cb0", "giờ thường (−1)"), (1, "#c0392b", "cao điểm (+1)")):
            m = show[lab_va[show] == c]
            ax.scatter(P_va[m, 0], P_va[m, 1], s=6, color=color, alpha=0.6, label=label)
        ax.set_title(f"{name}: vùng đỏ = dự đoán cao điểm")
        ax.set_xlabel(f"{config.B44_PLANE_FEATURES[0]} (z-score)")
        ax.grid(alpha=0.3)
    fig.axes[0].set_ylabel(f"{config.B44_PLANE_FEATURES[1]} (z-score)")
    fig.axes[0].legend(fontsize=8, loc="upper left")
    fig.savefig(path, dpi=120)


def run_b44(seed=None):
    """B4.4: ghi bảng 4.7 (29 đặc trưng và 2 đặc trưng) và hình 4.5. Chỉ train/val."""
    import pandas as pd

    table, prep = perceptron_comparison(seed)
    rows, predict, val = decision_plane(prep, seed)
    table = pd.concat([table, pd.DataFrame(rows)], ignore_index=True)
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    table.to_csv(config.TABLE_DIR / "4_7_so_sanh_perceptron.csv", index=False, float_format="%.4f")
    plot_decision_plane(predict, val, config.FIG_DIR / "4_5_vung_quyet_dinh.png", seed)
    return table


# --- R3 (T030): sai số theo bối cảnh, điểm đổi cấu trúc, thích nghi (chỉ train/val) -------------------------------
DAY_KINDS = ("làm việc", "cuối tuần", "lễ")


def day_kind(times, holiday):
    """Loại ngày của từng giờ: lễ nếu cờ holiday bật, không thì cuối tuần nếu thứ Bảy/Chủ nhật, còn lại làm việc."""
    import pandas as pd

    times = pd.to_datetime(pd.Series(times)).reset_index(drop=True)
    weekend = (times.dt.dayofweek >= 5).to_numpy()
    return np.where(np.asarray(holiday) > 0, DAY_KINDS[2], np.where(weekend, DAY_KINDS[1], DAY_KINDS[0]))


def group_mape(y, y_hat, groups):
    """MAPE (%) theo nhóm: trung bình |y − ŷ|/y của các giờ trong nhóm (không qua tuần, vì nhóm cắt ngang tuần).
    Trả {nhóm: (số giờ, MAPE)} theo thứ tự nhóm xuất hiện đã sắp."""
    y, y_hat, groups = np.asarray(y, float), np.asarray(y_hat, float), np.asarray(groups)
    ape = 100 * np.abs(y - y_hat) / y
    return {g: (int(np.sum(groups == g)), float(ape[groups == g].mean())) for g in np.unique(groups)}


def change_point(series, min_seg=config.R3_MIN_SEGMENT_WEEKS):
    """Một điểm đổi cấu trúc: vị trí k chia chuỗi thành hai đoạn có trung bình riêng sao cho tổng bình phương độ lệch
    nhỏ nhất (mỗi đoạn >= min_seg phần tử). Trả (k, trung bình trước, trung bình sau); đoạn sau bắt đầu ở k."""
    x = np.asarray(series, float)
    best = None
    for k in range(min_seg, len(x) - min_seg + 1):
        sse = ((x[:k] - x[:k].mean()) ** 2).sum() + ((x[k:] - x[k:].mean()) ** 2).sum()
        if best is None or sse < best[0]:
            best = (sse, k)
    k = best[1]
    return k, float(x[:k].mean()), float(x[k:].mean())


def weighted_ridge(A, y, lam, weight):
    """Ridge có trọng số mẫu: cực tiểu (1/2n)Σ s_i (y_i − a_iᵀw)² + (λ/2)‖w‖² (không phạt hệ số tự do), với s chuẩn
    hóa có trung bình 1 để λ giữ cùng thang với ridge thường; s ≡ 1 thì trùng ridge_closed_form."""
    s = np.asarray(weight, float)
    s = np.sqrt(s / s.mean())
    return optim_linear.ridge_closed_form(A * s[:, None], y * s, lam)


def _r3_data():
    """Bảng đặc trưng (train, val) như model_tables, thêm thời điểm và cờ lễ của từng giờ val."""
    data = model_tables()
    val = data_prep.split_weeks(data_prep.load_raw())["val"]
    data["val_time"] = val[config.TIME_COL].to_numpy()
    data["val_holiday"] = val["holiday"].to_numpy()
    return data


def context_error_table(data, seed=None):
    """Bảng R3 (a): MAPE val của ridge (B3) và MLP (bảng 5.4) theo giờ trong ngày và loại ngày."""
    import pandas as pd
    from . import mlp

    seed = config.get_seed() if seed is None else seed
    (X_tr, y_tr, _), (X_va, y_va, _) = data["train"], data["val"]
    Z_tr, Z_va = zscore_by_train(X_tr, X_va)
    A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))
    preds = {"ridge (B3)": A_va @ optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA)}
    hidden, act, init = config.B65_MLP_CONFIG
    y_mean, y_std = y_tr.mean(), y_tr.std()
    net = mlp.MLP([Z_tr.shape[1], *hidden, 1], hidden=act, init=init, seed=seed)
    net.fit(Z_tr, ((y_tr - y_mean) / y_std)[:, None], config.B5_LR, config.B5_EPOCHS, config.B5_BATCH_SIZE,
            optimizer="momentum")
    preds["MLP (B5)"] = np.ravel(net.predict(Z_va)) * y_std + y_mean
    hours = pd.to_datetime(pd.Series(data["val_time"])).dt.hour.to_numpy()
    kinds = day_kind(data["val_time"], data["val_holiday"])
    rows = []
    for model, y_hat in preds.items():
        for dim, groups in (("loai_ngay", kinds), ("gio_trong_ngay", hours)):
            for g, (n, mape) in group_mape(y_va, y_hat, groups).items():
                rows.append({"mo_hinh": model, "chieu": dim, "nhom": g, "so_gio": n, "mape_pct": mape})
    return pd.DataFrame(rows)


def structural_change_table(data):
    """Bảng R3 (đổi cấu trúc): ridge học trên toàn train, phần dư trung bình theo tuần (MWh) trên train + val (tuần
    đánh số liên tục, tuần 0 là tuần train đầu tiên), và
    phụ tải trung bình tuần; mỗi chuỗi tìm một điểm đổi cấu trúc bằng change_point."""
    import pandas as pd

    (X_tr, y_tr, w_tr), (X_va, y_va, w_va) = data["train"], data["val"]
    Z_tr, Z_va = zscore_by_train(X_tr, X_va)
    A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))
    w = optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA)
    y = np.r_[y_tr, y_va]
    resid = y - np.r_[A_tr @ w, A_va @ w]
    first_val = int(w_tr.max()) + 1  # week_idx của val đếm lại từ 0: nối tiếp sau tuần train cuối
    week = np.r_[w_tr, w_va + first_val]
    weeks = np.unique(week)
    start = pd.Timestamp(data_prep.week_starts("train")[0])
    rows = []
    for name, values in (("phan_du_ridge_mwh", resid), ("phu_tai_tb_mwh", y)):
        series = np.array([values[week == k].mean() for k in weeks])
        k, before, after = change_point(series)
        rows.append({"chuoi": name, "tuan_doi_cau_truc": int(weeks[k]),
                     "ngay_bat_dau_tuan": (start + pd.Timedelta(weeks=int(weeks[k]))).date().isoformat(), "nam_trong_val": bool(weeks[k] >= first_val),
                     "tb_truoc": before, "tb_sau": after, "chenh_lech": after - before, "so_tuan": len(weeks)})
    return pd.DataFrame(rows)


def adaptation_table(data):
    """Bảng R3 (thích nghi): ridge (B3) với (1) toàn bộ train, (2) cửa sổ trượt N tuần gần val nhất,
    (3) trọng số mẫu giảm theo hàm mũ với chu kỳ bán rã H tuần (tính từ tuần train cuối). MAPE theo tuần trên val."""
    import pandas as pd

    (X_tr, y_tr, w_tr), (X_va, y_va, w_va) = data["train"], data["val"]
    Z_tr, Z_va = zscore_by_train(X_tr, X_va)
    A_tr, A_va = (np.column_stack([Z, np.ones(len(Z))]) for Z in (Z_tr, Z_va))
    last = w_tr.max()
    rows = []

    def add(kind, param, w, n):
        y_hat = A_va @ w
        rows.append({"cach": kind, "tham_so_tuan": param, "so_gio_hoc": n, "mape_val_pct": weekly_mape(y_va, y_hat, w_va),
                     "ci95_duoi": bootstrap_ci(per_week_mape(y_va, y_hat, w_va))[0],
                     "ci95_tren": bootstrap_ci(per_week_mape(y_va, y_hat, w_va))[1]})

    add("toàn bộ train", "", optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA), len(y_tr))
    for n_weeks in config.R3_WINDOW_WEEKS:
        m = w_tr > last - n_weeks
        add("cửa sổ trượt", n_weeks, optim_linear.ridge_closed_form(A_tr[m], y_tr[m], config.B3_LAMBDA), int(m.sum()))
    for half in config.R3_HALF_LIFE_WEEKS:
        weight = 0.5 ** ((last - w_tr) / half)
        add("trọng số mẫu gần", half, weighted_ridge(A_tr, y_tr, config.B3_LAMBDA, weight), len(y_tr))
    return pd.DataFrame(rows)


def run_r3(seed=None):
    """R3: ghi bảng 6.4 (MAPE theo nhóm), 6.5 (điểm đổi cấu trúc), 6.6 (thích nghi). Chỉ train/val; phần (a)/(b) của
    tập kiểm tra để T031 chạy cùng --final."""
    data = _r3_data()
    out = {"6_4_r3_mape_theo_nhom.csv": context_error_table(data, seed),
           "6_5_r3_doi_cau_truc.csv": structural_change_table(data),
           "6_6_r3_thich_nghi.csv": adaptation_table(data)}
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    for name, table in out.items():
        table.to_csv(config.TABLE_DIR / name, index=False, float_format="%.4f")
    return out


# --- B9.1 (T031): tập kiểm tra một lần, CI bootstrap theo tuần, R2 và R3 trên (a)/(b) ------------------------------
B91_METRICS = ("mape_pct", "mae_mwh", "rmse_mwh", "sai_so_dinh_mwh", "sai_so_dinh_pct", "sai_so_day_mwh",
               "sai_so_day_pct", "sai_so_nang_luong_mwh", "sai_so_nang_luong_pct")


def b91_context(splits):
    """Chuỗi train + val (+ test_a + test_b) nối liền để đặc trưng trễ có đủ lịch sử; Tref và z-score chỉ từ train.
    Trả dict: df (chuỗi nối), X_tr, y_tr, w_tr (tuần train, đã bỏ khởi động), eval {tập: (mask trên df, X đã z-score)}.
    Chỉ nối tới tập xa nhất trong `splits`, nên chạy thử với ("val",) không đụng tới dòng nào của tập kiểm tra."""
    import pandas as pd

    order = ("train", "val", *config.B91_TEST_SPLITS)
    last = max(order.index(s) for s in splits)
    parts = data_prep.split_weeks(data_prep.load_raw())
    df = pd.concat([parts[k] for k in order[:last + 1]], ignore_index=True)
    tag = np.concatenate([np.full(len(parts[k]), k, dtype=object) for k in order[:last + 1]])
    tref = features.tref_grid(features.t_mean(parts["train"]), config.TREF_QUANTILES)
    X = pd.concat([df[list(config.MODEL_BASE_COLS)], features.make_new_features(df, tref)], axis=1).to_numpy(np.float64)
    y = df[config.TARGET_COL].to_numpy(np.float64)
    week = df["week_idx"].to_numpy()
    tr = (tag == "train") & (week >= config.WARMUP_WEEKS)
    ctx = {"df": df, "y_tr": y[tr], "w_tr": week[tr], "eval": {}}
    for s in splits:
        m = tag == s
        ctx["X_tr"], X_ev = zscore_by_train(X[tr], X[m])
        ctx["eval"][s] = (m, X_ev)
    return ctx


def final_models(X_tr, y_tr, w_tr, seed=None):
    """Học một lần trên train các mô hình đã chốt: ridge 29 đặc trưng (B3), MLP momentum (cấu hình B65_MLP_CONFIG),
    ridge cửa sổ trượt và ridge trọng số mẫu gần (R3, tham số chọn trên val). Trả hàm X → {tên: dự báo MWh}."""
    from . import mlp

    seed = config.get_seed() if seed is None else seed
    A_tr = np.column_stack([X_tr, np.ones(len(X_tr))])
    last = w_tr.max()
    win = w_tr > last - config.B91_WINDOW_WEEKS
    weights = {
        "ridge_29_dac_trung": optim_linear.ridge_closed_form(A_tr, y_tr, config.B3_LAMBDA),
        f"ridge_cua_so_{config.B91_WINDOW_WEEKS}_tuan": optim_linear.ridge_closed_form(A_tr[win], y_tr[win], config.B3_LAMBDA),
        f"ridge_trong_so_{config.B91_HALF_LIFE_WEEKS}_tuan": weighted_ridge(
            A_tr, y_tr, config.B3_LAMBDA, 0.5 ** ((last - w_tr) / config.B91_HALF_LIFE_WEEKS)),
    }
    hidden, act, init = config.B65_MLP_CONFIG
    y_mean, y_std = y_tr.mean(), y_tr.std()
    net = mlp.MLP([X_tr.shape[1], *hidden, 1], hidden=act, init=init, seed=seed)
    net.fit(X_tr, ((y_tr - y_mean) / y_std)[:, None], config.B5_LR, config.B5_EPOCHS, config.B5_BATCH_SIZE,
            optimizer="momentum")

    def predict(X):
        A = np.column_stack([X, np.ones(len(X))])
        out = {name: A @ w for name, w in weights.items()}
        out["mlp_momentum"] = np.ravel(net.predict(X)) * y_std + y_mean
        return out

    return predict


def summary_from_weekly(weekly, seed=None):
    """Bảng tổng hợp từ bảng theo tuần (một dòng mỗi tập × mô hình): trung bình tuần của mọi chỉ số, CI 95% bootstrap
    theo tuần của MAPE, chỉ số kỹ năng so với CND / trễ 336 / trung bình tuần 2–4, số tuần tốt hơn CND."""
    import pandas as pd
    from . import cnd_compare as cc

    rows = []
    for (tap, model), g in weekly.groupby(["tap", "mo_hinh"], sort=False):
        lo, hi = bootstrap_ci(g["mape_pct"].to_numpy(), seed=seed)
        row = {"tap": tap, "mo_hinh": model, "so_tuan": len(g), **{c: g[c].mean() for c in B91_METRICS},
               "mape_ci95_duoi": lo, "mape_ci95_tren": hi}
        for key, col in ((cc.CND_KEY, "skill_vs_cnd"), (cc.LAG336_KEY, "skill_vs_tre_336"),
                         (cc.AVG24_KEY, "skill_vs_tb_tuan_2_4")):
            base = weekly[(weekly["tap"] == tap) & (weekly["mo_hinh"] == key)]["mape_pct"].mean()
            row[col] = cc.skill_score(row["mape_pct"], base)
        row["so_tuan_tot_hon_cnd"] = int(g["tot_hon_cnd"].sum())
        rows.append(row)
    return pd.DataFrame(rows)


def b91_tables(splits, seed=None):
    """Đánh giá mọi mô hình và mô hình cơ sở trên từng tập trong `splits`. Trả (tong_hop, theo_tuan, theo_gio, nhom):
    tong_hop có thêm dòng "test (a+b)" khi đủ hai giai đoạn; theo_gio là dự báo từng giờ (để phân tích lỗi sau này
    mà không phải mở lại tập kiểm tra); nhom là MAPE theo loại ngày và giờ trong ngày (R3 trên từng tập)."""
    import pandas as pd
    from . import cnd_compare as cc

    ctx = b91_context(splits)
    predict = final_models(ctx["X_tr"], ctx["y_tr"], ctx["w_tr"], seed)
    df = ctx["df"]
    weekly, hourly, groups = [], [], []
    for s in splits:
        mask, X_ev = ctx["eval"][s]
        part = df.loc[mask]
        y, week = part[config.TARGET_COL].to_numpy(np.float64), part["week_idx"].to_numpy()
        preds = {**cc.baseline_predictions(df, mask), **predict(X_ev)}
        _, wk = cc.compare_models(y, preds, week)
        weekly.append(wk.assign(tap=s))
        hourly.append(pd.DataFrame({"tap": s, "thoi_diem": part[config.TIME_COL].to_numpy(), "week_idx": week,
                                    "holiday": part["holiday"].to_numpy(), "y": y, **preds}))
        kinds = day_kind(part[config.TIME_COL].to_numpy(), part["holiday"].to_numpy())
        hours = part[config.TIME_COL].dt.hour.to_numpy()
        for model, y_hat in preds.items():
            for dim, g in (("loai_ngay", kinds), ("gio_trong_ngay", hours)):
                for key, (n, mape) in group_mape(y, y_hat, g).items():
                    groups.append({"tap": s, "mo_hinh": model, "chieu": dim, "nhom": key, "so_gio": n,
                                   "mape_pct": mape})
    weekly = pd.concat(weekly, ignore_index=True)
    summary = summary_from_weekly(weekly, seed)
    if all(s in splits for s in config.B91_TEST_SPLITS):
        both = weekly[weekly["tap"].isin(config.B91_TEST_SPLITS)].assign(tap="test (a+b)")
        summary = pd.concat([summary, summary_from_weekly(both, seed)], ignore_index=True)
    return summary, weekly, pd.concat(hourly, ignore_index=True), pd.DataFrame(groups)


def error_analysis(hourly, weekly, ref_median, model=config.B91_MAIN_MODEL):
    """6.6: các giờ và tuần sai lớn nhất của `model`, và đặc điểm của nhóm giờ sai lớn so với toàn tập.
    Không gán sẵn nguyên nhân (đề: nhóm nguyên nhân ghi sau khi nhìn dữ liệu); chỉ đo tỉ lệ các đặc điểm có thể giải
    thích: ngày lễ, ngày sát lễ, cuối tuần, giờ trưa, tải thấp bất thường (< LOW_LOAD_FRACTION × trung vị train),
    dự báo thấp hơn thực tế. Trả (gio, tuan, dac_diem)."""
    import pandas as pd
    from . import cnd_compare as cc

    h = hourly.copy()
    t = pd.to_datetime(h["thoi_diem"])
    day = t.dt.normalize()
    hol_day = h.groupby(day)["holiday"].transform("max").to_numpy() > 0
    hol_dates = set(day[hol_day])
    near = np.array([(d - pd.Timedelta(days=1)) in hol_dates or (d + pd.Timedelta(days=1)) in hol_dates
                     for d in day]) & ~hol_day
    lo, hi = config.B66_MIDDAY_HOURS
    h["loai_ngay"] = day_kind(t.to_numpy(), h["holiday"].to_numpy())
    h["gio"] = t.dt.hour
    h["sai_so_mwh"] = h["y"] - h[model]
    h["ape_pct"] = 100 * h["sai_so_mwh"].abs() / h["y"]
    h["ape_cnd_pct"] = 100 * (h["y"] - h[cc.CND_KEY]).abs() / h["y"]
    flags = {"ngày lễ": h["loai_ngay"].eq(DAY_KINDS[2]).to_numpy(), "sát ngày lễ (±1 ngày)": near,
             "cuối tuần": h["loai_ngay"].eq(DAY_KINDS[1]).to_numpy(),
             f"giờ {lo}–{hi}": h["gio"].between(lo, hi).to_numpy(),
             "tải thấp bất thường": (h["y"] < config.LOW_LOAD_FRACTION * ref_median).to_numpy(),
             "dự báo thấp hơn thực tế": (h["sai_so_mwh"] > 0).to_numpy()}
    top = h["ape_pct"].to_numpy().argsort()[::-1][:config.B66_TOP_HOURS]
    gio = h.iloc[top][["tap", "thoi_diem", "loai_ngay", "gio", "y", model, "sai_so_mwh", "ape_pct", "ape_cnd_pct"]]
    gio = gio.assign(**{f"co_{k}": v[top] for k, v in flags.items()}).rename(columns={model: "y_hat"})
    dac_diem = pd.DataFrame([{"dac_diem": k, "ti_le_trong_top_pct": 100 * v[top].mean(), "ti_le_toan_tap_pct": 100 * v.mean()}
                             for k, v in flags.items()])
    w = weekly[weekly["mo_hinh"] == model].copy()
    w["ngay_bat_dau_tuan"] = [str(data_prep.week_starts(s)[int(k)].date()) for s, k in zip(w["tap"], w["week_idx"])]
    bias = h.groupby(["tap", "week_idx"])["sai_so_mwh"].mean().rename("sai_so_tb_mwh").reset_index()
    tuan = (w.merge(bias, on=["tap", "week_idx"]).nlargest(config.B66_TOP_WEEKS, "mape_pct")
            [["tap", "week_idx", "ngay_bat_dau_tuan", "mape_pct", "mape_cnd_tuan_pct", "sai_so_tb_mwh",
              "sai_so_dinh_mwh", "sai_so_day_mwh"]])
    return gio.reset_index(drop=True), tuan.reset_index(drop=True), dac_diem


def paired_week_test(weekly, pairs=config.B92_PAIRS, seed=None):
    """Kiểm định ghép cặp theo tuần (B9.1, điểm khuyến khích): với mỗi cặp (A, B) và mỗi tập, d_w = MAPE_A(w) − MAPE_B(w)
    trên CÙNG tuần w; bootstrap trung bình d (lấy lại tuần, `bootstrap_ci`). CI không chứa 0 → chênh lệch có ý nghĩa ở
    mức 95%. Có thêm dòng gộp "test (a+b)" khi có cả hai giai đoạn test."""
    import pandas as pd

    w = weekly.set_index(["tap", "week_idx", "mo_hinh"])["mape_pct"].unstack("mo_hinh")
    order = ("val", *config.B91_TEST_SPLITS)
    taps = sorted(w.index.get_level_values("tap").unique(), key=lambda t: order.index(t) if t in order else len(order))
    groups = [(t, [t]) for t in taps]
    if set(config.B91_TEST_SPLITS) <= {g for g, _ in groups}:
        groups.append(("test (a+b)", list(config.B91_TEST_SPLITS)))
    rows = []
    for a, b in pairs:
        for name, taps in groups:
            d = (w[a] - w[b])[w.index.get_level_values("tap").isin(taps)].to_numpy()
            lo, hi = bootstrap_ci(d, seed=seed)
            rows.append({"tap": name, "mo_hinh_a": a, "mo_hinh_b": b, "so_tuan": len(d),
                         "chenh_tb_diem_pct": float(d.mean()), "ci95_duoi": lo, "ci95_tren": hi,
                         "so_tuan_a_tot_hon": int((d < 0).sum()), "co_y_nghia": bool(lo > 0 or hi < 0)})
    return pd.DataFrame(rows)


def paired_test_from_saved(suffix="test", seed=None):
    """Bảng 9_8 từ `9_2_theo_tuan_<suffix>` đã lưu (không học lại, không mở khóa)."""
    import pandas as pd

    out = paired_week_test(pd.read_csv(config.TABLE_DIR / f"9_2_theo_tuan_{suffix}.csv"), seed=seed)
    out.to_csv(config.TABLE_DIR / f"9_8_kiem_dinh_ghep_cap_{suffix}.csv", index=False, float_format="%.4f")
    return out


def plot_hourly_mape(groups, path, taps=config.B91_TEST_SPLITS, models=config.B66_PLOT_MODELS):
    """Hình 6.1 (mục 6.4.2): MAPE theo 24 giờ trong ngày của các mô hình trong `models`, mỗi giai đoạn một ô.
    `groups` là bảng 9_4 (cột tap, mo_hinh, chieu, nhom, mape_pct)."""
    from matplotlib.figure import Figure

    g = groups[groups["chieu"] == "gio_trong_ngay"].copy()
    g["gio"] = g["nhom"].astype(int)
    fig = Figure(figsize=(11, 4.2), layout="constrained")
    axes = fig.subplots(1, len(taps), sharey=True)
    for ax, tap in zip(np.atleast_1d(axes), taps):
        for key, label in models.items():
            m = g[(g["tap"] == tap) & (g["mo_hinh"] == key)].sort_values("gio")
            ax.plot(m["gio"], m["mape_pct"], marker="o", ms=3, label=label)
        ax.set_title(f"Giai đoạn ({tap.split('_')[-1]})" if tap.startswith("test") else "Tập kiểm định")
        ax.set_xlabel("Giờ trong ngày")
        ax.set_xticks(range(0, 24, 3))
        ax.grid(alpha=0.3)
    fig.axes[0].set_ylabel("MAPE (%)")
    fig.axes[0].legend(fontsize=8)
    fig.savefig(path, dpi=120)
    return path


def plot_hourly_mape_from_saved(suffix="test"):
    """Vẽ Hình 6.1 từ `9_4_r3_nhom_<suffix>.csv` đã lưu (không học lại, không mở khóa)."""
    import pandas as pd

    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    groups = pd.read_csv(config.TABLE_DIR / f"9_4_r3_nhom_{suffix}.csv")
    taps = config.B91_TEST_SPLITS if suffix == "test" else ("val",)
    return plot_hourly_mape(groups, config.FIG_DIR / f"9_9_mape_theo_gio_{suffix}.png", taps=taps)


def error_analysis_from_saved(suffix="test", tap=None):
    """6.6 từ kết quả ĐÃ LƯU của lần chạy B9.1 (`9_2_theo_tuan_<suffix>`, `9_3_du_bao_theo_gio_<suffix>`): không học lại,
    không dự báo lại, không mở khóa tập kiểm tra. Cột lịch `holiday` (không phải nhãn) lấy từ dữ liệu gốc theo thời
    điểm nếu bảng theo giờ chưa có. `tap` (ví dụ "test_a") chỉ phân tích một giai đoạn, ghi file đuôi `_<tap>`. Dùng khi lần chạy --final ghi bảng trước khi có `error_analysis` (18/12/2026)."""
    import pandas as pd

    weekly = pd.read_csv(config.TABLE_DIR / f"9_2_theo_tuan_{suffix}.csv")
    hourly = pd.read_csv(config.TABLE_DIR / f"9_3_du_bao_theo_gio_{suffix}.csv", parse_dates=["thoi_diem"])
    raw = data_prep.load_raw()
    if "holiday" not in hourly:
        cal = raw[[config.TIME_COL, "holiday"]].rename(columns={config.TIME_COL: "thoi_diem"})
        hourly = hourly.merge(cal, on="thoi_diem", how="left", validate="many_to_one")
        if hourly["holiday"].isna().any():
            raise ValueError("có giờ không tìm được cờ holiday trong dữ liệu gốc")
    target = [tap] if tap else (list(config.B91_TEST_SPLITS) if suffix == "test" else ["val"])
    train = data_prep.split_weeks(raw)["train"]
    out = error_analysis(hourly[hourly["tap"].isin(target)], weekly[weekly["tap"].isin(target)],
                         float(train[config.TARGET_COL].median()))
    for name, table in zip(("9_5_loi_lon_theo_gio", "9_6_loi_lon_theo_tuan", "9_7_dac_diem_loi_lon"), out):
        table.to_csv(config.TABLE_DIR / f"{name}_{tap or suffix}.csv", index=False, float_format="%.4f")
    return out


def run_b91(seed=None, final=False):
    """B9.1: không có --final thì chỉ chạy thử trên val (ghi *_val.csv). Có --final thì chạy thử val trước (bắt lỗi khi
    tập kiểm tra còn khóa), rồi mới mở khóa ĐÚNG MỘT LẦN qua guards.open_test_set và ghi *_test.csv cho val, (a), (b)."""
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    out = b91_tables(("val",), seed)
    suffix = "val"
    if final:
        guards.open_test_set(final=True)
        out = b91_tables(("val", *config.B91_TEST_SPLITS), seed)
        suffix = "test"
    summary, weekly, hourly, groups = out
    target = list(config.B91_TEST_SPLITS) if final else ["val"]
    train = data_prep.split_weeks(data_prep.load_raw())["train"]
    errors = error_analysis(hourly[hourly["tap"].isin(target)], weekly[weekly["tap"].isin(target)],
                            float(train[config.TARGET_COL].median()))
    names = ("9_1_tong_hop", "9_2_theo_tuan", "9_3_du_bao_theo_gio", "9_4_r3_nhom",
             "9_5_loi_lon_theo_gio", "9_6_loi_lon_theo_tuan", "9_7_dac_diem_loi_lon")
    if final:  # dự báo val theo giờ đã có ở 9_3_..._val; bỏ khỏi bản test để tệp dưới 1 MB (CI)
        out = (summary, weekly, hourly[hourly["tap"] != "val"], groups)
    paired_week_test(weekly, seed=seed).to_csv(config.TABLE_DIR / f"9_8_kiem_dinh_ghep_cap_{suffix}.csv",
                                               index=False, float_format="%.4f")
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    plot_hourly_mape(groups, config.FIG_DIR / f"9_9_mape_theo_gio_{suffix}.png",
                     taps=config.B91_TEST_SPLITS if final else ("val",))
    for name, table in zip(names, (*out, *errors)):
        table.to_csv(config.TABLE_DIR / f"{name}_{suffix}.csv", index=False, float_format="%.4f")
    return out


def run(seed: int, final: bool = False) -> None:
    """R1 (T015), B6.5, B4.4, R3, đường cong học, rồi B9.1 (T031): không có --final thì B9.1 chỉ chạy thử trên val."""
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    lags = lag_table()
    leak = leakage_experiment()
    lags.to_csv(config.TABLE_DIR / "6_1_do_tre_dac_trung.csv", index=False)
    leak.to_csv(config.TABLE_DIR / "6_2_thi_nghiem_ro_ri.csv", index=False, float_format="%.4f")
    print(leak.to_string(index=False))
    b65 = feature_set_comparison(seed)
    b65.to_csv(config.TABLE_DIR / "3_7_so_sanh_bo_dac_trung.csv", index=False, float_format="%.4f")
    print(b65.drop(columns="dac_trung").to_string(index=False))
    print(run_b44(seed).to_string(index=False))
    for table in run_r3(seed).values():
        print(table.to_string(index=False))
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    curve = learning_curve(model_tables())
    curve.to_csv(config.TABLE_DIR / "3_8_duong_cong_hoc.csv", index=False, float_format="%.4f")
    plot_learning_curve(curve, config.FIG_DIR / "3_3_duong_cong_hoc.png")
    summary = run_b91(seed, final)[0]
    print(summary[["tap", "mo_hinh", "mape_pct", "mape_ci95_duoi", "mape_ci95_tren", "skill_vs_cnd",
                   "so_tuan_tot_hon_cnd"]].to_string(index=False))
