"""Test B7.2 (T014) trên đầu vào giả, không phải mẫu của Phụ lục A."""
import numpy as np

from src import hand_calc as hc


def test_gradient_matches_finite_difference():
    x, y, params = np.array([0.7, -1.1]), 1.0, hc.initial_params()
    res = hc.step_221(x, y, params, eta=0.5)
    for row in range(2):
        for col in range(2):
            num = hc.finite_diff_W1(x, y, params, row, col)
            assert np.isclose(res["gradient"]["W1"][row, col], num, rtol=1e-6, atol=1e-9)


def test_step_reduces_loss_and_keeps_input_params():
    params = hc.initial_params()
    before = params["W1"].copy()
    res = hc.step_221(np.array([0.7, -1.1]), 0.0, params, eta=0.5)
    assert res["J_sau"] < res["J"]
    assert np.array_equal(params["W1"], before)
