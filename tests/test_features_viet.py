"""Test bổ sung cho B6 (T007): ví dụ nhỏ tính tay được và quy ước dấu PCA.

Bổ sung cho tests/test_interfaces.py (test_b6_*), không thay thế.
"""
import warnings

import numpy as np
import pytest

from src import features as ft


def test_fisher_score_matches_hand_calculation():
    # Lớp 0: x = 1, 2, 3 -> m0 = 2, s0^2 = (1 + 0 + 1)/3 = 2/3
    # Lớp 1: x = 5, 7    -> m1 = 6, s1^2 = (1 + 1)/2 = 1
    # J = (6 - 2)^2 / (1 + 2/3) = 16 / (5/3) = 9.6
    x = np.array([1.0, 2.0, 3.0, 5.0, 7.0])
    y = np.array([-1, -1, -1, 1, 1])
    assert ft.fisher_score(x, y) == pytest.approx(9.6)


def test_fisher_score_label_coding_does_not_matter():
    rng = np.random.default_rng(0)
    x = rng.normal(size=50)
    y_pm = np.where(rng.random(50) < 0.3, 1, -1)
    assert ft.fisher_score(x, y_pm) == pytest.approx(ft.fisher_score(x, (y_pm + 1) // 2))
    assert ft.fisher_score(x, y_pm) == pytest.approx(ft.fisher_score(x, -y_pm))


def test_fisher_score_constant_feature():
    y = np.array([0, 0, 1, 1])
    assert ft.fisher_score(np.array([3.0, 3.0, 3.0, 3.0]), y) == 0.0
    assert ft.fisher_score(np.array([1.0, 1.0, 2.0, 2.0]), y) == np.inf


def test_fisher_score_rejects_non_binary_labels():
    with pytest.raises(ValueError):
        ft.fisher_score(np.arange(6.0), np.array([0, 1, 2, 0, 1, 2]))


def test_pca_sign_convention_and_ratios():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(40, 4)) @ rng.normal(size=(4, 4))
    res = ft.pca(X, 4)
    comps = res["components"]
    biggest = comps[np.arange(4), np.argmax(np.abs(comps), axis=1)]
    assert np.all(biggest > 0)
    assert np.allclose(comps @ comps.T, np.eye(4))  # trực chuẩn
    assert np.all(np.diff(res["eigvals"]) <= 0)  # giảm dần
    assert res["explained_ratio"].sum() == pytest.approx(1.0)  # k = d thì giải thích hết
    assert np.allclose(res["mean"], X.mean(axis=0))


def test_pca_two_points_hand_example():
    # Hai điểm (0, 0) và (2, 2): mean (1, 1), cov = [[2, 2], [2, 2]] (chia n - 1 = 1)
    # -> trị riêng 4 và 0, véc tơ riêng thứ nhất (1, 1)/sqrt(2).
    res = ft.pca(np.array([[0.0, 0.0], [2.0, 2.0]]), 1)
    assert res["eigvals"][0] == pytest.approx(4.0)
    assert np.allclose(res["components"][0], np.array([1.0, 1.0]) / np.sqrt(2.0))
    assert res["explained_ratio"][0] == pytest.approx(1.0)


# --- T018: Fisher đặc trưng gốc, đặc trưng mới (B6.1, B6.2) -----------------------------------------------
import pandas as pd

from src import config, guards


def _toy_df(weeks=6, seed=0):
    """Chuỗi giờ liên tục bắt đầu Thứ Bảy 00:00, đủ cột như dữ liệu thật; phụ tải = số thứ tự giờ (dễ kiểm trễ)."""
    rng = np.random.default_rng(seed)
    n = weeks * config.HOURS_PER_WEEK
    df = pd.DataFrame({config.TIME_COL: pd.date_range("2015-01-03", periods=n, freq="h"),
                       config.TARGET_COL: np.arange(n, dtype=np.float64)})
    for c in [*config.WEATHER_COLS, *config.CALENDAR_COLS]:
        df[c] = rng.normal(size=n)
    return df


def test_new_features_lag_values():
    df = _toy_df()
    new = ft.make_new_features(df, {})
    h = len(df) - 1
    lags = config.FEATURE_LAGS_HOURS
    for lag in lags:
        assert new[f"tai_tre_{lag}"].iloc[h] == h - lag
    vals = np.array([h - lag for lag in lags], dtype=float)
    assert np.isclose(new["tai_tb_3_tre"].iloc[h], vals.mean())
    assert np.isclose(new["tai_dlc_3_tre"].iloc[h], vals.std(ddof=1))
    lo = guards.min_safe_lag()
    assert np.isclose(new["tai_tb_tuan_tre_240"].iloc[h], np.mean(np.arange(h - lo - config.HOURS_PER_WEEK + 1, h - lo + 1)))
    assert new["tai_tre_" + str(max(lags))].iloc[: max(lags)].isna().all()  # chưa đủ lịch sử thì NaN, không điền


def test_new_features_never_look_closer_than_240_hours():
    df = _toy_df()
    base = ft.make_new_features(df, {0.5: 0.0})
    t = 3 * config.HOURS_PER_WEEK
    changed = df.copy()
    changed.loc[t, config.TARGET_COL] += 1e6  # đổi phụ tải ở giờ t
    diff = (ft.make_new_features(changed, {0.5: 0.0}) - base).abs().fillna(0).to_numpy().sum(axis=1)
    hit = np.flatnonzero(diff > 0)
    assert hit.size > 0 and hit.min() - t >= guards.min_safe_lag()


def test_new_feature_lags_pass_guard_and_at_least_five_features():
    info = ft.new_feature_info(config.TREF_QUANTILES)
    assert len(info) >= 5
    assert guards.lag_violations({k: v["tre"] for k, v in info.items() if v["tre"] is not None}) == []


def test_calendar_and_cdh_features():
    df = _toy_df(weeks=1)
    tref = ft.tref_grid(ft.t_mean(df), (0.25, 0.75))
    new = ft.make_new_features(df, tref)
    assert new["cuoi_tuan"].iloc[0] == 1.0 and new["cuoi_tuan"].iloc[2 * 24] == 0.0  # Thứ Bảy, Thứ Hai
    assert np.isclose(new["gio_sin"].iloc[6], 1.0) and np.isclose(new["gio_cos"].iloc[0], 1.0)
    t = ft.t_mean(df).to_numpy()
    assert np.allclose(new["cdh_q25"], np.maximum(0, t - np.quantile(t, 0.25)))
    assert (new["cdh_q75"] <= new["cdh_q25"]).all()  # Tref cao hơn thì CDH nhỏ hơn


def test_original_feature_table_ranked_by_fisher():
    df = _toy_df()
    y = np.where(df[config.WEATHER_COLS[0]] > 0, 1, -1)  # cột đầu quyết định nhãn -> Fisher lớn nhất
    table = ft.original_feature_table(df[ft.ORIGINAL_COLS], y)
    assert list(table["hang"]) == list(range(1, len(ft.ORIGINAL_COLS) + 1))
    assert table["dac_trung"].iloc[0] == config.WEATHER_COLS[0]
    assert (np.diff(table["fisher"]) <= 0).all()


def test_correlation_pairs_sorted_and_complete():
    df = _toy_df()
    X = df[ft.ORIGINAL_COLS].copy()
    X[config.WEATHER_COLS[1]] = 2 * X[config.WEATHER_COLS[0]]  # cặp dư thừa hoàn toàn
    pairs = ft.correlation_pairs(X.corr())
    d = len(ft.ORIGINAL_COLS)
    assert len(pairs) == d * (d - 1) // 2
    assert np.isclose(pairs["abs_r"].iloc[0], 1.0)
    assert set(pairs.iloc[0][["dac_trung_1", "dac_trung_2"]]) == set(config.WEATHER_COLS[:2])


def test_new_feature_table_columns_and_fisher_before():
    df = _toy_df()
    tref = ft.tref_grid(ft.t_mean(df), config.TREF_QUANTILES)
    new = ft.make_new_features(df, tref)
    keep = new.notna().all(axis=1).to_numpy()
    y = np.where(df[config.TARGET_COL] % 24 < 12, 1, -1)[keep]
    table = ft.new_feature_table(new[keep], df[keep], y, config.TREF_QUANTILES, tref)
    assert {"ten", "cong_thuc", "y_nghia", "tre_nho_nhat_gio", "fisher", "dac_trung_lien_quan", "fisher_lien_quan"} <= set(table.columns)
    hour = df.loc[keep, config.TIME_COL].dt.hour.to_numpy(dtype=float)
    row = table[table["ten"] == "gio_sin"].iloc[0]
    assert np.isclose(row["fisher_lien_quan"], ft.fisher_score(hour, y))


def test_make_new_features_columns_match_info():
    # Cổng 72 giờ trong run đọc trễ từ new_feature_info: cột thêm vào make_new_features mà không khai ở đó thì cổng bỏ sót.
    tref = ft.tref_grid(ft.t_mean(_toy_df()), config.TREF_QUANTILES)
    new = ft.make_new_features(_toy_df(), tref)
    assert list(new.columns) == list(ft.new_feature_info(config.TREF_QUANTILES))


# --- T020: LDA hai lớp và nhiều lớp (B6.4) --------------------------------------------------------------
def _lda_hand_example():
    # Lớp 0: (0,0), (2,2) -> m0 = (1,1), tán xạ [[2,2],[2,2]]
    # Lớp 1: (3,0), (3,2) -> m1 = (3,1), tán xạ [[0,0],[0,2]]
    # S_W = [[2,2],[2,4]], S_W⁻¹ = 1/4·[[4,-2],[-2,2]], m1 − m0 = (2,0) -> S_W⁻¹(m1 − m0) = (2,-1) -> w = (2,-1)/√5
    X = np.array([[0.0, 0.0], [2.0, 2.0], [3.0, 0.0], [3.0, 2.0]])
    y = np.array([-1, -1, 1, 1])
    return X, y


def test_lda_two_class_matches_hand_calculation():
    X, y = _lda_hand_example()
    w = ft.lda_two_class(X, y)
    assert np.allclose(w, np.array([2.0, -1.0]) / np.sqrt(5.0))
    assert np.linalg.norm(w) == pytest.approx(1.0)


def test_lda_two_class_sign_points_to_larger_label_and_coding_does_not_matter():
    X, y = _lda_hand_example()
    w = ft.lda_two_class(X, y)
    z = X @ w
    assert z[y == 1].mean() > z[y == -1].mean()  # chiếu lớn hơn = lớp +1
    assert np.allclose(w, ft.lda_two_class(X, (y + 1) // 2))  # nhãn {0,1} cho cùng w


def test_lda_two_class_adds_ridge_and_warns_on_singular_within_scatter():
    X, y = _lda_hand_example()
    X = np.c_[X, 2.0 * X[:, 0]]  # cột thứ 3 cộng tuyến -> S_W suy biến
    with pytest.warns(RuntimeWarning, match="suy biến"):
        w = ft.lda_two_class(X, y)
    # Tính lại độc lập: S_W của ví dụ tay mở rộng cho cột 3 = 2·cột 1, rồi cộng ridge (đề B7.3).
    Xc = np.vstack([X[y == c] - X[y == c].mean(axis=0) for c in (-1, 1)])
    S_W = Xc.T @ Xc + config.LDA_SW_RIDGE * np.eye(3)
    expected = np.linalg.solve(S_W, X[y == 1].mean(axis=0) - X[y == -1].mean(axis=0))
    assert np.allclose(w, expected / np.linalg.norm(expected))


def test_lda_two_class_no_warning_when_within_scatter_is_full_rank():
    X, y = _lda_hand_example()
    with warnings.catch_warnings():
        warnings.simplefilter("error")  # có cảnh báo nào là test đỏ
        ft.lda_two_class(X, y)


def _three_blobs(n=60, seed=5):
    rng = np.random.default_rng(seed)
    centers = np.array([[0.0, 0.0, 0.0], [3.0, 1.0, 0.0], [0.0, 3.0, 1.0]])
    X = np.vstack([rng.normal(c, [1.0, 2.0, 0.5], size=(n, 3)) for c in centers])
    return X, np.repeat([0, 1, 2], n)


def _scatter(X, y):
    m = X.mean(0)
    S_W, S_B = np.zeros((X.shape[1],) * 2), np.zeros((X.shape[1],) * 2)
    for c in np.unique(y):
        Xc = X[y == c]
        S_W += (Xc - Xc.mean(0)).T @ (Xc - Xc.mean(0))
        S_B += len(Xc) * np.outer(Xc.mean(0) - m, Xc.mean(0) - m)
    return S_W, S_B


def test_lda_multiclass_solves_generalized_eigenproblem_like_scipy():
    from scipy.linalg import eigh

    X, y = _three_blobs()
    W = ft.lda_multiclass(X, y, 2)
    assert W.shape == (3, 2)
    assert np.allclose(np.linalg.norm(W, axis=0), 1.0)
    S_W, S_B = _scatter(X, y)
    lam_ref, V_ref = eigh(S_B, S_W)  # tham chiếu độc lập: trị riêng tổng quát tăng dần
    lam_ref, V_ref = lam_ref[::-1][:2], V_ref[:, ::-1][:, :2]
    for j in range(2):
        w = W[:, j]
        lam = (w @ S_B @ w) / (w @ S_W @ w)  # thương Rayleigh tổng quát
        assert lam == pytest.approx(lam_ref[j], rel=1e-9)
        assert np.allclose(S_B @ w, lam * S_W @ w, atol=1e-8 * np.linalg.norm(S_B))
        v = V_ref[:, j] / np.linalg.norm(V_ref[:, j])
        assert abs(w @ v) == pytest.approx(1.0, abs=1e-9)  # cùng hướng, có thể khác dấu


def test_lda_multiclass_with_two_classes_matches_two_class_direction():
    X, y = _three_blobs()
    keep = y < 2
    W = ft.lda_multiclass(X[keep], y[keep], 1)
    w = ft.lda_two_class(X[keep], y[keep])
    assert abs(float(W[:, 0] @ w)) == pytest.approx(1.0, abs=1e-9)


def test_lda_multiclass_rejects_k_above_c_minus_1():
    X, y = _three_blobs()
    with pytest.raises(ValueError):
        ft.lda_multiclass(X, y, 3)  # 3 lớp -> tối đa 2 hướng


# --- T020: bảng PCA (B6.3) -------------------------------------------------------------------------------
def test_pca_variance_table_matches_sklearn_and_reconstruction_formula():
    rng = np.random.default_rng(7)
    Z = rng.normal(size=(120, 4)) @ rng.normal(size=(4, 4))
    t = ft.pca_variance_table(Z)
    assert list(t["k"]) == [1, 2, 3, 4]
    assert (t["sai_lech_sklearn"] < 1e-6).all()
    assert t["ti_le_tich_luy"].iloc[-1] == pytest.approx(1.0)
    assert np.allclose(t["sai_so_tai_tao"], t["sai_so_tai_tao_cong_thuc"], atol=1e-10)
    assert t["sai_so_tai_tao"].iloc[-1] == pytest.approx(0.0, abs=1e-10)  # giữ đủ d thành phần thì tái tạo đúng
    assert np.all(np.diff(t["sai_so_tai_tao"]) <= 1e-12)  # thêm thành phần thì sai số không tăng


def test_pca_loading_table_columns_are_unit_and_orthogonal():
    rng = np.random.default_rng(8)
    Z = rng.normal(size=(50, 3)) @ rng.normal(size=(3, 3))
    L = ft.pca_loading_table(Z, ["a", "b", "c"]).to_numpy()
    assert np.allclose(L.T @ L, np.eye(3), atol=1e-10)


# --- T020: chọn đặc trưng (B6.4) -------------------------------------------------------------------------------
def _regression_split(seed=11):
    """Đích chỉ phụ thuộc cột 0 và cột 2 (cột 1, 3, 4 là nhiễu); y dương để MAPE xác định."""
    rng = np.random.default_rng(seed)
    out = []
    for n in (400, 200):
        Z = rng.normal(size=(n, 5))
        y = 1000.0 + 80.0 * Z[:, 0] - 50.0 * Z[:, 2] + rng.normal(scale=5.0, size=n)
        out.append((Z, y, np.arange(n) // 50))  # 50 "giờ" mỗi tuần
    return out


def test_sfs_forward_picks_informative_columns_first_and_path_decreases():
    (Z_tr, y_tr, _), (Z_va, y_va, w_va) = _regression_split()
    kept, path = ft.sfs_forward(Z_tr, y_tr, Z_va, y_va, w_va)
    assert kept[:2] == [0, 2]  # cột 0 có hệ số lớn hơn nên vào trước
    assert len(path) == len(kept) + 1
    assert all(b < a for a, b in zip(path, path[1:]))  # mỗi bước giữ lại đều làm MAPE val giảm


def test_sfs_forward_empty_model_is_train_mean():
    (Z_tr, y_tr, _), (Z_va, y_va, w_va) = _regression_split()
    from src import evaluate

    _, path = ft.sfs_forward(Z_tr, y_tr, Z_va, y_va, w_va)
    assert path[0] == pytest.approx(evaluate.weekly_mape(y_va, np.full_like(y_va, y_tr.mean()), w_va))


def test_lasso_select_larger_alpha_keeps_fewer_and_finds_true_columns():
    (Z_tr, y_tr, _), (Z_va, y_va, w_va) = _regression_split()
    rows = ft.lasso_select(Z_tr, y_tr, Z_va, y_va, w_va, alphas=(0.01, 10.0, 1000.0))
    assert [r["alpha"] for r in rows] == [0.01, 10.0, 1000.0]
    counts = [len(r["cols"]) for r in rows]
    assert counts == sorted(counts, reverse=True)
    assert rows[1]["cols"] == [0, 2]  # α vừa phải: chỉ còn hai cột thật
    assert rows[2]["cols"] == []      # α rất lớn: mọi hệ số về 0, chỉ còn hệ số tự do
    assert all(r["hoi_tu"] for r in rows)


# --- T020: LDA 3 loại ngày (B6.4) ------------------------------------------------------------------------------
def _three_days():
    import pandas as pd

    # Thứ Năm 07/01/2016 (làm việc, giờ 23 bật cờ do lùi 1 giờ), Thứ Sáu 08/01 (lễ, 23 giờ bật cờ), Thứ Bảy 09/01.
    t = pd.date_range("2016-01-07", periods=72, freq="h")
    holiday = np.zeros(72, dtype=int)
    holiday[23:47] = 1
    load = 1000.0 + 100.0 * np.sin(2 * np.pi * np.arange(72) / 24)
    return pd.DataFrame({"datetime": t, "nat_demand": load, "holiday": holiday})


def test_day_profiles_labels_and_rows_average_to_one():
    P, label = ft.day_profiles(_three_days())
    assert P.shape == (3, 24)
    assert np.allclose(P.mean(axis=1), 1.0)
    assert label.tolist() == [0, 2, 1]  # 1 giờ cờ lễ không đủ thành ngày lễ; 23 giờ thì đủ


def test_lda_eigvals_match_scipy_generalized_eigenvalues():
    from scipy.linalg import eigh

    X, y = _three_blobs()
    W = ft.lda_multiclass(X, y, 2)
    S_W, S_B = _scatter(X, y)
    lam_ref = eigh(S_B, S_W, eigvals_only=True)[::-1][:2]
    assert np.allclose(ft.lda_eigvals(X, y, W), lam_ref, rtol=1e-9)


def test_nearest_mean_predict_separates_far_blobs():
    rng = np.random.default_rng(3)
    centers = np.array([[0.0, 0.0], [10.0, 0.0], [0.0, 10.0]])
    Z = np.vstack([rng.normal(c, 0.5, size=(20, 2)) for c in centers])
    y = np.repeat([0, 1, 2], 20)
    assert (ft.nearest_mean_predict(Z, y, Z) == y).all()
    assert ft.nearest_mean_predict(Z, y, np.array([[9.0, 1.0]])).tolist() == [1]


# --- T021: R4 (đường ngày, ma trận nhầm lẫn, độ nhạy nhiệt độ) ---------------------------------------------------
def test_day_types_matches_day_profiles_labels():
    df = _three_days()
    _, label = ft.day_profiles(df)
    assert ft.day_types(df).tolist() == label.tolist() == [0, 2, 1]


def test_daily_pca_tables_shapes_ratios_and_scores():
    rng = np.random.default_rng(8)
    base = 1.0 + 0.3 * np.sin(2 * np.pi * np.arange(24) / 24)
    P = base + rng.normal(scale=0.05, size=(50, 24))
    P = P / P.mean(axis=1, keepdims=True)
    label = np.repeat([0, 1, 2], [30, 15, 5])
    P[label == 1] += 0.1 * np.cos(2 * np.pi * np.arange(24) / 24)  # cuối tuần lệch theo một hướng
    thanh_phan, phuong_sai, scores = ft.daily_pca_tables(P, label, k=3)
    assert list(thanh_phan.columns) == ["gio", "ho_so_tb", "PC1", "PC2", "PC3"] and len(thanh_phan) == 24
    assert np.allclose(thanh_phan["ho_so_tb"], P.mean(axis=0))
    V = thanh_phan[["PC1", "PC2", "PC3"]].to_numpy()
    assert np.allclose(V.T @ V, np.eye(3))  # các thành phần trực chuẩn
    assert np.all(np.diff(phuong_sai["ti_le_tich_luy"]) > 0) and phuong_sai["ti_le_tich_luy"].iloc[-1] <= 1
    assert scores.shape == (50, 3)
    assert np.isclose(phuong_sai.loc[0, "diem_tb_cuối_tuần"], scores[label == 1, 0].mean())


def test_confusion_table_counts_match_predictions():
    fit = {"y_train": np.array([0, 0, 1, 2]), "pred_train": np.array([0, 1, 1, 2]),
           "y_val": np.array([0, 1, 1, 2, 2]), "pred_val": np.array([0, 1, 2, 2, 1])}
    cm = ft.confusion_table(fit)
    val = cm[cm["tap"] == "val"].drop(columns=["tap", "thuc_te"]).to_numpy()
    assert val.tolist() == [[1, 0, 0], [0, 1, 1], [0, 1, 1]]  # hàng = thực tế, cột = dự đoán
    assert int(np.trace(val)) == int(np.sum(fit["y_val"] == fit["pred_val"]))
    assert cm[cm["tap"] == "train"].drop(columns=["tap", "thuc_te"]).to_numpy().sum() == 4


def test_temperature_sensitivity_recovers_known_slope():
    import pandas as pd

    from src import config

    rng = np.random.default_rng(9)
    n = (config.WARMUP_WEEKS + 4) * config.HOURS_PER_WEEK
    t = 27.0 + 3.0 * rng.standard_normal(n)
    slope = 50.0
    df = pd.DataFrame({"datetime": pd.date_range("2016-01-02", periods=n, freq="h"),
                       "nat_demand": 1000.0 + slope * t + rng.normal(scale=5.0, size=n),
                       "holiday": np.zeros(n, dtype=int), "week_idx": np.arange(n) // config.HOURS_PER_WEEK})
    for c in config.WEATHER_COLS:
        df[c] = t if c.startswith("T2M_") else 0.0
    sens = ft.temperature_sensitivity(df)
    assert len(sens) == 25 and sens["gio"].iloc[-1] == "tất cả"
    assert np.allclose(sens["do_nhay_don"], slope, rtol=0.02)
    assert np.allclose(sens["do_nhay_co_kiem_soat"], slope, rtol=0.02)
    assert (sens["so_gio"].iloc[:-1] == 4 * config.HOURS_PER_WEEK // 24).all()  # chỉ tính sau tuần khởi động
