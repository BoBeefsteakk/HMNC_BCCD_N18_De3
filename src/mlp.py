"""B5 – MLP hồi quy bằng NumPy: lan truyền thuận/ngược (BP1–BP4), cập nhật mini-batch, kiểm tra gradient.

Khối chấm: B5.1–B5.5 (2,0 điểm — khối lớn nhất).
Đề 3: tầng ra TUYẾN TÍNH + MSE; chuẩn hóa biến mục tiêu (khớp trên train); mỗi giờ cần dự báo là một mẫu.
KHÔNG dùng autograd (đề mục 2.4). sklearn MLPRegressor / PyTorch chỉ để ĐỐI CHỨNG (B5.5).

Giao diện (tests/test_interfaces.py kiểm):
  MLP(layer_sizes, hidden="tanh"|"sigmoid"|"relu", init="xavier"|"he"|"zeros", seed=0)   # >= 2 hàm kích hoạt ẩn
  .forward(X) -> y_hat           .loss(X, y) -> float (MSE, có thể + L2)
  .backward(X, y) -> grads       # theo δ(l)
  .fit(X, y, lr, epochs, batch_size, optimizer="sgd"|"momentum", l2=0.0)
  .predict(X)
  .grad_check(X, y, eps=1e-6) -> dict[tên ma trận trọng số -> sai số tương đối]   # <= 1e-6 (float64), >= 2 kiến trúc, 1 kiến trúc >= 2 tầng ẩn
"""
from __future__ import annotations

import numpy as np

from src import config


def _sigmoid(z):
    return 1 / (1 + np.exp(-z))


def _relu(z):
    return np.maximum(z, 0.0)


ACTIVATIONS = {"tanh": np.tanh, "sigmoid": _sigmoid, "relu": _relu}
INITS = ("xavier", "he", "zeros")


class MLP:
    """Mạng nhiều lớp: tầng ẩn dùng ``hidden``, tầng ra tuyến tính. Mẫu xếp theo HÀNG.

    W[l] có kích thước (d_l, d_(l-1)), b[l] có d_l phần tử (ký hiệu theo slide Chương 3).
    """

    def __init__(self, layer_sizes, hidden="tanh", init="xavier", seed=0):
        if len(layer_sizes) < 2:
            raise ValueError("layer_sizes cần ít nhất tầng vào và tầng ra")
        if hidden not in ACTIVATIONS:
            raise ValueError(f"hidden phải thuộc {sorted(ACTIVATIONS)}")
        if init not in INITS:
            raise ValueError(f"init phải thuộc {INITS}")
        self.layer_sizes = list(layer_sizes)
        self.hidden = hidden
        self.seed = seed  # dùng lại để xáo thứ tự mẫu trong fit
        self.l2 = 0.0  # hệ số chính quy hóa L2; fit() sẽ gán
        rng = np.random.default_rng(seed)
        self.weights, self.biases = [], []
        for n_in, n_out in zip(self.layer_sizes[:-1], self.layer_sizes[1:]):
            if init == "xavier":
                std = np.sqrt(2 / (n_in + n_out))  # Var(w) = 2/(n_in + n_out)
            elif init == "he":
                std = np.sqrt(2 / n_in)  # Var(w) = 2/n_in
            else:
                std = 0.0  # "zeros": mọi trọng số bằng 0 (thí nghiệm đối xứng, B5.3)
            self.weights.append(std * rng.standard_normal((n_out, n_in)))
            self.biases.append(np.zeros(n_out))

    def _forward_cache(self, X):
        """Lan truyền thuận, giữ lại Z[l] và A[l] cho lan truyền ngược. A[0] = X."""
        A = [np.asarray(X, dtype=np.float64)]
        Z = []
        phi = ACTIVATIONS[self.hidden]
        last = len(self.weights) - 1
        for l, (W, b) in enumerate(zip(self.weights, self.biases)):
            z = A[-1] @ W.T + b  # (n, d_(l-1)) @ (d_(l-1), d_l) + (d_l,)
            Z.append(z)
            A.append(z if l == last else phi(z))  # tầng ra tuyến tính: a = z
        return Z, A

    def forward(self, X):
        """Trả y_hat kích thước (n, d_L)."""
        return self._forward_cache(X)[1][-1]

    def loss(self, X, y):
        """J = 1/(2n) * tổng (y_hat - y)^2 + (l2/2) * tổng W^2 (không phạt bias).

        Hệ số 1/2 để đạo hàm theo đầu ra là (y_hat - y)/n (BP1 dạng lô).
        """
        y_hat = self.forward(X)
        y = np.asarray(y, dtype=np.float64).reshape(y_hat.shape)
        data_term = np.sum((y_hat - y) ** 2) / (2 * y_hat.shape[0])
        reg_term = self.l2 / 2 * sum(np.sum(W**2) for W in self.weights)
        return float(data_term + reg_term)

    def _phi_prime(self, z, a):
        """Đạo hàm của hàm kích hoạt ẩn tại z (a = phi(z) đã tính sẵn ở lượt thuận)."""
        if self.hidden == "tanh":
            return 1 - a**2
        if self.hidden == "sigmoid":
            return a * (1 - a)
        return (z > 0).astype(np.float64)  # relu

    def backward(self, X, y):
        """Gradient của J theo mọi W, b (BP1–BP4, dạng lô). Trả {"dW": [...], "db": [...]} cùng thứ tự tầng.

        delta[l] = dJ/dZ[l] có kích thước (n, d_l). Tính hết gradient rồi mới cập nhật (làm ở fit).
        """
        Z, A = self._forward_cache(X)
        n = A[0].shape[0]
        y = np.asarray(y, dtype=np.float64).reshape(A[-1].shape)
        n_layers = len(self.weights)
        dW, db = [None] * n_layers, [None] * n_layers
        delta = (A[-1] - y) / n  # BP1: tầng ra tuyến tính + J = 1/(2n) tổng (y_hat - y)^2
        for l in range(n_layers - 1, -1, -1):
            dW[l] = delta.T @ A[l] + self.l2 * self.weights[l]  # BP3 (+ đạo hàm của (l2/2) W^2)
            db[l] = delta.sum(axis=0)  # BP4: cộng theo mẫu
            if l > 0:
                delta = (delta @ self.weights[l]) * self._phi_prime(Z[l - 1], A[l])  # BP2
        return {"dW": dW, "db": db}

    def fit(self, X, y, lr, epochs, batch_size, optimizer="sgd", l2=0.0):
        """Huấn luyện mini-batch: mỗi epoch xáo mẫu, chia lô `batch_size`, mỗi lô một bước cập nhật.

        optimizer="sgd":      w <- w - lr * g
        optimizer="momentum": v <- beta*v - lr*g ; w <- w + v   (beta = config.B5_MOMENTUM_BETA)
        Trả list J (trên toàn bộ X, y) cuối mỗi epoch.
        """
        if optimizer not in ("sgd", "momentum"):
            raise ValueError('optimizer phải là "sgd" hoặc "momentum"')
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64).reshape(len(X), -1)
        self.l2 = l2
        beta = config.B5_MOMENTUM_BETA if optimizer == "momentum" else 0.0  # beta = 0 thì v = -lr*g, đúng SGD
        v_w = [np.zeros_like(W) for W in self.weights]
        v_b = [np.zeros_like(b) for b in self.biases]
        rng = np.random.default_rng(self.seed)
        history = []
        for _ in range(epochs):
            order = rng.permutation(len(X))
            for start in range(0, len(X), batch_size):
                idx = order[start:start + batch_size]
                grads = self.backward(X[idx], y[idx])  # tính xong gradient MỌI tầng rồi mới cập nhật
                for l in range(len(self.weights)):
                    v_w[l] = beta * v_w[l] - lr * grads["dW"][l]
                    v_b[l] = beta * v_b[l] - lr * grads["db"][l]
                    self.weights[l] += v_w[l]
                    self.biases[l] += v_b[l]
            history.append(self.loss(X, y))
        return history

    def predict(self, X):
        """Dự báo y_hat (n, d_L); không đổi tham số."""
        return self.forward(X)

    def grad_check(self, X, y, eps=1e-6):
        """So gradient của backward với sai phân trung tâm (J(p+eps) - J(p-eps)) / (2 eps) từng phần tử.

        Trả {"W1": sai số, "b1": ..., ...}; sai số tương đối = ||g_bp - g_num|| / (||g_bp|| + ||g_num||).
        """
        grads = self.backward(X, y)
        errors = {}
        params = [("W", self.weights, grads["dW"]), ("b", self.biases, grads["db"])]
        for prefix, arrays, g_bp in params:
            for l, (arr, g) in enumerate(zip(arrays, g_bp), start=1):
                g_num = np.zeros_like(arr)
                for idx in np.ndindex(arr.shape):
                    old = arr[idx]
                    arr[idx] = old + eps
                    j_plus = self.loss(X, y)
                    arr[idx] = old - eps
                    j_minus = self.loss(X, y)
                    arr[idx] = old  # trả lại giá trị cũ
                    g_num[idx] = (j_plus - j_minus) / (2 * eps)
                denom = np.linalg.norm(g) + np.linalg.norm(g_num)
                errors[f"{prefix}{l}"] = 0.0 if denom == 0 else float(np.linalg.norm(g - g_num) / denom)
        return errors


