"""B6 – đặc trưng, PCA và LDA tự cài đặt, chọn đặc trưng.

Khối chấm: B6.1–B6.5, R4 (PCA đồ thị ngày, LDA loại ngày), câu hỏi nghiên cứu (2).
PCA (trị riêng của ma trận hiệp phương sai hoặc SVD) và LDA (Fisher) PHẢI tự cài đặt bằng NumPy (đề mục 2.4).
sklearn.decomposition.PCA chỉ để ĐỐI CHỨNG (trị riêng khớp thư viện đến 1e-6, B6.3).

Giao diện (tests/test_interfaces.py kiểm):
  pca(X, k) -> dict(mean, components[k, d], eigvals[k], explained_ratio[k])      # hiệp phương sai chia n-1
  lda_two_class(X, y) -> w                                                       # w ∝ S_W^{-1}(m1 - m0), chuẩn hóa ||w|| = 1
  lda_multiclass(X, y, k) -> W[d, k]                                             # S_W^{-1} S_B, mỗi cột một hướng; 3 loại ngày ở R4
  fisher_score(x, y) -> float                                                    # tiêu chí Fisher từng đặc trưng (B6.1)
Đặc trưng mới (>= 5, B6.2): trễ hợp lệ >= 240 giờ (xem src/guards.py), trung bình/độ lệch chuẩn trượt theo tuần,
lịch (sin/cos giờ, thứ, cuối tuần, lễ, kỳ học), thời tiết (T trung bình 3 thành phố, CDH = max(0, T - Tref), giờ x T).
Mọi thống kê dùng để tạo đặc trưng chỉ tính trên train.
"""
from __future__ import annotations

import warnings

import numpy as np

from . import config


def pca(X, k):
    """PCA qua trị riêng của ma trận hiệp phương sai (chia n - 1, khớp sklearn).

    X: (n, d) KHÔNG có cột 1 (khác quy ước X̃ ở perceptron/hồi quy). Biến khác đơn vị thì người gọi
    chuẩn hóa z-score theo train trước. Trả về dict:
      mean[d]               trung bình từng cột (để chiếu dữ liệu mới: (X_new - mean) @ components.T)
      components[k, d]      k véc tơ riêng đơn vị, xếp theo trị riêng giảm dần (mỗi HÀNG là một thành phần)
      eigvals[k]            k trị riêng lớn nhất = phương sai dữ liệu dọc theo từng thành phần
      explained_ratio[k]    eigvals / tổng MỌI trị riêng (tổng phương sai), chưa cộng dồn
    Dấu véc tơ riêng (quy ước B7.3): phần tử có trị tuyệt đối lớn nhất mang dấu dương.
    """
    X = np.asarray(X, dtype=np.float64)
    if X.ndim != 2:
        raise ValueError(f"X phải có dạng (n, d); nhận {X.shape}")
    n, d = X.shape
    if not 1 <= k <= d:
        raise ValueError(f"k phải trong [1, {d}]; nhận {k}")
    if n < 2:
        raise ValueError("cần ít nhất 2 mẫu để tính hiệp phương sai chia n - 1")

    mean = X.mean(axis=0)
    Xc = X - mean
    cov = Xc.T @ Xc / (n - 1)

    # eigh cho ma trận đối xứng: trị riêng thực, xếp TĂNG dần -> đảo lại cho giảm dần.
    eigvals, eigvecs = np.linalg.eigh(cov)
    order = np.argsort(eigvals)[::-1]
    eigvals, eigvecs = eigvals[order], eigvecs[:, order]
    total_var = eigvals.sum()

    components = eigvecs[:, :k].T  # cột của eigh là véc tơ riêng -> chuyển thành hàng
    biggest = np.argmax(np.abs(components), axis=1)
    signs = np.sign(components[np.arange(k), biggest])
    components = components * signs[:, None]

    return {
        "mean": mean,
        "components": components,
        "eigvals": eigvals[:k],
        "explained_ratio": eigvals[:k] / total_var,
    }


