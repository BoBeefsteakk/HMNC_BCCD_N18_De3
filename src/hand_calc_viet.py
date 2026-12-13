"""B7.1(b) và B7.3 – mã đối chiếu cho phần tính tay của Việt (Phụ lục A). Làm tròn 4 chữ số thập phân.

Dữ liệu: 6 mẫu của `hand_calc.two_feature_samples` (2 đặc trưng Fisher lớn nhất trên train, z-score theo train,
thứ tự duyệt +, −, +, −, +, − của `select_six_samples`). Nhãn {0, 1} của hàm đó đổi sang ±1 bằng 2y − 1.
Tính tay bắt đầu từ dữ kiện đã làm tròn 4 chữ số, nên mã cũng tính trên đúng các số đã làm tròn đó
(nếu tính trên số đầy đủ thì sai khác với tính tay có thể vượt 1e-4 chỉ vì làm tròn đầu vào).

  B7.1(b)  một epoch PLA, w̃(0) = 0, x̃ = (x, 1), η = 1: từng bước g, y·g, có cập nhật không, w̃ sau bước
  B7.3     PCA 6×2: trung bình, hiệp phương sai (chia n − 1), 2 trị riêng, 2 véc tơ riêng đơn vị (phần tử có trị
           tuyệt đối lớn nhất dương), tỉ lệ phương sai, tọa độ chiếu mẫu 1;
           LDA hai lớp: m+, m−, S_W, w ∝ S_W⁻¹(m+ − m−) với ‖w‖ = 1, giá trị chiếu 6 mẫu

Cách dùng (CHỈ in kết quả sau khi đã tính tay xong):
    python -m src.hand_calc_viet --input     # chỉ in dữ kiện để tính tay
    python -m src.hand_calc_viet             # in kết quả của mã để đối chiếu
"""
from __future__ import annotations

import numpy as np

from . import config, features, hand_calc

DECIMALS = 4  # đề B7: làm tròn 4 chữ số thập phân


def six_samples(seed: int):
    """(tên 2 đặc trưng, X 6×2 đã làm tròn 4 chữ số, y ±1) theo thứ tự duyệt của đề."""
    names, X, y01 = hand_calc.two_feature_samples(seed)
    return names, np.round(X, DECIMALS), 2 * y01 - 1


def pla_epoch_steps(X, y):
    """Một epoch PLA trên các mẫu theo đúng thứ tự hàng của X; X chưa có cột 1.

    Mỗi bước i: x̃_i = (x_i, 1), g = x̃_i·w̃, mẫu sai nếu y_i·g <= 0 (kể cả g = 0) thì w̃ <- w̃ + y_i·x̃_i.
    Trả danh sách dict (một dict mỗi bước) và w̃ cuối epoch. Cùng quy tắc với `perceptron.pla` (η = 1).
    """
    Xa = np.c_[np.asarray(X, dtype=np.float64), np.ones(len(X))]
    w = np.zeros(Xa.shape[1])
    steps = []
    for i, (x, yi) in enumerate(zip(Xa, y), start=1):
        g = float(x @ w)
        update = yi * g <= 0
        if update:
            w = w + yi * x
        steps.append({"buoc": i, "x_mo_rong": x, "y": int(yi), "g": g, "y_g": yi * g, "cap_nhat": bool(update),
                      "w_sau": w.copy()})
    return steps, w


def pca_6x2(X):
    """PCA của 6 mẫu × 2 đặc trưng bằng `features.pca`, thêm ma trận hiệp phương sai và tọa độ chiếu mẫu 1."""
    X = np.asarray(X, dtype=np.float64)
    res = features.pca(X, X.shape[1])
    Xc = X - res["mean"]
    return {"trung_binh": res["mean"], "hiep_phuong_sai": Xc.T @ Xc / (len(X) - 1), "tri_rieng": res["eigvals"],
            "vec_to_rieng (mỗi hàng)": res["components"], "ti_le_phuong_sai": res["explained_ratio"],
            "chieu_mau_1": Xc[0] @ res["components"].T}


def lda_6x2(X, y):
    """LDA hai lớp bằng `features.lda_two_class` (nhãn ±1 nên w ∝ S_W⁻¹(m+ − m−)), thêm m±, S_W và giá trị chiếu."""
    X = np.asarray(X, dtype=np.float64)
    m_pos, m_neg = X[y == 1].mean(axis=0), X[y == -1].mean(axis=0)
    S_W = sum((X[y == c] - m).T @ (X[y == c] - m) for c, m in ((1, m_pos), (-1, m_neg)))
    w = features.lda_two_class(X, y)
    return {"m_cong": m_pos, "m_tru": m_neg, "S_W": S_W, "w": w, "chieu_6_mau": X @ w}


def print_input(seed: int) -> None:
    """Chỉ in dữ kiện để tính tay: tên đặc trưng, 6 mẫu (4 chữ số), nhãn ±1, theo thứ tự duyệt."""
    names, X, y = six_samples(seed)
    print("đặc trưng:", names)
    for i, (x, yi) in enumerate(zip(X, y), start=1):
        print(f"mẫu {i}: x = ({x[0]:.4f}, {x[1]:.4f}) | y = {int(yi):+d}")


def print_results(seed: int) -> None:
    """In kết quả của mã cho B7.1(b) và B7.3. CHỈ chạy sau khi đã tính tay xong."""
    names, X, y = six_samples(seed)
    steps, _ = pla_epoch_steps(X, y)
    with np.printoptions(precision=DECIMALS, suppress=True):
        print("đặc trưng:", names)
        print("--- B7.1(b): một epoch PLA, w̃(0) = 0")
        for s in steps:
            print(f"bước {s['buoc']}: x̃ = {s['x_mo_rong']}, y = {s['y']:+d}, g = {s['g']:.4f}, y·g = {s['y_g']:.4f}, "
                  f"cập nhật = {'có' if s['cap_nhat'] else 'không'}, w̃ = {s['w_sau']}")
        print("--- B7.3: PCA 6×2")
        for key, value in pca_6x2(X).items():
            print(key, "=", value)
        print("--- B7.3: LDA hai lớp")
        for key, value in lda_6x2(X, y).items():
            print(key, "=", value)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", action="store_true", help="chỉ in dữ kiện để tính tay")
    args = ap.parse_args()
    (print_input if args.input else print_results)(config.get_seed())
