"""B7 – tính tay đối chiếu với mã (in kết quả cho Phụ lục A). Làm tròn 4 chữ số thập phân.

Bài toán hai lớp "giờ cao điểm cần cảnh báo": hồi quy logistic dùng nhãn {0,1}, PLA dùng nhãn ±1.
Dùng HAI đặc trưng có tiêu chí Fisher lớn nhất, đã chuẩn hóa z-score theo tập huấn luyện.
Việc cần làm (mã phải khớp tính tay đến 1e-4):
  B7.1a  một bước GD theo lô, hồi quy logistic, 6 mẫu, w(0)=0, eta=0,1, J = trung bình BCE không chính quy hóa
  B7.1b  một epoch PLA trên 6 mẫu theo thứ tự quy định, w(0)=0
  B7.2   forward + backward mạng 2-2-1 (sigmoid, BCE) trên mẫu đầu, khởi tạo và eta=0,5 do đề cho; kiểm chứng >= 1 đạo hàm bằng sai phân hữu hạn
  B7.3   PCA 6x2 (chia n-1, dấu véc tơ riêng: thành phần có |giá trị| lớn nhất là dương) và LDA hai lớp (||w|| = 1)
"""
from __future__ import annotations

import numpy as np

from . import config, data_prep, evaluate, features


def select_six_samples(y_train, seed: int):
    """Chọn 6 mẫu theo ĐÚNG đoạn mã của đề (mục 3.3, B7): 3 mẫu +1 và 3 mẫu -1, thứ tự duyệt +,-,+,-,+,-.

    y_train: nhãn của bài toán hai lớp trên tập huấn luyện, theo thứ tự của tập huấn luyện (+1 / không phải +1).
    seed: SEED = 2026 + G.
    """
    rng = np.random.default_rng(seed)
    pos_idx = np.flatnonzero(y_train == 1)  # thứ tự của tập huấn luyện
    neg_idx = np.flatnonzero(y_train != 1)
    p = rng.choice(pos_idx, 3, replace=False)
    n = rng.choice(neg_idx, 3, replace=False)
    return [p[0], n[0], p[1], n[1], p[2], n[2]]  # thứ tự duyệt


def two_feature_samples(seed: int):
    """6 mẫu của B7: hai đặc trưng có Fisher lớn nhất trên train, z-score theo train; nhãn {0, 1}.

    Trả (tên 2 đặc trưng, X 6x2, y 6 phần tử) theo đúng thứ tự duyệt của select_six_samples.
    """
    X_all, y_load, _ = evaluate.model_tables()["train"]
    names = evaluate.model_tables()["cot"]
    train = data_prep.split_weeks(data_prep.load_raw())["train"]
    threshold = data_prep.peak_threshold(train[config.TARGET_COL].to_numpy())  # ngưỡng trên cả 209 tuần train
    label = np.where(y_load > threshold, 1, -1)
    scores = [features.fisher_score(X_all[:, j], label) for j in range(X_all.shape[1])]
    top = np.argsort(scores)[::-1][:2]
    Z, _ = evaluate.zscore_by_train(X_all[:, top], X_all[:, top])
    idx = select_six_samples(label, seed)
    return [names[j] for j in top], Z[idx], (label[idx] == 1).astype(np.float64)


def _sigmoid(z):
    return 1 / (1 + np.exp(-z))


def forward_221(x, params):
    """Lượt thuận mạng 2-2-1: z1 = W1 x + b1, a1 = sigmoid(z1), z2 = w2 · a1 + b2, y_hat = sigmoid(z2)."""
    z1 = params["W1"] @ x + params["b1"]
    a1 = _sigmoid(z1)
    z2 = params["w2"] @ a1 + params["b2"]
    return z1, a1, z2, _sigmoid(z2)


def bce(y, y_hat):
    """Binary cross-entropy của một mẫu, nhãn y thuộc {0, 1}."""
    return float(-(y * np.log(y_hat) + (1 - y) * np.log(1 - y_hat)))


