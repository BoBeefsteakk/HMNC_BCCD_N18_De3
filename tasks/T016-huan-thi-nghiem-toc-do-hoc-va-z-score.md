---
id: T016
title: Thí nghiệm tốc độ học và z-score
phase: P3
checklist: B3.3,B2.1
owner: huan
status: doing
due: 07/12/2026
files: src/optim_linear.py,tests/test_optim_linear_huan.py,results/tables,results/figures,docs/trace_huan.md
depends: -
---
# T016 — Thí nghiệm tốc độ học và z-score

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Quét ≥ 4 giá trị η theo thang log, so có/không z-score, giải thích bằng số điều kiện. Tự viết phần lý thuyết GD, SGD, mini-batch, momentum cho Chương 2.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B3.3,B2.1)
- Kết quả T003; slide Chương 1.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7). Phần lý thuyết B2.1 bạn tự viết trên Google Docs.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Hình và bảng `4_*` trong `results/` chỉ ra hội tụ chậm, dao động, phân kỳ.
- Số điều kiện của Hessian có trong một bảng ở `results/tables/`.
- Phần lý thuyết GD có trích dẫn, gửi Phi.
- Mỗi hình/bảng có một dòng trong `docs/trace_huan.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
- **Phần mã và thực nghiệm B3.3 (đã cài đặt xong trong `src/optim_linear.py` & `tests/test_optim_linear_huan.py`):**
  - Cài đặt các hàm mới: `hessian_condition_number`, `lr_sweep`, `plot_lr_sweep`, `_save_b33_tables`, tích hợp vào `run()` (chạy trên tập `train` sau `drop_warmup`, $n = 34.440$ giờ, 12 biến thời tiết + cột bias 1 ở cuối, $\lambda = 0{,}1$, $w_0 = 0$, 500 bước lặp).
  - **Đề xuất thêm 2 hằng số lưới $\eta$ vào `src/config.py` (nhờ Phi duyệt và thêm để không sửa file ngoài `files:`):**
    - `B3_LR_SWEEP_ETAS_ZSCORE = (1e-3, 1e-2, 1e-1, 0.42, 1.0)` (4 bậc thang log $10^{-3}\text{--}1$ + điểm dao động `0.42` nằm trong $(1/\lambda_{\max}, 2/\lambda_{\max})$)
    - `B3_LR_SWEEP_ETAS_RAW = (1e-6, 1e-5, 1e-4, 8.5e-4, 1e-3)` (4 bậc thang log $10^{-6}\text{--}10^{-3}$ + điểm dao động `8.5e-4` ngay dưới $2/\lambda_{\max}$)
  - **Số điều kiện ma trận Hessian (`results/tables/4_5_hessian_condition.csv`, Bảng 4.5):**
    - *Có z-score:* $\lambda_{\min}(\text{OLS}) = 0{,}033176$, $\lambda_{\max}(\text{OLS}) = 4{,}576066$, $\kappa_{\text{OLS}} = \mathbf{137{,}93}$; với Ridge ($\lambda = 0{,}1$): $\lambda_{\min} = 0{,}133176$, $\lambda_{\max} = 4{,}676066$, $\kappa_{\text{Ridge}} = \mathbf{35{,}11}$, ngưỡng ổn định $\eta_{\max} = 2/\lambda_{\max} = \mathbf{0{,}4277}$.
    - *Không z-score (gốc):* $\lambda_{\min}(\text{OLS}) = 1{,}71 \times 10^{-7}$, $\lambda_{\max}(\text{OLS}) = 2.322{,}19$, $\kappa_{\text{OLS}} = \mathbf{1{,}36 \times 10^{10}}$; với Ridge ($\lambda = 0{,}1$): $\lambda_{\min} = 0{,}001959$, $\lambda_{\max} = 2.322{,}29$, $\kappa_{\text{Ridge}} = \mathbf{1{,}19 \times 10^{6}}$ (xấu hơn **33.769 lần** so với z-score), ngưỡng ổn định bị ép xuống $\eta_{\max} = \mathbf{8{,}61 \times 10^{-4}}$.
  - **Kết quả quét $\eta$ (`results/tables/4_4_lr_sweep.csv` Bảng 4.4 & `results/figures/4_4_lr_sweep.png` Hình 4.4):**
    - *Có z-score ($J^* = 9.486{,}61$):* $\eta = 10^{-3}$ và $10^{-2}$ hội tụ chậm (sau 500 bước còn `262.083,9` và `9.533,9`); $\eta = 10^{-1}$ hội tụ tốt và đơn điệu (đạt đích sau `68` cập nhật, khớp $J^*$); $\eta = 0{,}42$ dao động có tắt dần ($1 - \eta\lambda_{\max} = -0{,}9639$, đạt đích sau `44` cập nhật); $\eta = 1{,}0 > \eta_{\max}$ phân kỳ (`inf`, dừng sớm tại bước `268`).
    - *Không z-score ($J^* = 9.516{,}62$):* $\eta = 10^{-6}, 10^{-5}, 10^{-4}$ đều hội tụ chậm (sau 500 bước vẫn còn `79.751,6`, `11.445,8` và `10.226,0` — cách xa $J^*$ vì $\kappa = 1{,}19\times10^6$); $\eta = 8{,}5\times 10^{-4}$ dao động mạnh có tắt dần ($1 - \eta\lambda_{\max} = -0{,}9739$, sau 500 bước vẫn kẹt `10.059,3`); ngay tại $\eta = 10^{-3}$ (nhỏ nhất bên z-score) đã phân kỳ nổ lên $1{,}47\times 10^{127}$.
  - Đã thêm 2 unit test trong `tests/test_optim_linear_huan.py` (`test_hessian_condition_number_zscore_reduces_cond`, `test_lr_sweep_detects_slow_good_oscillating_and_diverging`), ghi truy vết Hình 4.4, Bảng 4.4, Bảng 4.5 vào `docs/trace_huan.md`.
  - Lệnh kiểm tra: `python run_all.py --only optim_linear` (`3,6s`, `[ok]`); `python -m pytest` (**141 passed, 1 skipped, 0 failed**).
- **Còn lại trước khi chuyển `status: review`:** (1) Hoàn tất kiểm hiểu cho `hessian_condition_number` và `lr_sweep`; (2) Huấn tự viết phần lý thuyết GD/SGD/mini-batch/momentum (B2.1, Chương 2) trên Google Docs có trích dẫn `[2, tr. 158–173]`, `[3, chương 9]` và gửi Phi.
- Tự kiểm hiểu (model hỏi): (đang chờ Huấn trả lời 3 câu + sửa nhỏ cho `hessian_condition_number`, `lr_sweep`)

## Ghi chú AI đã dùng
Đã thêm 1 dòng loại M vào `docs/ai_usage_log.md` cho phần mã thí nghiệm B3.3 trong `src/optim_linear.py` và `tests/test_optim_linear_huan.py`. Phần lý thuyết Chương 2 (B2.1) Huấn tự viết trên Google Docs.
