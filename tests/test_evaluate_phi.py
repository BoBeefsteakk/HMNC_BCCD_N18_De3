"""Test R1 (T015): MAPE theo tuần, chuẩn hóa theo train, bảng độ trễ."""
import numpy as np

from src import evaluate


def test_weekly_mape_averages_weeks_not_hours():
    y = np.array([100.0, 100.0, 100.0])
    y_hat = np.array([90.0, 90.0, 70.0])  # tuần 0: 10 %, tuần 1: 30 %
    assert np.isclose(evaluate.weekly_mape(y, y_hat, [0, 0, 1]), 20.0)


def test_zscore_uses_train_statistics_only():
    train = np.array([[0.0, 5.0], [2.0, 5.0]])
    other = np.array([[4.0, 6.0]])
    z_train, z_other = evaluate.zscore_by_train(train, other)
    assert np.allclose(z_train, [[-1.0, 0.0], [1.0, 0.0]])
    assert np.allclose(z_other, [[3.0, 1.0]])


def test_lag_table_has_no_invalid_feature():
    table = evaluate.lag_table()
    assert table["hop_le"].all()
    assert len(table) == len(set(table["dac_trung"]))


def test_per_week_mape_mean_equals_weekly_mape():
    y = np.array([100.0, 100.0, 200.0, 50.0])
    y_hat = np.array([90.0, 110.0, 150.0, 55.0])
    weeks = [3, 3, 7, 7]
    per = evaluate.per_week_mape(y, y_hat, weeks)
    assert np.allclose(per, [10.0, 17.5])
    assert np.isclose(per.mean(), evaluate.weekly_mape(y, y_hat, weeks))


def test_bootstrap_ci_brackets_mean_and_is_reproducible():
    per = np.array([3.0, 4.0, 5.0, 6.0, 9.0])
    lo, hi = evaluate.bootstrap_ci(per, n_boot=2000, seed=1)
    assert lo <= per.mean() <= hi and per.min() <= lo and hi <= per.max()
    assert (lo, hi) == evaluate.bootstrap_ci(per, n_boot=2000, seed=1)
    assert evaluate.bootstrap_ci(np.full(4, 2.5), seed=1) == (2.5, 2.5)


def test_pca_k_picks_smallest_k_reaching_threshold():
    Z = np.array([[3.0, 0.0, 0.0], [-3.0, 0.0, 0.0], [0.0, 2.0, 0.0], [0.0, -2.0, 0.0],
                  [0.0, 0.0, 1.0], [0.0, 0.0, -1.0]])  # phương sai theo trục tỉ lệ 9 : 4 : 1
    assert evaluate.pca_k(Z, threshold=9 / 14 - 1e-9) == 1
    assert evaluate.pca_k(Z, threshold=9 / 14 + 1e-9) == 2
    assert evaluate.pca_k(Z, threshold=13 / 14 + 1e-9) == 3


def test_filter_select_drops_near_duplicate_and_keeps_k():
    rng = np.random.default_rng(0)
    label = np.where(rng.random(400) > 0.5, 1, -1)
    strong = label + 0.3 * rng.normal(size=400)
    dup = strong + 1e-3 * rng.normal(size=400)      # |r| ~ 1 với strong: phải bị bỏ
    weak = label + 3.0 * rng.normal(size=400)
    noise = rng.normal(size=400)
    Z = np.column_stack([noise, strong, dup, weak])
    kept = evaluate.filter_select(Z, label, k=2, corr_max=0.95)
    assert len(kept) == 2 and kept[0] in (1, 2) and 3 in kept
    assert not {1, 2} <= set(kept)
