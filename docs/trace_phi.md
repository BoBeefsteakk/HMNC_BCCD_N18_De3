# Bảng truy vết kết quả thực nghiệm — Phi

Mỗi hình hoặc bảng sinh ra từ mã thực nghiệm phục vụ báo cáo ghi một dòng tại đây theo `docs/CONVENTIONS.md` mục 5. Cuối kỳ Huấn ghép các bảng truy vết cá nhân thành Phụ lục D (T009), Phi duyệt.

| Số Hình / Bảng | Tệp kết quả sinh ra | Hàm / Ô notebook sinh ra | Mã Task | Mô tả tóm tắt |
|---|---|---|---|---|
| Bảng 1.3 (báo cáo; tệp đánh số 1_4) | `results/tables/1_4_split_sizes.csv` | `src/data_prep.py` (`run` → `split_size_table`) | LEAD | Ngày đầu/cuối, số tuần, số giờ từng tập; giờ học sau khởi động; tỷ lệ cao điểm train và val |
| Bảng 5.1 | `results/tables/5_1_mlp_grad_check.csv` | `src/mlp.py` (`run` → `grad_check_table`) | T012 | Sai số tương đối kiểm gradient của từng W, b: 5 cấu hình (tanh, sigmoid, relu; 1 và 2 tầng ẩn; có và không L2), sai số lớn nhất 3,5e-10 so với ngưỡng 1e-6 |
