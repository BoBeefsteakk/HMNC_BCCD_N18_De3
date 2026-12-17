"""Kiểm thử cho src/cnd_compare.py (R2 — T029: so sánh với CND và mô hình cơ sở).

Không mở tập kiểm tra thật; kiểm tra trên dữ liệu tổng hợp và kiểm tra cổng chặn `guards.TestSetLockError`.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src import cnd_compare as cc
from src import config, data_prep, guards


def test_weekly_metrics_exact_values_and_peak_trough_energy():
    # 2 tuần x 4 giờ tổng hợp
    y_true = np.array([100.0, 200.0, 150.0, 50.0, 100.0, 100.0, 100.0, 100.0])
    y_pred = np.array([110.0, 180.0, 150.0, 60.0, 100.0, 100.0, 100.0, 100.0])
    week_idx = np.array([0, 0, 0, 0, 1, 1, 1, 1])

    df = cc.weekly_metrics(y_true, y_pred, week_idx)
    assert list(df["week_idx"]) == [0, 1]

    # Tuần 0: APE = [0.1, 0.1, 0.0, 0.2] -> MAPE = 10.0%
    w0 = df.iloc[0]
    assert w0["mape_pct"] == pytest.approx(10.0)
    assert w0["mae_mwh"] == pytest.approx(10.0)
    assert w0["rmse_mwh"] == pytest.approx(np.sqrt((100 + 400 + 0 + 100) / 4))
    assert w0["sai_so_dinh_mwh"] == pytest.approx(20.0)  # |200 - 180|
    assert w0["sai_so_day_mwh"] == pytest.approx(10.0)   # |50 - 60|
    assert w0["sai_so_nang_luong_mwh"] == pytest.approx(0.0)  # sum 500 vs 500

    # Tuần 1: khớp tuyệt đối
    w1 = df.iloc[1]
    assert w1["mape_pct"] == pytest.approx(0.0)
    assert w1["rmse_mwh"] == pytest.approx(0.0)


def test_compare_models_skill_score_and_weeks_beating_cnd():
    y_true = np.array([100.0, 100.0, 200.0, 200.0, 100.0, 100.0])
    week_idx = np.array([0, 0, 1, 1, 2, 2])
    preds = {
        cc.CND_KEY: np.array([105.0, 105.0, 210.0, 210.0, 105.0, 105.0]),          # 5% mỗi tuần
        cc.LAG336_KEY: np.array([110.0, 110.0, 220.0, 220.0, 110.0, 110.0]),       # 10% mỗi tuần
        cc.AVG24_KEY: np.array([108.0, 108.0, 216.0, 216.0, 108.0, 108.0]),        # 8% mỗi tuần
        "mo_hinh_tot": np.array([102.0, 102.0, 204.0, 204.0, 106.0, 106.0]),       # 2%, 2%, 6% -> thắng 2/3 tuần
    }
    summary, weekly = cc.compare_models(y_true, preds, week_idx)
    row = summary.set_index("mo_hinh").loc["mo_hinh_tot"]

    expected_mape = (2.0 + 2.0 + 6.0) / 3.0
    assert row["mape_pct"] == pytest.approx(expected_mape)
    assert row["skill_vs_cnd"] == pytest.approx(1.0 - expected_mape / 5.0)
    assert row["skill_vs_tre_336"] == pytest.approx(1.0 - expected_mape / 10.0)
    assert row["skill_vs_tb_tuan_2_4"] == pytest.approx(1.0 - expected_mape / 8.0)
    assert int(row["so_tuan_tot_hon_cnd"]) == 2
    assert row["ty_le_tuan_tot_hon_cnd_pct"] == pytest.approx(200.0 / 3.0)
    assert len(weekly) == 4 * 3


def test_baseline_predictions_aligns_lags_and_cnd_shift():
    # Tạo chuỗi 5 tuần liên tục (5 * 168 giờ), kiểm tra tuần cuối (tuần 4)
    n_hours = 5 * config.HOURS_PER_WEEK
    ts = pd.date_range("2020-01-04 00:00:00", periods=n_hours, freq="h")
    vals = np.arange(1000.0, 1000.0 + n_hours, dtype=np.float64)
    df_full = pd.DataFrame({config.TIME_COL: ts, config.TARGET_COL: vals})
    # CND ghi theo giờ kết thúc (+1h so với đầu giờ), khớp shift_hours = -1
    cnd_df = pd.DataFrame(
        {
            "cnd_ts": ts + pd.Timedelta(hours=1),
            data_prep.CND_COL: vals + 5.0,
        }
    )
    mask = np.zeros(n_hours, dtype=bool)
    mask[-config.HOURS_PER_WEEK :] = True

    preds = cc.baseline_predictions(df_full, mask, cnd_df=cnd_df, shift_hours=config.CND_SHIFT_HOURS)
    assert np.allclose(preds[cc.CND_KEY], vals[mask] + 5.0)
    assert np.allclose(preds[cc.LAG336_KEY], vals[mask] - config.BASELINE_LAG_HOURS)
    expected_avg_shift = np.mean(config.FEATURE_LAGS_HOURS)
    assert np.allclose(preds[cc.AVG24_KEY], vals[mask] - expected_avg_shift)


def test_evaluate_split_blocks_test_without_final_flag():
    with pytest.raises(guards.TestSetLockError):
        cc.evaluate_split("test_a", seed=config.get_seed(), final=False)
    with pytest.raises(guards.TestSetLockError):
        cc.evaluate_split("test_b", seed=config.get_seed(), final=False)