def grad_check_table(seed: int):
    """Bảng sai số kiểm gradient (B5.2): mỗi dòng một ma trận trọng số hoặc bias của một cấu hình.

    Dữ liệu ngẫu nhiên nhỏ (float64), không dùng dữ liệu thật; sai số tương đối phải <= config.GRAD_CHECK_TOL.
    """
    import pandas as pd

    rng = np.random.default_rng(seed)
    X = rng.normal(size=(config.GRAD_CHECK_N, config.GRAD_CHECK_D))
    y = rng.normal(size=(config.GRAD_CHECK_N, 1))
    rows = []
    for sizes, hidden, init, l2 in config.GRAD_CHECK_CONFIGS:
        net = MLP([config.GRAD_CHECK_D, *sizes, 1], hidden=hidden, init=init, seed=seed)
        net.l2 = l2
        for name, err in net.grad_check(X, y).items():
            rows.append({
                "kien_truc": "-".join(str(d) for d in net.layer_sizes), "so_tang_an": len(sizes), "kich_hoat": hidden,
                "khoi_tao": init, "l2": l2, "tham_so": name, "sai_so_tuong_doi": err,
                "dat": err <= config.GRAD_CHECK_TOL,
            })
    return pd.DataFrame(rows)


def run(seed: int, final: bool = False) -> None:
    """B5.2: ghi bảng kiểm gradient. Các thí nghiệm B5.3–B5.5 (kiến trúc, khởi tạo, SGD/momentum, L2, đối chứng) thêm ở T013."""
    table = grad_check_table(seed)
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    out = config.TABLE_DIR / "5_1_mlp_grad_check.csv"
    table.to_csv(out, index=False)
    print(f"B5.2: sai số lớn nhất {table['sai_so_tuong_doi'].max():.2e} (ngưỡng {config.GRAD_CHECK_TOL:.0e}); đã ghi {out.name}")