def _class_stats(X, y):
    """Các lớp (giá trị nhãn tăng dần), trung bình từng lớp m_c và ma trận tán xạ trong lớp
    S_W = Σ_c Σ_{i thuộc c} (x_i − m_c)(x_i − m_c)ᵀ (tổng, không chia số mẫu; chia thì chỉ đổi tỉ lệ, hướng w không đổi).
    S_W suy biến (đặc trưng cộng tuyến, ít mẫu hơn số chiều) thì cộng config.LDA_SW_RIDGE·I theo đề B7.3 và phát
    cảnh báo, để người chạy biết w đã đổi vì ridge (đề yêu cầu "nêu rõ").
    """
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y).ravel()
    if X.ndim != 2 or X.shape[0] != y.shape[0]:
        raise ValueError(f"X phải có dạng (n, d) và khớp len(y); nhận {X.shape} và {y.shape}")
    classes = np.unique(y)
    means = np.array([X[y == c].mean(axis=0) for c in classes])
    S_W = np.zeros((X.shape[1], X.shape[1]))
    for c, m in zip(classes, means):
        Xc = X[y == c] - m
        S_W += Xc.T @ Xc
    d = X.shape[1]
    rank = np.linalg.matrix_rank(S_W)
    if rank < d:
        warnings.warn(f"S_W suy biến (hạng {rank} < {d}): cộng {config.LDA_SW_RIDGE:g}·I vào S_W", RuntimeWarning,
                      stacklevel=3)
        S_W = S_W + config.LDA_SW_RIDGE * np.eye(d)
    return classes, means, S_W


def _unit_sign(V):
    """Chuẩn hóa từng CỘT của V về độ dài 1, rồi đổi dấu để phần tử có trị tuyệt đối lớn nhất dương (như `pca`)."""
    V = V / np.linalg.norm(V, axis=0)
    biggest = np.argmax(np.abs(V), axis=0)
    return V * np.sign(V[biggest, np.arange(V.shape[1])])


def lda_two_class(X, y):
    """LDA hai lớp (Fisher): w ∝ S_W⁻¹(m1 − m0), chuẩn hóa ‖w‖ = 1.

    X: (n, d) KHÔNG có cột 1. y: hai giá trị bất kỳ (±1 hoặc {0, 1}); lớp "1" là giá trị LỚN hơn, nên với nhãn ±1
    thì w ∝ S_W⁻¹(m+ − m−) và chiếu z = x·w của lớp +1 có trung bình lớn hơn lớp −1.
    w làm cực đại J(w) = (wᵀ(m1 − m0))² / (wᵀ S_W w); giải S_W·w = m1 − m0 (không nghịch đảo tường minh).
    Dấu của w giữ theo m1 − m0 (không theo quy ước véc tơ riêng), vì hướng này có ý nghĩa: chiếu lớn hơn = lớp 1.
    """
    classes, means, S_W = _class_stats(X, y)
    if classes.size != 2:
        raise ValueError(f"lda_two_class cần đúng 2 lớp; nhận {classes.size}")
    w = np.linalg.solve(S_W, means[1] - means[0])
    return w / np.linalg.norm(w)


