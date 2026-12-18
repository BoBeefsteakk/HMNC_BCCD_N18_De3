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
| Bảng 6.1 (mục 6.1, số tạm 9.1), bảng theo tuần, dự báo theo giờ | `results/tables/9_1_tong_hop_{val,test}.csv`, `9_2_theo_tuan_{val,test}.csv`, `9_3_du_bao_theo_gio_{val,test}.csv` | `src/evaluate.py` (`run_b91`, `b91_tables`, `b91_context`, `final_models`, `summary_from_weekly`; mô hình cơ sở và chỉ số tuần từ `src/cnd_compare.py`) | T031 | B9.1: mọi mô hình và mô hình cơ sở trên val (chạy thử) hoặc val, test (a), (b), (a+b) (`--final`); MAPE/MAE/RMSE, đỉnh/đáy/năng lượng, CI 95% bootstrap theo tuần, chỉ số kỹ năng, số tuần tốt hơn CND |
| R3 trên (a)/(b) (mục 6.4) | `results/tables/9_4_r3_nhom_{val,test}.csv` | `src/evaluate.py` (`b91_tables` → `day_kind`, `group_mape`) | T031 | R3: MAPE theo loại ngày và giờ trong ngày của mọi mô hình trên từng tập |
| Mục 6.6 (giờ, tuần sai lớn nhất; đặc điểm) | `results/tables/9_5_loi_lon_theo_gio_{val,test,test_a}.csv`, `9_6_loi_lon_theo_tuan_{val,test,test_a}.csv`, `9_7_dac_diem_loi_lon_{val,test,test_a}.csv` | `src/evaluate.py` (`run_b91` → `error_analysis`; bản test và test_a tính lại bằng `error_analysis_from_saved` từ `9_2`, `9_3` của lần chạy `--final` 18/12, không học hay dự báo lại) | T032 | 6.6: 20 giờ và 10 tuần sai lớn nhất của mô hình chính (`B91_MAIN_MODEL`), tỉ lệ đặc điểm (lễ, sát lễ, cuối tuần, giờ trưa, tải thấp, dấu sai số) trong nhóm sai lớn so với toàn tập |
| Phụ lục A (in kết quả mã) | stdout của `python run_all.py --only hand_calc` | `src/hand_calc.py` (`run` → `hand_calc_huan.print_results`, `hand_calc_viet.print_results`, `print_b72`) | T014 | B7: in kết quả mã A.1 (a), A.1 (b), A.2, A.3 để đối chiếu với tính tay |
