---
id: T016
title: Thí nghiệm tốc độ học và z-score
phase: P3
checklist: B3.3,B2.1
owner: huan
status: review
due: 10/12/2026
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
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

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
  - Đã chỉnh nhánh phân kỳ trong `lr_sweep` thành `factor < -1.0` (đồng bộ với nhận xét biên $\eta = 2/\lambda_{\max}$ dao động biên độ không đổi không hội tụ, phân kỳ khi $\eta > 2/\lambda_{\max}$).
  - Đã hoàn thiện phần lý thuyết GD/SGD/Mini-batch/Momentum/Hessian/z-score/kiểm tra gradient (mục 2.1, B2.1, đủ trích dẫn `[2, tr. 158–173]`, `[3, chương 9]`, sửa đầy đủ theo góp ý review của Phi) và gửi Phi bản gộp Chương 1 + mục 2.1; đồng thời xác nhận ngày tải & kiểm khớp SHA-256 `18/11/2026` khớp với `README.md`.
  - Lệnh kiểm tra: `python run_all.py --only optim_linear` (`[ok]`); `python -m pytest` (không có test đỏ); `python scripts/tasks.py check` và `python scripts/ai_log.py check` (0 lỗi).
- Tự kiểm hiểu (model hỏi):
  - `hessian_condition_number` | qua | 07/12/2026 (giải thích đúng `I_reg[-1, -1] = 0.0` không phạt bias; lý do dùng `np.linalg.eigvalsh` cho ma trận thực đối xứng: trả thực float64, tự sắp tăng dần, ổn định số học và nhanh hơn `eig`; giải thích vì sao bỏ z-score làm $\kappa(H)$ vọt từ 35,11 lên $1{,}19\times 10^6$)
  - `lr_sweep` | qua | 07/12/2026 (giải thích đúng `factor = 1 - eta * lmax`, phân biệt hội tụ đơn điệu / dao động tắt dần / phân kỳ; giải thích cùng $\eta = 10^{-3}$ chậm ở z-score nhưng phân kỳ ở dữ liệu gốc; giải thích đúng thay đổi biên `factor < -1.0` tại $\eta = 2/\lambda_{\max}$ là dao động biên độ không đổi không hội tụ)

## Ghi chú AI đã dùng
Đã ghi 3 dòng vào `docs/ai_usage_log.md` cho T016: loại `M` (cài đặt thí nghiệm B3.3 & test trong `src/optim_linear.py`, `tests/test_optim_linear_huan.py`), loại `D` (hỏi tự kiểm hiểu 4 câu và đối chiếu số liệu `results/`), loại `B` (biên tập, sửa diễn đạt và định dạng Word/OMML cho Chương 1 và mục 2.1 theo góp ý review).
