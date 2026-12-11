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
