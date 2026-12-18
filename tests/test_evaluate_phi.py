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


# --- B9.1 (T031) ---------------------------------------------------------------------------------------------------
def _weekly(tap, model, mapes, wins=None):
    import pandas as pd

    n = len(mapes)
    data = {c: [1.0] * n for c in evaluate.B91_METRICS}
    data["mape_pct"] = list(mapes)
    return pd.DataFrame({"tap": tap, "mo_hinh": model, "week_idx": range(n),
                         "tot_hon_cnd": wins if wins is not None else [False] * n, **data})


def test_summary_from_weekly_skill_and_wins():
    import pandas as pd
    from src import cnd_compare as cc

    weekly = pd.concat([_weekly("val", cc.CND_KEY, [4.0, 6.0]), _weekly("val", cc.LAG336_KEY, [8.0, 12.0]),
                        _weekly("val", cc.AVG24_KEY, [5.0, 5.0]), _weekly("val", "m", [3.0, 7.0], [True, False])])
    row = evaluate.summary_from_weekly(weekly, seed=1).set_index("mo_hinh").loc["m"]
    assert np.isclose(row["mape_pct"], 5.0)
    assert np.isclose(row["skill_vs_cnd"], 0.0)          # 1 − 5/5
    assert np.isclose(row["skill_vs_tre_336"], 0.5)      # 1 − 5/10
    assert row["so_tuan_tot_hon_cnd"] == 1
    assert 3.0 <= row["mape_ci95_duoi"] <= row["mape_pct"] <= row["mape_ci95_tren"] <= 7.0


@__import__("pytest").mark.skipif(not evaluate.data_prep.RAW_CONTINUOUS.exists(), reason="chưa có data/raw/continuous.csv")
def test_b91_context_dry_run_has_no_test_rows():
    ctx = evaluate.b91_context(("val",))
    assert set(ctx["eval"]) == {"val"}
    test_start = np.datetime64(evaluate.config.SPLITS["test_a"][0])
    assert (ctx["df"][evaluate.config.TIME_COL].to_numpy() < test_start).all()
    assert ctx["w_tr"].min() >= evaluate.config.WARMUP_WEEKS


def test_run_b91_opens_lock_only_with_final(monkeypatch, tmp_path):
    calls, opened = [], []
    empty = tuple(__import__("pandas").DataFrame() for _ in range(4))
    monkeypatch.setattr(evaluate.config, "TABLE_DIR", tmp_path)
    monkeypatch.setattr(evaluate, "b91_tables", lambda splits, seed=None: calls.append(splits) or empty)
    monkeypatch.setattr(evaluate.guards, "open_test_set", lambda final: opened.append(final))
    pd = __import__("pandas")
    empty = (pd.DataFrame({"tap": []}),) * 4
    monkeypatch.setattr(evaluate, "b91_tables", lambda splits, seed=None: calls.append(splits) or empty)
    monkeypatch.setattr(evaluate.data_prep, "load_raw", lambda: None)
    monkeypatch.setattr(evaluate.data_prep, "split_weeks", lambda df: {"train": pd.DataFrame({evaluate.config.TARGET_COL: [1.0]})})
    monkeypatch.setattr(evaluate, "error_analysis", lambda *a, **k: (pd.DataFrame(),) * 3)
    monkeypatch.setattr(evaluate, "paired_week_test", lambda *a, **k: pd.DataFrame())
    monkeypatch.setattr(evaluate, "plot_hourly_mape", lambda *a, **k: None)
    evaluate.run_b91(seed=1, final=False)
    assert calls == [("val",)] and opened == []
    evaluate.run_b91(seed=1, final=True)
    assert calls[1:] == [("val",), ("val", "test_a", "test_b")] and opened == [True]
    assert (tmp_path / "9_1_tong_hop_test.csv").exists()