def lda_multiclass(X, y, k):
    """LDA nhiều lớp: k hướng chiếu đầu tiên của bài toán trị riêng tổng quát S_B·w = λ·S_W·w (tức S_W⁻¹S_B·w = λ·w).

    X: (n, d) KHÔNG có cột 1; y: C lớp bất kỳ. S_B = Σ_c n_c (m_c − m)(m_c − m)ᵀ, m là trung bình chung.
    S_B có hạng tối đa C − 1 nên chỉ có tối đa C − 1 hướng có λ > 0: yêu cầu 1 <= k <= min(C − 1, d).
    Giải bằng làm trắng: S_W = U·Λ·Uᵀ, P = S_W^(−1/2) = U·Λ^(−1/2)·Uᵀ; M = P·S_B·P đối xứng nên eigh cho trị riêng thực;
    véc tơ riêng v của M cho w = P·v thỏa S_B·w = λ·S_W·w (thay vào là thấy).
    Trả về W có dạng (d, k): mỗi CỘT là một hướng, xếp theo λ giảm dần; chiếu dữ liệu: Z = X @ W.
    Mỗi cột chuẩn hóa ‖w‖ = 1 và đổi dấu để phần tử có trị tuyệt đối lớn nhất dương (dấu của véc tơ riêng tùy ý).
    """
    X = np.asarray(X, dtype=np.float64)
    classes, means, S_W = _class_stats(X, y)
    y = np.asarray(y).ravel()
    d = X.shape[1]
    if not 1 <= k <= min(classes.size - 1, d):
        raise ValueError(f"k phải trong [1, {min(classes.size - 1, d)}] (C − 1 = {classes.size - 1}, d = {d}); nhận {k}")

    m = X.mean(axis=0)
    S_B = np.zeros((d, d))
    for c, mc in zip(classes, means):
        diff = (mc - m)[:, None]
        S_B += np.sum(y == c) * (diff @ diff.T)

    lam_w, U = np.linalg.eigh(S_W)  # S_W đối xứng xác định dương (suy biến thì _class_stats đã cộng ridge) nên lam_w > 0
    P = U @ np.diag(lam_w ** -0.5) @ U.T
    lam, V = np.linalg.eigh(P @ S_B @ P)
    order = np.argsort(lam)[::-1][:k]
    return _unit_sign(P @ V[:, order])


def fisher_score(x, y):
    """Tiêu chí Fisher của MỘT đặc trưng cho bài toán hai lớp:  J = (m1 - m0)^2 / (s1^2 + s0^2).

    m_c, s_c^2: trung bình và phương sai (chia n_c, không phải n_c - 1) của x trong lớp c.
    Nhãn y là hai giá trị bất kỳ (±1 hoặc {0, 1}); J đối xứng nên lớp nào là "1" không quan trọng.
    J lớn = hai lớp cách xa nhau so với độ tản trong lớp = đặc trưng phân biệt tốt.
    Hai lớp đều hằng số (mẫu số 0): trả về inf nếu hai trung bình khác nhau, 0 nếu trùng.
    """
    x = np.asarray(x, dtype=np.float64).ravel()
    y = np.asarray(y).ravel()
    if x.shape != y.shape:
        raise ValueError(f"x và y phải cùng độ dài; nhận {x.shape} và {y.shape}")
    classes = np.unique(y)
    if classes.size != 2:
        raise ValueError(f"fisher_score cần đúng 2 lớp; nhận {classes.size}")

    x0, x1 = x[y == classes[0]], x[y == classes[1]]
    between = (x1.mean() - x0.mean()) ** 2
    within = x1.var() + x0.var()
    if within == 0:
        return float(np.inf) if between > 0 else 0.0
    return float(between / within)


