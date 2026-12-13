"""Test B7.1(b), B7.3 (T022) trên đầu vào giả, không phải 6 mẫu của Phụ lục A."""
import numpy as np
import pytest

from src import hand_calc_viet as hv
from src import perceptron as pc

# 6 mẫu giả, thứ tự +, −, +, −, +, − như đề
X = np.array([[1.2, 0.4], [-0.3, -1.1], [0.8, 1.5], [0.1, -0.2], [2.0, -0.7], [-1.4, 0.3]])
Y = np.array([1, -1, 1, -1, 1, -1])


def test_pla_epoch_matches_perceptron_pla_one_epoch():
    steps, w = hv.pla_epoch_steps(X, Y)
    w_ref, _ = pc.pla(np.c_[X, np.ones(len(X))], Y, max_epochs=1)
    assert np.allclose(w, w_ref)
    assert steps[0]["g"] == 0 and steps[0]["cap_nhat"]  # w̃(0) = 0 nên g = 0, tính là sai và phải cập nhật
    assert np.allclose(steps[0]["w_sau"], [1.2, 0.4, 1.0])


def test_pla_epoch_steps_follow_update_rule():
    steps, _ = hv.pla_epoch_steps(X, Y)
    w = np.zeros(3)
    for s in steps:
        assert s["g"] == pytest.approx(s["x_mo_rong"] @ w)
        assert s["cap_nhat"] == (s["y"] * s["g"] <= 0)
        w = w + s["y"] * s["x_mo_rong"] if s["cap_nhat"] else w
        assert np.allclose(s["w_sau"], w)


def test_pca_6x2_matches_numpy_covariance_and_sign_rule():
    res = hv.pca_6x2(X)
    assert np.allclose(res["hiep_phuong_sai"], np.cov(X, rowvar=False))  # np.cov chia n − 1
    V = res["vec_to_rieng (mỗi hàng)"]
    assert np.allclose(V @ V.T, np.eye(2))
    assert np.all(V[np.arange(2), np.argmax(np.abs(V), axis=1)] > 0)  # quy ước dấu B7.3
    assert np.allclose(res["hiep_phuong_sai"] @ V.T, V.T * res["tri_rieng"])  # C·v = λ·v
    assert res["ti_le_phuong_sai"].sum() == pytest.approx(1.0)


def test_lda_6x2_direction_unit_and_proportional_to_sw_inv_mean_diff():
    res = hv.lda_6x2(X, Y)
    ref = np.linalg.solve(res["S_W"], res["m_cong"] - res["m_tru"])
    assert np.linalg.norm(res["w"]) == pytest.approx(1.0)
    assert np.allclose(res["w"], ref / np.linalg.norm(ref))
    assert np.allclose(res["chieu_6_mau"], X @ res["w"])
