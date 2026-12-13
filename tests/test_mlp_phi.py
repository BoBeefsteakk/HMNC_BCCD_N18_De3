"""Kiểm phần MLP (T012) bằng ví dụ số trên slide và phép tính viết thẳng."""
import numpy as np

from src import mlp
from src.mlp import MLP


def _slide_net():
    """Mạng 3-2-1 sigmoid của slide 18, Chương 3 phần 2."""
    net = MLP([3, 2, 1], hidden="sigmoid", init="zeros")
    net.weights = [np.array([[-0.5, 1.0, -0.3], [0.8, -0.4, 0.6]]), np.array([[2.0, -1.5]])]
    net.biases = [np.array([0.0, -0.2]), np.array([-0.5])]
    return net


def test_forward_matches_slide_example():
    Z, A = _slide_net()._forward_cache(np.array([[1.2, -0.8, 0.5]]))
    assert np.allclose(Z[0], [[-1.55, 1.38]])
    assert np.allclose(A[1], [[0.1751, 0.7990]], atol=1e-4)
    assert np.allclose(Z[1], [[-1.3483]], atol=1e-4)
    assert np.array_equal(A[2], Z[1])  # tầng ra tuyến tính


def test_shapes_and_initialisation():
    net = MLP([3, 5, 4, 2], seed=1)
    assert [W.shape for W in net.weights] == [(5, 3), (4, 5), (2, 4)]
    assert all(np.all(b == 0) for b in net.biases)
    assert net.forward(np.ones((7, 3))).shape == (7, 2)
    assert all(np.all(W == 0) for W in MLP([3, 4, 1], init="zeros").weights)


def test_loss_is_half_mse_plus_l2():
    net = MLP([2, 1], init="zeros")
    net.weights = [np.array([[1.0, 2.0]])]
    X, y = np.array([[1.0, 1.0], [0.0, 1.0]]), np.array([1.0, 0.0])  # y_hat = 3, 2
    assert np.isclose(net.loss(X, y), (4 + 4) / 4)
    net.l2 = 0.1
    assert np.isclose(net.loss(X, y), 2 + 0.1 / 2 * 5)


# --- T012: backward, fit, kiểm gradient (B5.1, B5.2) ------------------------------------------------------
def test_backward_shapes_match_parameters():
    net = mlp.MLP([3, 5, 4, 1], seed=0)
    g = net.backward(np.ones((6, 3)), np.ones((6, 1)))
    assert [a.shape for a in g["dW"]] == [W.shape for W in net.weights]
    assert [a.shape for a in g["db"]] == [b.shape for b in net.biases]


def test_grad_check_table_passes_for_every_config_and_has_a_deep_net():
    from src import config

    table = mlp.grad_check_table(config.get_seed())
    assert table["dat"].all() and table["sai_so_tuong_doi"].max() <= config.GRAD_CHECK_TOL
    assert table["so_tang_an"].max() >= 2 and table["kien_truc"].nunique() >= 2  # đề B5.2


def test_fit_sgd_equals_momentum_with_beta_zero(monkeypatch):
    from src import config

    rng = np.random.default_rng(0)
    X, y = rng.normal(size=(20, 3)), rng.normal(size=(20, 1))
    a, b = mlp.MLP([3, 4, 1], seed=1), mlp.MLP([3, 4, 1], seed=1)
    monkeypatch.setattr(config, "B5_MOMENTUM_BETA", 0.0)
    a.fit(X, y, lr=0.05, epochs=5, batch_size=5, optimizer="sgd")
    b.fit(X, y, lr=0.05, epochs=5, batch_size=5, optimizer="momentum")
    assert all(np.array_equal(p, q) for p, q in zip(a.weights, b.weights))


def test_early_stopping_restores_best_weights():
    rng = np.random.default_rng(0)
    X, y = rng.normal(size=(40, 3)), rng.normal(size=(40, 1))  # nhãn ngẫu nhiên: val sớm hết cải thiện
    X_val, y_val = rng.normal(size=(20, 3)), rng.normal(size=(20, 1))
    net = mlp.MLP([3, 16, 1], seed=0)
    net.fit(X, y, lr=0.1, epochs=200, batch_size=8, X_val=X_val, y_val=y_val, patience=5)
    assert len(net.val_mse) < 200
    assert np.isclose(net.mse(X_val, y_val), min(net.val_mse))
    assert net.best_epoch == int(np.argmin(net.val_mse)) + 1