def run(seed: int, final: bool = False) -> None:
    """B6.1 + B6.2 (T018): Fisher và tương quan của đặc trưng gốc; đặc trưng mới và Fisher của chúng.
    B6.3 (T020): PCA 12 biến thời tiết (bảng 3.5, 3.6, hình 3.2).

    Chỉ đọc train. Nhãn ±1 "giờ cao điểm" với ngưỡng tính trên cả 209 tuần train (như bảng 4.1), rồi bỏ
    `config.WARMUP_WEEKS` tuần khởi động: các tuần này chỉ làm lịch sử cho đặc trưng trễ. Không đọc val/test nên
    `final` không đổi gì; `seed` không dùng (không có ngẫu nhiên).
    """
    from . import config, data_prep, guards

    raw_path = data_prep.RAW_CONTINUOUS
    if not raw_path.exists():
        print("B6: chưa có tệp dữ liệu, bỏ qua.")
        return

    train = data_prep.split_weeks(data_prep.load_raw(raw_path))["train"].reset_index(drop=True)
    y_all = data_prep.peak_label(train[config.TARGET_COL].to_numpy(), np.ones(len(train), dtype=bool))
    learn = (train["week_idx"] >= config.WARMUP_WEEKS).to_numpy()
    y = y_all[learn]

    bad = guards.lag_violations({name: info["tre"] for name, info in new_feature_info(config.TREF_QUANTILES).items()
                                 if info["tre"] is not None})
    if bad:
        raise AssertionError("đặc trưng vi phạm quy tắc 72 giờ: " + "; ".join(bad))

    orig = train.loc[learn, ORIGINAL_COLS].reset_index(drop=True)
    tref = tref_grid(t_mean(train), config.TREF_QUANTILES)  # Tref từ cả 209 tuần train, như ngưỡng cao điểm
    new = make_new_features(train, tref).loc[learn].reset_index(drop=True)
    # Cổng 72 giờ ở trên đọc trễ từ new_feature_info; cột nào không khai ở đó thì cổng không thấy, nên phải khớp hẳn.
    undeclared = set(new.columns) ^ set(new_feature_info(config.TREF_QUANTILES))
    if undeclared:
        raise AssertionError(f"cột đặc trưng không khớp new_feature_info: {sorted(undeclared)}")
    if new.isna().any().any():
        raise AssertionError("đặc trưng mới còn NaN sau khi bỏ tuần khởi động")

    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    t1 = original_feature_table(orig, y)
    corr = orig.corr()
    t3 = new_feature_table(new, train.loc[learn].reset_index(drop=True), y, config.TREF_QUANTILES, tref)
    outputs = {
        config.TABLE_DIR / "3_1_fisher_dac_trung_goc.csv": t1,
        config.TABLE_DIR / "3_2_tuong_quan_dac_trung_goc.csv": corr,
        config.TABLE_DIR / "3_3_cap_tuong_quan_dac_trung_goc.csv": correlation_pairs(corr),
        config.TABLE_DIR / "3_4_dac_trung_moi.csv": t3,
    }
    for path, table in outputs.items():
        table.to_csv(path, index=table is corr, float_format="%.6g")
    fig_path = config.FIG_DIR / "3_1_tuong_quan_dac_trung_goc.png"
    plot_correlation(corr, fig_path)

    # B6.3 (T020): PCA trên 12 biến thời tiết, z-score theo train (4 đại lượng khác đơn vị: °C, kg/kg, l/m², m/s)
    weather = orig[config.WEATHER_COLS].to_numpy(dtype=np.float64)
    Zw = (weather - weather.mean(axis=0)) / weather.std(axis=0)
    pca_var = pca_variance_table(Zw)
    pca_load = pca_loading_table(Zw, config.WEATHER_COLS)
    pca_paths = {config.TABLE_DIR / "3_5_pca_phuong_sai.csv": pca_var,
                 config.TABLE_DIR / "3_6_pca_loadings.csv": pca_load}
    for path, table in pca_paths.items():
        table.to_csv(path, index=table is pca_load, float_format="%.6g")
    pca_fig = config.FIG_DIR / "3_2_pca_phuong_sai.png"
    plot_pca_variance(pca_var, pca_fig)
    outputs.update(pca_paths)

    print(f"B6.1/B6.2: train {len(y)} giờ (bỏ {config.WARMUP_WEEKS} tuần khởi động), {int(np.sum(y == 1))} giờ cao điểm (+1)")
    print(t1.to_string(index=False))
    print(t3[["ten", "tre_nho_nhat_gio", "fisher", "dac_trung_lien_quan", "fisher_lien_quan"]].to_string(index=False))
    print(f"B6.3: PCA 12 biến thời tiết (z-score theo train), {len(Zw)} giờ")
    print(pca_var.to_string(index=False))
    print(pca_load.iloc[:, :3].to_string())
    for path in [*outputs, fig_path, pca_fig]:
        print(f"đã ghi {path.relative_to(config.ROOT)}")


