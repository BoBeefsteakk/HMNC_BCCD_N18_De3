"""Kiểm thử cho src/hand_calc_huan.py (B7.1a — một bước GD hồi quy logistic).

Chỉ kiểm tra trên dữ liệu tổng hợp 6x2 để xác minh công thức sigmoid, BCE, gradient và đối chiếu <= 1e-4;
không sinh số cho Phụ lục A.
"""
import numpy as np

from src import hand_calc_huan as hch


def _synthetic_six_samples():
    X = np.array(
        [
            [1.2, 0.8, 1.0],
            [-0.9, -1.1, 1.0],
            [0.7, 1.4, 1.0],
            [-1.3, -0.5, 1.0],
            [1.5, 0.6, 1.0],
            [-0.4, -1.2, 1.0],
        ],
        dtype=np.float64,
    )
    y = np.array([1.0, 0.0, 1.0, 0.0, 1.0, 0.0], dtype=np.float64)
    return X, y


def test_sigmoid_and_bce_at_zero_weights():
    X, y = _synthetic_six_samples()
    w0 = np.zeros(3, dtype=np.float64)
    assert np.allclose(hch.sigmoid(X @ w0), 0.5, atol=1e-12)
    assert np.isclose(hch.bce_loss(w0, X, y), np.log(2.0), atol=1e-12)


def test_logistic_grad_matches_central_finite_diff():
    X, y = _synthetic_six_samples()
    w = np.array([0.25, -0.4, 0.1], dtype=np.float64)
    g = hch.logistic_grad(w, X, y)
    num = np.zeros_like(w)
    eps = 1e-6
    for i in range(len(w)):
        e = np.zeros_like(w)
        e[i] = eps
        num[i] = (hch.bce_loss(w + e, X, y) - hch.bce_loss(w - e, X, y)) / (2.0 * eps)
    rel_err = np.linalg.norm(g - num) / max(np.linalg.norm(g), 1e-12)
    assert rel_err < 1e-6


def test_one_step_logistic_gd_reduces_loss_and_matches_hand_formula():
    X, y = _synthetic_six_samples()
    res = hch.one_step_logistic_gd(X, y, eta=0.1)

    # Tại w(0) = 0: y_hat0 = 0.5, grad0 = (1/6) * X^T (0.5 - y)
    expected_grad0 = (X.T @ (0.5 - y)) / 6.0
    expected_w1 = -0.1 * expected_grad0

    assert np.allclose(res["y_hat0"], 0.5, atol=1e-12)
    assert np.isclose(res["loss0"], np.log(2.0), atol=1e-12)
    assert np.allclose(res["grad0"], expected_grad0, atol=1e-12)
    assert np.allclose(res["w1"], expected_w1, atol=1e-12)
    assert res["loss1"] < res["loss0"]


def test_verify_hand_calc_tolerance():
    X, y = _synthetic_six_samples()
    ref = hch.one_step_logistic_gd(X, y, eta=0.1)
    # Giả lập tính tay làm tròn 4 chữ số thập phân
    hand_rounded = {
        "loss0": round(ref["loss0"], 4),
        "grad0": np.round(ref["grad0"], 4),
        "w1": np.round(ref["w1"], 4),
        "loss1": round(ref["loss1"], 4),
    }
    diffs = hch.verify_hand_calc(hand_rounded, ref, tol=1e-4)
    assert max(diffs.values()) <= 1e-4
