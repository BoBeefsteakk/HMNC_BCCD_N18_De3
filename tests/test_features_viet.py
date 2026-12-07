"""Test bổ sung cho B6 (T007): ví dụ nhỏ tính tay được và quy ước dấu PCA.

Bổ sung cho tests/test_interfaces.py (test_b6_*), không thay thế.
"""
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