# --- B6.1 / B6.2 (T018): đặc trưng gốc, đặc trưng mới ---------------------------------------------
ORIGINAL_COLS = [*config.WEATHER_COLS, *config.CALENDAR_COLS]  # 12 biến thời tiết + 3 biến lịch của tệp gốc
_HOURS_PER_DAY = 24
_FIRST_WEEKEND_DAY = 5  # pandas day_of_week: 0 = Thứ Hai, ..., 5 = Thứ Bảy, 6 = Chủ Nhật


def original_feature_table(orig, y):
    """Bảng 3.1: mỗi đặc trưng gốc một dòng; thang đo (trung bình, ĐLC, min, max) và Fisher, xếp hạng theo Fisher giảm dần.

    ĐLC ở đây chỉ để mô tả thang đo nên chia n (như `fisher_score`).
    """
    import pandas as pd

    rows = []
    for col in orig.columns:
        x = orig[col].to_numpy(dtype=np.float64)
        rows.append({"dac_trung": col, "trung_binh": x.mean(), "do_lech_chuan": x.std(), "min": x.min(),
                     "max": x.max(), "fisher": fisher_score(x, y)})
    table = pd.DataFrame(rows).sort_values("fisher", ascending=False, ignore_index=True)
    table.insert(0, "hang", np.arange(1, len(table) + 1))
    return table


def correlation_pairs(corr):
    """Bảng 3.3: mọi cặp đặc trưng (i < j) với hệ số tương quan Pearson r, xếp theo |r| giảm dần (để tìm nhóm dư thừa).

    Không đặt ngưỡng |r| cố định: nhóm dư thừa do người đọc bảng kết luận. Cặp có r = NaN (cột hằng) xếp cuối.
    """
    import pandas as pd

    cols = list(corr.columns)
    rows = [{"dac_trung_1": a, "dac_trung_2": b, "r": corr.loc[a, b], "abs_r": abs(corr.loc[a, b])}
            for i, a in enumerate(cols) for b in cols[i + 1:]]
    return pd.DataFrame(rows).sort_values("abs_r", ascending=False, ignore_index=True, na_position="last")


def t_mean(df):
    """Nhiệt độ trung bình 3 thành phố (°C): trung bình các cột T2M_* trong `config.WEATHER_COLS`."""
    from . import config
    t_cols = [c for c in config.WEATHER_COLS if c.startswith("T2M_")]
    return df[t_cols].mean(axis=1)


def tref_grid(t_train, quantiles):
    """Lưới Tref của CDH: {q: phân vị q của nhiệt độ trung bình TRÊN TRAIN} (CONVENTIONS mục 7).

    Chọn MỘT Tref bằng MAPE trên tập kiểm định là việc của mô hình (R3), không làm ở đây.
    """
    t = np.asarray(t_train, dtype=np.float64)
    return {q: float(np.quantile(t, q)) for q in quantiles}


def _cdh_name(q):
    return f"cdh_q{round(q * 100):02d}"


def _lag_name(lag):
    return f"tai_tre_{lag}"


