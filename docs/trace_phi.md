# Bảng truy vết kết quả thực nghiệm — Phi

Mỗi hình hoặc bảng sinh ra từ mã thực nghiệm phục vụ báo cáo ghi một dòng tại đây theo `docs/CONVENTIONS.md` mục 5. Cuối kỳ Huấn ghép các bảng truy vết cá nhân thành Phụ lục D (T009), Phi duyệt.

| Số Hình / Bảng | Tệp kết quả sinh ra | Hàm / Ô notebook sinh ra | Mã Task | Mô tả tóm tắt |
|---|---|---|---|---|
| Bảng 1.3 (báo cáo; tệp đánh số 1_4) | `results/tables/1_4_split_sizes.csv` | `src/data_prep.py` (`run` → `split_size_table`) | LEAD | Ngày đầu/cuối, số tuần, số giờ từng tập; giờ học sau khởi động; tỷ lệ cao điểm train và val |
| Bảng 5.1 | `results/tables/5_1_mlp_grad_check.csv` | `src/mlp.py` (`run` → `grad_check_table`) | T012 | Sai số tương đối kiểm gradient của từng W, b: 5 cấu hình (tanh, sigmoid, relu; 1 và 2 tầng ẩn; có và không L2), sai số lớn nhất 3,5e-10 so với ngưỡng 1e-6 |
| Bảng 6.1 | `results/tables/6_1_do_tre_dac_trung.csv` | `src/evaluate.py` (`run` → `lag_table`) | T015 | Đặc trưng, độ trễ nhỏ nhất, vì sao hợp lệ |
| Bảng 6.2 | `results/tables/6_2_thi_nghiem_ro_ri.csv` | `src/evaluate.py` (`run` → `leakage_experiment`) | T015 | MAPE val khi có và không có đặc trưng rò rỉ |
| Bảng 5.2 | `results/tables/5_2_mlp_kien_truc.csv` | `src/mlp.py` (`run` → `train_one`) | T013 | Kiến trúc, hàm kích hoạt, khởi tạo trên val |
| Bảng 5.3 | `results/tables/5_3_mlp_gradient_theo_tang.csv` | `src/mlp.py` (`gradient_flow_table`) | T013 | Chuẩn gradient theo tầng lúc khởi tạo |
| Bảng 5.4 | `results/tables/5_4_mlp_toi_uu_l2.csv` | `src/mlp.py` (`run`) | T013 | SGD, momentum, L2, dừng sớm |
| Hình 5.1 | `results/figures/5_1_mlp_duong_cong.png` | `src/mlp.py` (`plot_curves`) | T013 | Đường cong train–val của SGD và momentum |
| Bảng 5.5 | `results/tables/5_5_mlp_doi_chung.csv` | `src/mlp.py` (`sklearn_comparison`) | T013 | Đối chứng MLPRegressor |
| Bảng 3.7 | `results/tables/3_7_so_sanh_bo_dac_trung.csv` | `src/evaluate.py` (`feature_set_comparison`) | T028 | B6.5: ridge và MLP trên bốn bộ đặc trưng, MAPE val ± độ lệch chuẩn 5 hạt giống, CI 95% bootstrap theo tuần |
| Bảng 3.8, Hình 3.3 | `results/tables/3_8_duong_cong_hoc.csv`, `results/figures/3_3_duong_cong_hoc.png` | `src/evaluate.py` (`learning_curve`, `plot_learning_curve`) | T028 | B6.5: đường cong học của ridge trên bốn bộ đặc trưng theo số tuần train gần val nhất |
| Bảng 4.7, Hình 4.5 | `results/tables/4_7_so_sanh_perceptron.csv`, `results/figures/4_5_vung_quyet_dinh.png` | `src/evaluate.py` (`run_b44`, `perceptron_comparison`, `decision_plane`, `plot_decision_plane`) | T027 | B4.4: PLA, Pocket, ridge, MLP phân loại giờ cao điểm trên val; vùng quyết định trên 2 đặc trưng |
| Bảng 6.4, 6.5, 6.6 | `results/tables/6_4_r3_mape_theo_nhom.csv`, `6_5_r3_doi_cau_truc.csv`, `6_6_r3_thich_nghi.csv` | `src/evaluate.py` (`run_r3`, `context_error_table`, `structural_change_table`, `adaptation_table`) | T030 | R3 trên val: MAPE theo giờ và loại ngày; điểm đổi cấu trúc; cửa sổ trượt và trọng số mẫu gần |
