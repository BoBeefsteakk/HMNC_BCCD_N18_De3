# Bảng truy vết kết quả thực nghiệm — Nguyễn Serov Trọng Việt

Mỗi hình hoặc bảng sinh ra từ mã thực nghiệm được ghi một dòng tại đây theo `docs/CONVENTIONS.md` mục 5.
Cuối kỳ Phi tổng hợp các bảng truy vết cá nhân thành Phụ lục D.

| Số Hình / Bảng | Tệp kết quả sinh ra | Hàm / Ô notebook sinh ra | Mã Task | Mô tả tóm tắt |
|---|---|---|---|---|
| Hình 4.1 | `results/figures/4_1_pla_pocket_epoch_error.png` | `src/perceptron.py` (`run` → `plot_epoch_errors`) | T011 | Số lỗi theo epoch của PLA và Pocket trên train, 4 cấu hình (gốc/z-score × duyệt cố định/xáo, 5 hạt giống) |
| Bảng 4.1 | `results/tables/4_1_pla_pocket_epoch_error.csv` | `src/perceptron.py` (`run` → `epoch_error_table`) | T011 | Số lỗi cuối của PLA và Pocket theo cấu hình, trung bình ± độ lệch chuẩn qua các lần chạy |
| Bảng 4.3 | `results/tables/4_3_pla_eta_invariance.csv` | `src/perceptron.py` (`run` → `eta_invariance_table`) | T019 | Bất biến theo η của PLA khi w̃(0) = 0: số lỗi cuối theo từng η trong `config.PLA_ETAS` và sai lệch lớn nhất của w̃_η/η so với w̃_1, 4 cấu hình như bảng 4.1 (5 hạt giống khi xáo) |
| Bảng 4.6 | `results/tables/4_6_kha_tach_lp.csv` | `src/perceptron.py` (`run` → `separability_table` → `separability_lp`) | T019 | Kiểm khả tách tuyến tính của train bằng LP khả thi y_i·x̃_i·w̃ ≥ 1 [3, §8.6.1] (`scipy.optimize.linprog`, HiGHS), dữ liệu gốc và z-score: trạng thái nghiệm và kết luận |
| Bảng 3.1 | `results/tables/3_1_fisher_dac_trung_goc.csv` | `src/features.py` (`run` → `original_feature_table`) | T018 | Thang đo (trung bình, ĐLC, min, max) và tiêu chí Fisher của 15 đặc trưng gốc với nhãn giờ cao điểm, xếp hạng giảm dần (train, bỏ tuần khởi động) |
| Bảng 3.2 | `results/tables/3_2_tuong_quan_dac_trung_goc.csv` | `src/features.py` (`run`, `DataFrame.corr`) | T018 | Ma trận tương quan Pearson 15 × 15 của đặc trưng gốc trên train |
| Bảng 3.3 | `results/tables/3_3_cap_tuong_quan_dac_trung_goc.csv` | `src/features.py` (`run` → `correlation_pairs`) | T018 | Mọi cặp đặc trưng gốc xếp theo |r| giảm dần, để tìm nhóm dư thừa |
| Bảng 3.4 | `results/tables/3_4_dac_trung_moi.csv` | `src/features.py` (`run` → `new_feature_table`) | T018 | Đặc trưng mới: tên, công thức, ý nghĩa, trễ nhỏ nhất, Tref (CDH), Fisher của đặc trưng mới và của đặc trưng liên quan trước biến đổi |
| Hình 3.1 | `results/figures/3_1_tuong_quan_dac_trung_goc.png` | `src/features.py` (`run` → `plot_correlation`) | T018 | Bản đồ nhiệt tương quan Pearson của 15 đặc trưng gốc trên train |
| Bảng 3.5 | `results/tables/3_5_pca_phuong_sai.csv` | `src/features.py` (`run` → `pca_variance_table`) | T020 | PCA 12 biến thời tiết (z-score theo train): trị riêng tự cài và sklearn, tỉ lệ phương sai và tích lũy, sai số tái tạo theo k (đo trực tiếp và theo trị riêng) |
| Bảng 3.6 | `results/tables/3_6_pca_loadings.csv` | `src/features.py` (`run` → `pca_loading_table`) | T020 | Loadings của 12 thành phần chính trên 12 biến thời tiết, để diễn giải thành phần |
| Hình 3.2 | `results/figures/3_2_pca_phuong_sai.png` | `src/features.py` (`run` → `plot_pca_variance`) | T020 | Phương sai giải thích từng thành phần và tích lũy; sai số tái tạo theo số thành phần giữ lại k |
| Bảng 3.9 | `results/tables/3_9_chon_dac_trung.csv` | `src/features.py` (`run_selection` → `selection_table` → `sfs_forward`, `lasso_select`) | T020 | Chọn đặc trưng trên 29 cột của `evaluate.model_tables`: họ bọc (SFS tiến, ridge λ = B3_LAMBDA, dừng khi MAPE val không giảm) và họ nhúng (Lasso, mỗi α của SELECT_LASSO_ALPHAS một dòng); số đặc trưng, tên đặc trưng giữ, MAPE val, hội tụ, dòng được chọn |
| Bảng 3.10 | `results/tables/3_10_lda_loai_ngay.csv` | `src/features.py` (`run_selection` → `lda_day_type_table` → `day_profiles`, `lda_multiclass`, `lda_eigvals`, `nearest_mean_predict`) | T020 | LDA 3 loại ngày (làm việc / cuối tuần / lễ) trên véc tơ 24 giờ chia trung bình ngày, k = 2: trị riêng λ_j, S_W có cộng ridge hay không, độ chính xác train/val chung và từng loại, số ngày mỗi loại |
| Hình 6.10 (số tạm) | `results/figures/6_10_pca_duong_ngay.png` | `src/features.py` (`run_r4` → `plot_daily_pca`) | T021 | R4: PC1–PC3 của véc tơ 24 giờ chia trung bình ngày vẽ dạng đường 24 giờ; điểm chiếu PC1–PC2 của ngày train theo loại ngày |
| Hình 6.11 (số tạm) | `results/figures/6_11_lda_nham_lan.png` | `src/features.py` (`run_r4` → `plot_confusion`) | T021 | R4: ma trận nhầm lẫn LDA 3 loại ngày trên val (số ngày và tỉ lệ theo hàng) |
| Hình 6.12 (số tạm) | `results/figures/6_12_do_nhay_nhiet_do.png` | `src/features.py` (`run_r4` → `plot_sensitivity`) | T021 | R4: độ nhạy phụ tải theo nhiệt độ từng giờ (MWh/°C), hồi quy đơn và có kiểm soát loại ngày, mức tải |
| Bảng 6.10 (số tạm) | `results/tables/6_10_pca_duong_ngay_thanh_phan.csv` | `src/features.py` (`run_r4` → `daily_pca_tables`) | T021 | R4: đường ngày trung bình và hệ số PC1–PC3 theo từng giờ |
| Bảng 6.11 (số tạm) | `results/tables/6_11_pca_duong_ngay_phuong_sai.csv` | `src/features.py` (`run_r4` → `daily_pca_tables`) | T021 | R4: trị riêng, tỉ lệ và tích lũy phương sai PC1–PC3, điểm chiếu trung bình theo loại ngày |
| Bảng 6.12 (số tạm) | `results/tables/6_12_lda_nham_lan.csv` | `src/features.py` (`run_r4` → `confusion_table` ← `lda_day_type_fit`) | T021 | R4: ma trận nhầm lẫn LDA 3 loại ngày, train và val |
| Bảng 6.13 (số tạm) | `results/tables/6_13_do_nhay_nhiet_do.csv` | `src/features.py` (`run_r4` → `temperature_sensitivity`) | T021 | R4: độ nhạy theo nhiệt độ (MWh/°C) từng giờ và gộp mọi giờ, hồi quy đơn và có kiểm soát |
