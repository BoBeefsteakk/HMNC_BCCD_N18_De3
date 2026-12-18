---
id: T033
title: Viết Chương 3 Đặc trưng và giảm chiều
phase: P4
checklist: B6.4
owner: huan
status: review
due: 17/12/2026
files: docs/trace_huan.md,docs/ai_usage_log.md
depends: T028
---
# T033 — Viết Chương 3 Đặc trưng và giảm chiều

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Huấn tự viết mục 3.1–3.5 (chuyển từ Việt ngày 16/12/2026) (5–6 trang) theo `docs/BAOCAO_DAN_Y.md`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B6.4), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, ký hiệu, định dạng, trích dẫn.
- Số liệu chỉ lấy từ `results/`.
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ 3.1–3.5, hình/bảng có số và nguồn.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Chương 3 — mục 3.1–3.5 (chuyển từ Việt 16/12/2026, hoàn tất bản Word chuẩn 17/12/2026 ngoài git `Chuong_3_Dac_trung_va_giam_chieu_Huan_SACH.docx`, 7 trang A4, Times New Roman 13 pt, giãn dòng 1,3, Heading 1–2 chuẩn):**
- **3.1 Phân tích đặc trưng gốc:** đủ 3 nhóm thang đo (khoảng, tỷ lệ, định danh), Bảng 3.1 xếp hạng Fisher 15 đặc trưng gốc (`3_1_fisher_dac_trung_goc.csv`), Hình 3.1 ma trận tương quan (`3_1_tuong_quan_dac_trung_goc.png`), nhận xét nghiệp vụ ≥ 3 đặc trưng mạnh/yếu (`T2M_dav/toc/san`, `holiday`, `TQL_*`, `school`) và 3 cụm dư thừa (`3_3_cap_tuong_quan_dac_trung_goc.csv`, loại `Holiday_ID`).
- **3.2 Đặc trưng mới tuân thủ quy tắc 72 giờ:** Bảng 3.4 đủ 15 đặc trưng mới (`3_4_dac_trung_moi.csv`), công thức, ý nghĩa nghiệp vụ, độ trễ nhỏ nhất ≥ 240 giờ (bỏ `L(h−168)`), so sánh Fisher trước/sau (`tai_tb_3_tre` 2,9495; `gio_cos` 2,1672 vs 0,0002; `cuoi_tuan` 0,4650 vs 0,2260; `cdh_q10` 1,7217).
- **3.3 PCA 12 biến thời tiết:** giải thích chuẩn hóa z-score theo train, Bảng 3.5 (`3_5_pca_phuong_sai.csv`, sai lệch trị riêng lớn nhất vs sklearn `2,66e-15 <= 1e-6`), Hình 3.2 (`3_2_pca_phuong_sai.png`), chọn `k = 5` (tích lũy `90,05% >= 90%`, sai số tái tạo `1,1938`), Bảng 3.6 (`3_6_pca_loadings.csv`) và diễn giải vật lý PC1–PC3.
- **3.4 LDA loại ngày và chọn đặc trưng:** LDA 3 loại ngày (`3_10_lda_loai_ngay.csv`: `λ1 = 8,0281`, `λ2 = 0,1274`, độ chính xác `92,48%` train / `91,21%` val); Bảng 3.9 (`3_9_chon_dac_trung.csv` và họ lọc `3_7`) tổng hợp đủ 3 họ lọc/bọc SFS (`9` đặc trưng, MAPE val `4,4108%`)/nhúng Lasso (`α = 1,0` giữ `19` đặc trưng, `4,5385%`) dùng kiểm định theo thời gian.
- **3.5 So sánh bộ đặc trưng và đường cong học:** Bảng 3.7 (`3_7_so_sanh_bo_dac_trung.csv`, Ridge và MLP 5 hạt giống + KTC 95% bootstrap: bộ PCA thời tiết `k = 5`, 22 chiều tốt nhất: Ridge `4,55%`, MLP `4,31 ± 0,036%`), Hình 3.3 (`3_3_duong_cong_hoc.png`, `3_8_duong_cong_hoc.csv`) và nhận xét hiện tượng Hughes + xu hướng tải tăng 2015–2019.
- Truy vết: toàn bộ hình/bảng `3_1`–`3_10` đã được ghi đầy đủ trong `docs/trace_viet.md` (T018, T020) và `docs/trace_phi.md` (T028).
- Tự kiểm hiểu (model hỏi): không có (task viết báo cáo, không viết mã).

## Ghi chú AI đã dùng
Đã ghi vào `docs/ai_usage_log.md` (2 dòng loại `D` và `B` cho T033). Huấn cần tự đọc lại toàn bộ bản Word bằng lời mình và kiểm số trước khi dán vào bản ghép chung.