def new_feature_info(quantiles):
    """Mô tả đặc trưng mới: {tên: dict(cong_thuc, y_nghia, tre, lien_quan)}.

    tre: độ trễ phụ tải nhỏ nhất dùng tới (giờ), None nếu không dùng phụ tải (lịch, thời tiết).
    lien_quan: đặc trưng "trước khi biến đổi" để so Fisher trước/sau ("gio", "thu" là giờ trong ngày 0–23
    và thứ trong tuần 0–6 dạng số nguyên; "T2M_*" là T2M tốt nhất trong 3 thành phố); None nếu không có.
    """
    from . import config, guards

    lags = config.FEATURE_LAGS_HOURS
    lag_list = ", ".join(f"L(h−{lag})" for lag in lags)
    week_lo, week_hi = guards.min_safe_lag(), guards.min_safe_lag() + config.HOURS_PER_WEEK - 1
    info = {}
    for lag in lags:
        info[_lag_name(lag)] = dict(cong_thuc=f"L(h−{lag})", tre=lag, lien_quan=None,
                                    y_nghia=f"phụ tải cùng giờ, cùng thứ của {lag // config.HOURS_PER_WEEK} tuần trước")
    info["tai_tb_3_tre"] = dict(cong_thuc=f"trung bình của {lag_list}", tre=min(lags), lien_quan=None,
                                y_nghia="mức tải điển hình của giờ này trong tuần, ít nhiễu hơn một trễ đơn lẻ")
    info["tai_dlc_3_tre"] = dict(cong_thuc=f"độ lệch chuẩn (chia n − 1) của {lag_list}", tre=min(lags), lien_quan=None,
                                 y_nghia="độ biến động của giờ này giữa các tuần gần đây")
    info["tai_tb_tuan_tre_240"] = dict(cong_thuc=f"trung bình L(h−{week_lo}) … L(h−{week_hi})", tre=week_lo,
                                       lien_quan=None,
                                       y_nghia="mức tải chung của một tuần gần nhất còn được phép dùng (xu hướng tăng theo năm)")
    info["gio_sin"] = dict(cong_thuc="sin(2π·giờ/24)", tre=None, lien_quan="gio",
                           y_nghia="giờ trong ngày dạng vòng (23 giờ sát 0 giờ)")
    info["gio_cos"] = dict(cong_thuc="cos(2π·giờ/24)", tre=None, lien_quan="gio",
                           y_nghia="giờ trong ngày dạng vòng, cặp với gio_sin")
    info["cuoi_tuan"] = dict(cong_thuc="1 nếu Thứ Bảy hoặc Chủ Nhật, ngược lại 0", tre=None, lien_quan="thu",
                             y_nghia="cuối tuần văn phòng, trường học nghỉ nên tải thấp hơn")
    info["t_tb"] = dict(cong_thuc="trung bình T2M_toc, T2M_san, T2M_dav", tre=None, lien_quan="T2M_*",
                        y_nghia="nhiệt độ chung của ba vùng, giảm nhiễu từng trạm")
    for q in quantiles:
        info[_cdh_name(q)] = dict(cong_thuc=f"max(0, t_tb − Tref), Tref = phân vị {q:g} của t_tb trên train", tre=None,
                                  lien_quan="t_tb", y_nghia="độ nóng vượt ngưỡng, xấp xỉ nhu cầu làm mát (điều hòa)")
    return info


def make_new_features(df, tref):
    """Đặc trưng mới cho từng giờ của `df` (đã qua `data_prep.parse_raw`, liên tục theo giờ, xếp theo thời gian).

    tref: {phân vị q: Tref} từ `tref_grid` (tính trên train). Đặc trưng trễ chỉ nhìn về QUÁ KHỨ (shift dương), mọi trễ
    >= `guards.min_safe_lag()`; các giờ đầu chưa đủ lịch sử là NaN (người gọi bỏ tuần khởi động).
    """
    import pandas as pd

    from . import config, guards

    load = df[config.TARGET_COL].astype(np.float64)
    lags = config.FEATURE_LAGS_HOURS
    out = pd.DataFrame(index=df.index)
    for lag in lags:
        out[_lag_name(lag)] = load.shift(lag)
    stacked = out[[_lag_name(lag) for lag in lags]]
    out["tai_tb_3_tre"] = stacked.mean(axis=1, skipna=False)
    out["tai_dlc_3_tre"] = stacked.std(axis=1, ddof=1, skipna=False)
    out["tai_tb_tuan_tre_240"] = load.shift(guards.min_safe_lag()).rolling(config.HOURS_PER_WEEK).mean()

    hour = df[config.TIME_COL].dt.hour.to_numpy(dtype=np.float64)
    angle = 2 * np.pi * hour / _HOURS_PER_DAY
    out["gio_sin"] = np.sin(angle)
    out["gio_cos"] = np.cos(angle)
    out["cuoi_tuan"] = (df[config.TIME_COL].dt.day_of_week >= _FIRST_WEEKEND_DAY).astype(np.float64)

    t = t_mean(df)
    out["t_tb"] = t
    for q, value in tref.items():
        out[_cdh_name(q)] = np.maximum(0.0, t - value)
    return out


