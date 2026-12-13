---
id: T020
title: PCA, LDA và chọn đặc trưng
phase: P3
checklist: B6.3,B6.4
owner: viet
status: doing
due: 12/12/2026
files: src/features.py,tests/test_features_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: T018
---
# T020 — PCA, LDA và chọn đặc trưng

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Hình và bảng PCA (đối chiếu sklearn); tự cài LDA hai lớp và đa lớp; chọn đặc trưng ≥ 2 họ (lọc, bọc, nhúng).

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B6.3,B6.4)
- Kết quả T007, T018; `tests/test_interfaces.py` (`test_b6_*`).

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Chọn đặc trưng chỉ trên train hoặc bên trong vòng kiểm định.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- `test_b6_*` xanh, KHÔNG SKIP.
- Hình phương sai giải thích và tích lũy, lý do chọn k, sai số tái tạo, diễn giải ≥ 2 thành phần.
- Bảng đặc trưng được giữ lại theo từng cách chọn.
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**LDA (13/12/2026, xong mã).** Trong `src/features.py`: `lda_two_class` (giải S_W·w = m1 − m0, ‖w‖ = 1, lớp "1" là nhãn lớn hơn nên với ±1 là w ∝ S_W⁻¹(m+ − m−)), `lda_multiclass` (S_B·w = λ·S_W·w qua làm trắng S_W^(−1/2), trả W dạng (d, k), mỗi cột một hướng, k ≤ C − 1), `_class_stats`, `_unit_sign`. S_W suy biến thì báo lỗi (xem điểm 3 bên dưới).
- Test: `test_b6_lda_two_class_*` trong `tests/test_interfaces.py` hết SKIP; `tests/test_features_viet.py` thêm ví dụ tính tay 2×2 (w = (2, −1)/√5), dấu theo lớp +1, S_W suy biến, so với `scipy.linalg.eigh(S_B, S_W)`, LDA đa lớp k = 1 trùng hai lớp.

**PCA (13/12/2026, xong bảng và hình).** PCA trên 12 biến thời tiết, z-score theo train (34.440 giờ, bỏ tuần khởi động), trong `run` của features: Bảng 3.5 (`pca_variance_table`), Bảng 3.6 (`pca_loading_table`), Hình 3.2 (`plot_pca_variance`), `reconstruction_error`. Lệnh `python run_all.py --only features` (7 s); bảng 3.1–3.4 không đổi.
- Trị riêng khớp sklearn, sai lệch lớn nhất 2,7·10⁻¹⁵. Tỉ lệ tích lũy: k = 2 là 62,4 %, k = 3 là 77,3 %, k = 4 là 85,0 %, k = 5 là 90,1 %, k = 6 là 93,8 %. Sai số tái tạo đo trực tiếp trùng (n − 1)/n · tổng trị riêng bị bỏ.
- Diễn giải thành phần qua loadings (Bảng 3.6): Việt tự viết.

**Còn dở, cần Phi chốt thông số (chưa có trong `src/config.py`, mình không tự đặt):**
1. Ngưỡng chọn k cho PCA theo tỉ lệ tích lũy. Đề xuất 0,90, khi đó k = 5.
2. Chọn đặc trưng ≥ 2 họ trên 29 cột của `evaluate.model_tables` (đích phụ tải, mô hình ridge B3, MAPE trên val). Đề xuất: lọc = Fisher/|r| với đích, bỏ một biến trong cặp |r| > 0,95, giữ 10 biến; bọc = SFS tiến với ridge, dừng khi MAPE val không giảm; nhúng = L1 (Lasso), lưới α (1e-3, 1e-2, 1e-1, 1), chọn α theo MAPE val.
3. ε cộng vào S_W khi suy biến: đề B7.3 ghi 10⁻³·I. Đề xuất thêm `LDA_SW_RIDGE = 1e-3` vào config; hiện `_class_stats` báo lỗi thay vì tự cộng.
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
