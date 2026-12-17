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


def test_classification_scores_counts_positive_class():
    label = np.array([1, 1, -1, -1, -1])
    pred = np.array([1, -1, 1, -1, -1])  # TP 1, FN 1, FP 1, TN 2
    s = evaluate.classification_scores(label, pred)
    assert np.isclose(s["ti_le_loi_pct"], 40.0)
    assert np.isclose(s["precision"], 0.5) and np.isclose(s["recall"], 0.5) and np.isclose(s["f1"], 0.5)
    assert evaluate.classification_scores(label, -np.ones(5))["f1"] == 0.0  # không dự đoán +1: không chia 0


def test_sign_treats_zero_as_negative():
    assert evaluate._sign(np.array([-2.0, 0.0, 3.0])).tolist() == [-1, -1, 1]


def test_perceptron_loss_ignores_correct_points_near_boundary():
    w = np.array([1.0, 0.0])                      # g = x (cột 1 ở cuối, hệ số tự do 0)
    Xa = np.array([[0.5, 1.0], [3.0, 1.0], [-2.0, 1.0]])
    label = np.array([1, 1, 1])                   # mẫu 0 đúng sát biên, mẫu 1 đúng xa, mẫu 2 sai
    parts = evaluate.perceptron_loss_parts(w, Xa, label)
    assert np.isclose(parts["j_p_tren_n"], 2.0 / 3)   # chỉ mẫu sai góp: −y·g = 2
    assert parts["so_mau_dung_sat_bien"] == 1


def test_day_kind_holiday_beats_weekend():
    times = ["2019-01-04 10:00", "2019-01-05 10:00", "2019-01-06 10:00", "2019-01-07 10:00"]  # Thứ Sáu..Thứ Hai
    kinds = evaluate.day_kind(times, [0, 0, 1, 0])
    assert kinds.tolist() == ["làm việc", "cuối tuần", "lễ", "làm việc"]


def test_group_mape_per_group():
    out = evaluate.group_mape([100.0, 100.0, 200.0], [90.0, 110.0, 100.0], ["a", "a", "b"])
    assert out == {"a": (2, 10.0), "b": (1, 50.0)}


def test_change_point_finds_level_shift():
    series = np.r_[np.zeros(30), np.full(40, 5.0)]
    k, before, after = evaluate.change_point(series, min_seg=5)
    assert (k, before, after) == (30, 0.0, 5.0)


def test_weighted_ridge_equals_ridge_when_weights_equal():
    rng = np.random.default_rng(0)
    A = np.column_stack([rng.normal(size=(50, 3)), np.ones(50)])
    y = rng.normal(size=50)
    from src import optim_linear
    assert np.allclose(evaluate.weighted_ridge(A, y, 0.1, np.full(50, 7.0)), optim_linear.ridge_closed_form(A, y, 0.1))
    w0 = evaluate.weighted_ridge(A, y, 0.1, np.r_[np.ones(25), np.full(25, 1e-9)])  # gần như chỉ học nửa đầu
    assert np.allclose(w0, optim_linear.ridge_closed_form(A[:25], y[:25], 0.1), atol=1e-6)
