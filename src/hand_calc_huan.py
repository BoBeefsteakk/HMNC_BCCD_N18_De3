"""B7.1(a) — Mã đối chiếu một bước GD theo lô cho hồi quy logistic trên 6 mẫu (Đỗ Minh Huấn).

Quy ước theo docs/DE3.md mục B7 và docs/CONVENTIONS.md mục 2–3:
- Dùng đúng 6 mẫu chung của `hand_calc.two_feature_samples(seed)` (2 đặc trưng có tiêu chí Fisher
  lớn nhất trên tập huấn luyện, chuẩn hóa z-score theo tập huấn luyện, thứ tự duyệt +, −, +, −, +, −).
- Tính tay bắt đầu từ dữ kiện X đã làm tròn 4 chữ số thập phân (DECIMALS = 4), nên mã cũng tính
  trên đúng các số đã làm tròn đó (đồng bộ với `src/hand_calc_viet.py`).
- Nhãn y ∈ {0, 1} (mẫu lớp +1 -> y = 1, lớp -1 -> y = 0).
- Ma trận mở rộng X̃ = [x1, x2, 1] (cột 1 ở cuối); khởi tạo w̃(0) = (0, 0, 0), tốc độ học η = 0,1.
- Hàm mất mát J(w̃) = -(1/n) * sum(y * ln(ŷ) + (1 - y) * ln(1 - ŷ)) (trung bình BCE, KHÔNG chính quy hóa).
- Sai khác giữa tính tay và mã phải <= 1e-4.

Cách dùng (CHỈ chạy in kết quả sau khi đã tự tính tay xong):
    python -m src.hand_calc_huan --input     # chỉ in dữ kiện 6 mẫu để tính tay
    python -m src.hand_calc_huan             # in kết quả của mã để đối chiếu <= 1e-4
"""
from __future__ import annotations

import numpy as np

from . import config, hand_calc

DECIMALS = 4  # đề B7: làm tròn 4 chữ số thập phân
B71A_ETA = 0.1  # đề B7.1(a): tốc độ học η = 0,1


def sigmoid(z: np.ndarray) -> np.ndarray:
    """Hàm kích hoạt logistic σ(z) = 1 / (1 + e^{-z}) ổn định số học (float64)."""
    z = np.asarray(z, dtype=np.float64)
    return np.where(z >= 0.0, 1.0 / (1.0 + np.exp(-z)), np.exp(z) / (1.0 + np.exp(z)))


def bce_loss(w: np.ndarray, X: np.ndarray, y: np.ndarray) -> float:
    """Trung bình Binary Cross-Entropy (không chính quy hóa), dùng log tự nhiên (ln)."""
    w = np.asarray(w, dtype=np.float64)
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    z = X @ w
    # Dạng ổn định số học: softplus(z) - y*z = ln(1 + e^z) - y*z
    loss_vec = np.logaddexp(0.0, z) - y * z
    return float(np.mean(loss_vec))


