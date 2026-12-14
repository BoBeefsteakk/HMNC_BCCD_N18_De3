---
id: T017
title: Tính tay một bước GD logistic
phase: P3
checklist: B7.1
owner: huan
status: review
due: 10/12/2026
files: src/hand_calc_huan.py,tests/test_hand_calc_huan.py,results/tables,results/figures,docs/trace_huan.md
depends: -
---
# T017 — Tính tay một bước GD logistic

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
B7.1(a): tự tính một bước GD theo lô cho hồi quy logistic trên 6 mẫu (w̃(0) = 0, η = 0,1, J = trung bình BCE).

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B7.1)
- `docs/DE3.md` mục B7; `hand_calc.select_six_samples`; `features.fisher_score`.

## Không được làm
- AI không làm thay phần tính tay và không sinh số cho Phụ lục A (đề mục 7).
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Tính tay từng bước (ŷ, J, ∇J, w̃(1), J sau cập nhật) khớp mã ≤ 10⁻⁴.
- Mỗi hình/bảng có một dòng trong `docs/trace_huan.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
- **Mã đối chiếu B7.1(a) (`src/hand_calc_huan.py` & `tests/test_hand_calc_huan.py`):**
  - Dùng đúng 6 mẫu chung từ `hand_calc.two_feature_samples(config.get_seed())` (SEED = 2044, thứ tự duyệt `+, −, +, −, +, −`, 2 đặc trưng có tiêu chí Fisher lớn nhất trên `train` là `tai_tb_3_tre` và `tai_tre_336`, z-score theo `train`, làm tròn 4 chữ số thập phân trước khi tính để đồng bộ với tính tay và `src/hand_calc_viet.py`).
  - Cài đặt: `sigmoid`, `bce_loss` (dạng ổn định `logaddexp(0, z) - y*z`), `logistic_grad`, `one_step_logistic_gd`, `six_samples`, `verify_hand_calc`, `print_input` (`python -m src.hand_calc_huan --input` chỉ in dữ kiện đầu vào), `print_results` (`python -m src.hand_calc_huan` in kết quả đối chiếu sau khi tính tay xong).
  - Unit test `tests/test_hand_calc_huan.py` kiểm tra trên 6 mẫu tổng hợp giả (sigmoid/BCE tại $w=0$, gradient khớp sai phân trung tâm `< 1e-6`, một bước GD giảm mất mát và khớp công thức tay, kiểm ngưỡng `verify_hand_calc <= 1e-4`), không sinh số Phụ lục A.
- **Kết quả tính tay & đối chiếu mã (14/12/2026 — Huấn tự tính tay trước rồi mới chạy `python -m src.hand_calc_huan` đối chiếu):**
  - Khởi tạo $\tilde{w}^{(0)} = (0; 0; 0)$, $\eta = 0{,}1$, $J$ = trung bình BCE (dùng $\ln$, không chính quy hóa).
  - $\hat{y}^{(0)} = (0{,}5000;\dots;0{,}5000)$ (lệch `0,00e+00`); $J(\tilde{w}^{(0)}) = \ln 2 \approx 0{,}6931$ (mã `0,693147`, lệch `4,72e-05`).
  - $\nabla J(\tilde{w}^{(0)}) = (-0{,}5628; -0{,}5341; 0{,}0000)$ (mã `(-0,562783; -0,534067; 0)`, lệch tối đa `3,33e-05`).
  - $\tilde{w}^{(1)} = (+0{,}0563; +0{,}0534; 0{,}0000)$ (mã `(+0,056278; +0,053407; 0)`, lệch tối đa `2,17e-05`).
  - $z^{(1)} = (+0{,}2228; -0{,}0424; +0{,}1728; -0{,}0707; +0{,}1654; -0{,}0482)$ (lệch tối đa `3,48e-05`); $\hat{y}^{(1)} = (0{,}5555; 0{,}4894; 0{,}5431; 0{,}4823; 0{,}5413; 0{,}4880)$ (lệch tối đa `4,89e-05`).
  - $J(\tilde{w}^{(1)}) = 0{,}6354$ (mã `0,635365`, lệch `3,55e-05`, giảm `8,34%` sau 1 bước).
  - **Sai lệch lớn nhất trên toàn bộ 7 đại lượng:** `4,89e-05 <= 1e-4` (**ĐẠT**).
  - *Ghi chú cho Phi:* `hand_calc_huan` chưa gắn vào `run_all.py` (tệp do Phi quản lý, tương tự `hand_calc_viet`); cần gắn thì Phi gắn giúp.
- **Kiểm thử:** `python -m pytest` (**169 passed, 0 failed**), `python scripts/tasks.py check` (0 lỗi), `python scripts/ai_log.py check` (0 lỗi).
- Tự kiểm hiểu (model hỏi):
  - `bce_loss`, `sigmoid` | qua | 14/12/2026 (rút gọn đúng dạng ổn định `logaddexp(0, z) - y*z` tránh overflow $e^{\pm z}$ và tránh $\ln(0)$ khi $|z|$ lớn)
  - `logistic_grad`, `one_step_logistic_gd`, `six_samples`, `verify_hand_calc` | qua | 14/12/2026 (giải thích đúng thành phần bias bằng 0 do 3 mẫu $y=1$ và 3 mẫu $y=0$ cân bằng tại $\hat{y}^{(0)}=0{,}5$; giải thích lý do làm tròn đầu vào `X` 4 chữ số trước khi chạy để khớp dữ kiện bấm tay; dự đoán đúng đổi $\eta = 1{,}0$ làm $\tilde{w}^{(1)}$ tăng gấp 10 lần và $J(\tilde{w}^{(1)})$ giảm xuống `0,3043` vì vẫn nhỏ hơn ngưỡng độ cong cục bộ $2/\lambda_{\max}(H_0) \approx 2{,}28$)

## Ghi chú AI đã dùng
Đã ghi 2 dòng vào `docs/ai_usage_log.md` cho T017: loại `M` (viết mã đối chiếu và test giả `src/hand_calc_huan.py`, `tests/test_hand_calc_huan.py`, không in đáp án trước khi tính tay) và loại `D` (hướng dẫn 5 bước công thức, đối chiếu kết quả tính tay `<= 1e-4` và hỏi tự kiểm hiểu 4 câu).