def _related_values(df, key, new):
    """Giá trị của đặc trưng "trước biến đổi" để tính Fisher trước; trả về (tên hiển thị, dict tên -> mảng)."""
    from . import config

    if key == "gio":
        return "giờ trong ngày (0–23)", {"gio": df[config.TIME_COL].dt.hour.to_numpy(dtype=np.float64)}
    if key == "thu":
        return "thứ trong tuần (0–6)", {"thu": df[config.TIME_COL].dt.day_of_week.to_numpy(dtype=np.float64)}
    if key == "T2M_*":
        cols = [c for c in config.WEATHER_COLS if c.startswith("T2M_")]
        return "T2M tốt nhất trong 3 thành phố", {c: df[c].to_numpy(dtype=np.float64) for c in cols}
    return key, {key: new[key].to_numpy(dtype=np.float64)}


def new_feature_table(new, df, y, quantiles, tref):
    """Bảng 3.4: tên, công thức, ý nghĩa, trễ nhỏ nhất, Fisher của đặc trưng mới, và Fisher "trước" của đặc trưng liên quan.

    new, df, y: cùng các dòng (train đã bỏ tuần khởi động). Đặc trưng liên quan gồm nhiều cột (T2M_*) thì lấy Fisher lớn nhất.
    """
    import pandas as pd

    rows = []
    for name, info in new_feature_info(quantiles).items():
        related, fisher_before = "", np.nan
        if info["lien_quan"] is not None:
            related, values = _related_values(df, info["lien_quan"], new)
            fisher_before = max(fisher_score(v, y) for v in values.values())
        rows.append({
            "ten": name,
            "cong_thuc": info["cong_thuc"],
            "y_nghia": info["y_nghia"],
            "tre_nho_nhat_gio": info["tre"] if info["tre"] is not None else "",
            "tref": tref[q] if (q := _cdh_q(name, quantiles)) is not None else np.nan,
            "fisher": fisher_score(new[name].to_numpy(dtype=np.float64), y),
            "dac_trung_lien_quan": related,
            "fisher_lien_quan": fisher_before,
        })
    return pd.DataFrame(rows)


def _cdh_q(name, quantiles):
    return next((q for q in quantiles if _cdh_name(q) == name), None)


def plot_correlation(corr, path):
    """Hình 3.1: ma trận tương quan Pearson của đặc trưng gốc trên train (thang màu cố định −1..1)."""
    from matplotlib.figure import Figure

    labels = list(corr.columns)
    fig = Figure(figsize=(9, 7.5), layout="constrained")
    ax = fig.subplots()
    im = ax.imshow(corr.to_numpy(), cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(labels)), labels, rotation=90, fontsize=8)
    ax.set_yticks(range(len(labels)), labels, fontsize=8)
    ax.set_title("Tương quan Pearson giữa các đặc trưng gốc (train, bỏ tuần khởi động)")
    fig.colorbar(im, ax=ax, label="Hệ số tương quan r (không đơn vị)")
    fig.savefig(path, dpi=120)