def logistic_grad(w: np.ndarray, X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Gradient giải tích của trung bình BCE: ∇J(w̃) = (1/n) * X̃ᵀ (ŷ - y)."""
    w = np.asarray(w, dtype=np.float64)
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    y_hat = sigmoid(X @ w)
    return (X.T @ (y_hat - y)) / len(y)


def one_step_logistic_gd(
    X: np.ndarray,
    y: np.ndarray,
    eta: float = B71A_ETA,
    w0: np.ndarray | None = None,
) -> dict[str, np.ndarray | float]:
    """Thực hiện đúng MỘT bước GD theo lô cho hồi quy logistic (B7.1a).

    Nhận X đã mở rộng X̃ = [x1, x2, 1] (n x 3) và y ∈ {0, 1}.
    Trả về từ điển gồm đầy đủ các đại lượng cần đối chiếu với tính tay:
      w0, z0, y_hat0, loss0, grad0, w1, z1, y_hat1, loss1.
    """
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    w_init = np.zeros(X.shape[1], dtype=np.float64) if w0 is None else np.asarray(w0, dtype=np.float64).copy()

    z0 = X @ w_init
    y_hat0 = sigmoid(z0)
    loss0 = bce_loss(w_init, X, y)
    grad0 = logistic_grad(w_init, X, y)

    w1 = w_init - float(eta) * grad0
    z1 = X @ w1
    y_hat1 = sigmoid(z1)
    loss1 = bce_loss(w1, X, y)

    return {
        "w0": w_init,
        "z0": z0,
        "y_hat0": y_hat0,
        "loss0": loss0,
        "grad0": grad0,
        "w1": w1,
        "z1": z1,
        "y_hat1": y_hat1,
        "loss1": loss1,
    }


def six_samples(seed: int) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Trả (tên 2 đặc trưng, X̃ 6x3 đã làm tròn 4 chữ số kèm cột 1 cuối, y ∈ {0, 1})."""
    names, X, y01 = hand_calc.two_feature_samples(seed)
    X_rounded = np.round(X, DECIMALS)
    X_aug = np.c_[X_rounded, np.ones(len(X_rounded), dtype=np.float64)]
    return names, X_aug, np.asarray(y01, dtype=np.float64)


def verify_hand_calc(
    hand: dict[str, np.ndarray | float],
    ref: dict[str, np.ndarray | float],
    tol: float = 1e-4,
) -> dict[str, float]:
    """So sánh kết quả tính tay với kết quả mã; trả về sai số lớn nhất từng đại lượng (đạt khi <= tol)."""
    diffs: dict[str, float] = {}
    for key, h_val in hand.items():
        if key not in ref:
            raise KeyError(f"Không có khóa '{key}' trong kết quả đối chiếu")
        diffs[key] = float(
            np.max(np.abs(np.asarray(h_val, dtype=np.float64) - np.asarray(ref[key], dtype=np.float64)))
        )
    return diffs


def print_input(seed: int) -> None:
    """Chỉ in dữ kiện 6 mẫu đầu vào (làm tròn 4 chữ số) để tự tính tay, không in đáp án."""
    names, X_aug, y = six_samples(seed)
    print("Đặc trưng (top-2 Fisher chung từ hand_calc.two_feature_samples):", names)
    print(f"Khởi tạo: w̃(0) = (0, 0, 0), tốc độ học η = {B71A_ETA}, J = trung bình BCE không chính quy hóa")
    for i, (x, yi) in enumerate(zip(X_aug, y), start=1):
        print(f"Mẫu {i}: x̃_{i} = ({x[0]:+.4f}, {x[1]:+.4f}, {x[2]:.0f}) | y_{i} = {int(yi)}")


def print_results(seed: int) -> None:
    """In kết quả của mã cho B7.1(a). CHỈ chạy sau khi đã tự tính tay xong."""
    names, X_aug, y = six_samples(seed)
    res = one_step_logistic_gd(X_aug, y, eta=B71A_ETA)
    with np.printoptions(precision=DECIMALS, suppress=True):
        print("Đặc trưng:", names)
        print("--- B7.1(a): một bước GD theo lô cho hồi quy logistic, w̃(0) = 0, η = 0,1")
        print("z(0)     =", res["z0"])
        print("ŷ(0)     =", res["y_hat0"])
        print(f"J(w̃(0))  = {res['loss0']:.{DECIMALS}f}")
        print("∇J(w̃(0)) =", res["grad0"])
        print("w̃(1)     =", res["w1"])
        print("z(1)     =", res["z1"])
        print("ŷ(1)     =", res["y_hat1"])
        print(f"J(w̃(1))  = {res['loss1']:.{DECIMALS}f}")


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", action="store_true", help="chỉ in dữ kiện 6 mẫu để tính tay")
    args = ap.parse_args()
    (print_input if args.input else print_results)(config.get_seed())