def test_error_analysis_ranks_hours_and_flags_features():
    import pandas as pd
    from src import cnd_compare as cc

    t = pd.date_range("2019-01-05", periods=4, freq="h")
    hourly = pd.DataFrame({"tap": "val", "thoi_diem": t, "week_idx": 0, "holiday": [0, 0, 0, 1],
                           "y": [100.0, 100.0, 40.0, 100.0], "m": [99.0, 80.0, 50.0, 70.0], cc.CND_KEY: 100.0})
    weekly = pd.DataFrame({"tap": ["val"], "mo_hinh": ["m"], "week_idx": [0], "mape_pct": [15.0],
                           "mape_cnd_tuan_pct": [0.0], "sai_so_dinh_mwh": [1.0], "sai_so_day_mwh": [1.0]})
    gio, tuan, dac = evaluate.error_analysis(hourly, weekly, ref_median=100.0, model="m")
    assert list(gio["ape_pct"].round(1))[:3] == [30.0, 25.0, 20.0]       # 70 vs 100, 50 vs 40, 80 vs 100
    assert gio.loc[0, "co_ngày lễ"] and gio.loc[1, "co_tải thấp bất thường"]
    assert np.isclose(tuan.loc[0, "sai_so_tb_mwh"], (1 + 20 - 10 + 30) / 4)
    assert set(dac["dac_diem"]) >= {"ngày lễ", "tải thấp bất thường"}


def test_error_analysis_from_saved_adds_holiday_and_writes(monkeypatch, tmp_path):
    import pandas as pd
    from src import cnd_compare as cc

    t = pd.date_range("2019-07-06", periods=3, freq="h")
    pd.DataFrame({"tap": "test_a", "mo_hinh": evaluate.config.B91_MAIN_MODEL, "week_idx": [0], "mape_pct": [10.0],
                  "mape_cnd_tuan_pct": [1.0], "sai_so_dinh_mwh": [1.0], "sai_so_day_mwh": [1.0]}
                 ).to_csv(tmp_path / "9_2_theo_tuan_test.csv", index=False)
    pd.DataFrame({"tap": "test_a", "thoi_diem": t, "week_idx": 0, "y": 100.0, cc.CND_KEY: 100.0,
                  evaluate.config.B91_MAIN_MODEL: [90.0, 100.0, 120.0]}).to_csv(tmp_path / "9_3_du_bao_theo_gio_test.csv", index=False)
    raw = pd.DataFrame({evaluate.config.TIME_COL: t, "holiday": [0, 1, 0]})
    monkeypatch.setattr(evaluate.config, "TABLE_DIR", tmp_path)
    monkeypatch.setattr(evaluate.data_prep, "load_raw", lambda: raw)
    monkeypatch.setattr(evaluate.data_prep, "split_weeks", lambda df: {"train": pd.DataFrame({evaluate.config.TARGET_COL: [100.0]})})
    gio, _, _ = evaluate.error_analysis_from_saved("test", "test_a")
    assert gio.loc[0, "ape_pct"] == 20.0 and gio.loc[0, "loai_ngay"] == "cuối tuần"  # 06/07/2019 là thứ Bảy
    assert gio["co_ngày lễ"].sum() == 1
    assert (tmp_path / "9_5_loi_lon_theo_gio_test_a.csv").exists()


def test_paired_week_test_ci_and_wins():
    import pandas as pd

    w = pd.DataFrame({"tap": ["test_a"] * 6 + ["test_b"] * 6, "week_idx": [0, 0, 1, 1, 2, 2] * 2,
                      "mo_hinh": ["a", "b"] * 6, "mape_pct": [4, 5, 3, 5, 4, 6, 9, 5, 8, 5, 7, 5]})
    out = evaluate.paired_week_test(w, pairs=(("a", "b"),), seed=0).set_index("tap")
    assert list(out.index) == ["test_a", "test_b", "test (a+b)"]
    assert out.loc["test_a", "chenh_tb_diem_pct"] == -5 / 3 and out.loc["test_a", "so_tuan_a_tot_hon"] == 3
    assert out.loc["test_a", "co_y_nghia"] and out.loc["test_b", "co_y_nghia"]  # mọi d cùng dấu → CI không chứa 0
    assert out.loc["test (a+b)", "so_tuan"] == 6


def test_plot_hourly_mape_writes_png(tmp_path):
    import pandas as pd

    rows = [{"tap": t, "mo_hinh": m, "chieu": "gio_trong_ngay", "nhom": h, "mape_pct": 4.0 + h / 10}
            for t in evaluate.config.B91_TEST_SPLITS for m in evaluate.config.B66_PLOT_MODELS for h in range(24)]
    path = evaluate.plot_hourly_mape(pd.DataFrame(rows), tmp_path / "h.png")
    assert path.exists() and path.stat().st_size > 0