# --- B6.3 (T020): PCA trên biến thời tiết ------------------------------------------------------------
def reconstruction_error(Z, res, k):
    """Sai số tái tạo trung bình mỗi mẫu khi giữ k thành phần: (1/n)·Σ_i ‖z_i − ẑ_i‖²,
    với ẑ = mean + ((z − mean)·Vₖᵀ)·Vₖ, Vₖ là k hàng đầu của res["components"] (res = pca(Z, d), đủ d thành phần).
    Lý thuyết: bằng (n − 1)/n · tổng các trị riêng bị bỏ (từ k + 1 đến d).
    """
    Zc = Z - res["mean"]
    V = res["components"][:k]
    return float(np.mean(np.sum((Zc - Zc @ V.T @ V) ** 2, axis=1)))


def pca_variance_table(Z):
    """Bảng 3.5: với mỗi số thành phần k = 1..d: trị riêng thứ k (tự cài và sklearn), tỉ lệ phương sai giải thích,
    tỉ lệ tích lũy, sai số tái tạo khi giữ k thành phần (đo trực tiếp và theo công thức trị riêng).
    Z: dữ liệu đã chuẩn hóa (n, d). sklearn chỉ để đối chứng trị riêng (B6.3: khớp đến 1e-6).
    """
    import pandas as pd
    from sklearn.decomposition import PCA

    n, d = Z.shape
    res = pca(Z, d)
    ref = PCA(n_components=d).fit(Z).explained_variance_
    cum = np.cumsum(res["explained_ratio"])
    return pd.DataFrame({
        "k": np.arange(1, d + 1),
        "tri_rieng": res["eigvals"],
        "tri_rieng_sklearn": ref,
        "sai_lech_sklearn": np.abs(res["eigvals"] - ref),
        "ti_le_phuong_sai": res["explained_ratio"],
        "ti_le_tich_luy": cum,
        "sai_so_tai_tao": [reconstruction_error(Z, res, k) for k in range(1, d + 1)],
        "sai_so_tai_tao_cong_thuc": [(n - 1) / n * res["eigvals"][k:].sum() for k in range(1, d + 1)],
    })


def pca_loading_table(Z, names):
    """Bảng 3.6: loadings, mỗi CỘT là một thành phần (PC1..PCd), mỗi hàng một biến; đọc dấu và độ lớn để diễn giải."""
    import pandas as pd

    res = pca(Z, Z.shape[1])
    return pd.DataFrame(res["components"].T, index=list(names),
                        columns=[f"PC{j + 1}" for j in range(Z.shape[1])])


def plot_pca_variance(table, path):
    """Hình 3.2: trái, tỉ lệ phương sai giải thích (cột) và tích lũy (đường) theo thành phần; phải, sai số tái tạo theo k."""
    from matplotlib.figure import Figure

    k = table["k"].to_numpy()
    fig = Figure(figsize=(11, 4.2), layout="constrained")
    ax1, ax2 = fig.subplots(1, 2)
    ax1.bar(k, 100 * table["ti_le_phuong_sai"], color="tab:blue", label="Từng thành phần")
    ax1.plot(k, 100 * table["ti_le_tich_luy"], "o-", color="tab:red", label="Tích lũy")
    ax1.set_xticks(k)
    ax1.set_xlabel("Thành phần chính thứ k")
    ax1.set_ylabel("Phương sai giải thích (%)")
    ax1.set_title("Phương sai giải thích, 12 biến thời tiết (z-score, train)")
    ax1.grid(alpha=0.3)
    ax1.legend()
    ax2.plot(k, table["sai_so_tai_tao"], "o-", color="tab:green")
    ax2.set_xticks(k)
    ax2.set_xlabel("Số thành phần giữ lại k")
    ax2.set_ylabel("Sai số tái tạo TB mỗi mẫu (đơn vị z-score²)")
    ax2.set_title("Sai số tái tạo theo k")
    ax2.grid(alpha=0.3)
    fig.savefig(path, dpi=120)