def initial_params():
    """Tham số khởi tạo do đề cho (config.B72_*)."""
    return {"W1": np.array(config.B72_W1, dtype=np.float64), "b1": np.array(config.B72_B1, dtype=np.float64),
            "w2": np.array(config.B72_W2, dtype=np.float64), "b2": float(config.B72_B2)}


def step_221(x, y, params, eta):
    """Một bước forward + backward + cập nhật. Trả dict mọi đại lượng đề yêu cầu (không đổi `params` đầu vào)."""
    x = np.asarray(x, dtype=np.float64)
    z1, a1, z2, y_hat = forward_221(x, params)
    delta2 = y_hat - y  # sigmoid + BCE: dJ/dz2 rút gọn còn y_hat - y
    delta1 = params["w2"] * delta2 * a1 * (1 - a1)  # lan ngược qua w2 rồi nhân đạo hàm sigmoid
    grads = {"W1": np.outer(delta1, x), "b1": delta1, "w2": delta2 * a1, "b2": delta2}
    new = {k: params[k] - eta * grads[k] for k in params}  # tính hết gradient rồi mới cập nhật
    return {"z1": z1, "a1": a1, "z2": z2, "y_hat": y_hat, "J": bce(y, y_hat), "delta2": delta2, "delta1": delta1,
            "gradient": grads, "tham_so_moi": new, "J_sau": bce(y, forward_221(x, new)[3])}


def finite_diff_W1(x, y, params, row, col, eps=1e-6):
    """Đạo hàm dJ/dW1[row, col] bằng sai phân trung tâm, để kiểm một đạo hàm của backward."""
    values = []
    for sign in (1, -1):
        shifted = dict(params, W1=params["W1"].copy())
        shifted["W1"][row, col] += sign * eps
        values.append(bce(y, forward_221(x, shifted)[3]))
    return (values[0] - values[1]) / (2 * eps)


def print_b72(seed: int) -> None:
    """In đề bài (mẫu thứ nhất) rồi kết quả của mã. CHỈ chạy sau khi đã tính tay xong."""
    names, X, y = two_feature_samples(seed)
    res = step_221(X[0], y[0], initial_params(), config.B72_ETA)
    with np.printoptions(precision=4, suppress=True):
        print("đặc trưng:", names, "| x =", X[0], "| y =", y[0])
        for key, value in res.items():
            print(key, "=", value)
        print("sai phân hữu hạn dJ/dW1[0,0] =", finite_diff_W1(X[0], y[0], initial_params(), 0, 0))


def print_b72_input(seed: int) -> None:
    """Chỉ in dữ kiện để tính tay: tên đặc trưng, mẫu thứ nhất, nhãn."""
    names, X, y = two_feature_samples(seed)
    print("đặc trưng:", names)
    print("x =", np.round(X[0], 4), "| y =", int(y[0]))


def run(seed: int, final: bool = False) -> None:
    """B7 (Phụ lục A): in kết quả mã để đối chiếu với tính tay của cả nhóm. A.1 (a) Huấn: một bước GD logistic;
    A.1 (b) và A.3 Việt: một epoch PLA, PCA và LDA 6 × 2; A.2 Phi: mạng 2-2-1. Chỉ đọc train; `final` không đổi gì."""
    from . import hand_calc_huan, hand_calc_viet

    print("=== A.1 (a) B7.1a — Huấn: một bước GD theo lô, hồi quy logistic")
    hand_calc_huan.print_results(seed)
    print("=== A.1 (b), A.3 B7.1b, B7.3 — Việt: một epoch PLA; PCA và LDA 6 × 2")
    hand_calc_viet.print_results(seed)
    print("=== A.2 B7.2 — Phi: lan truyền thuận và ngược mạng 2-2-1")
    print_b72(seed)
