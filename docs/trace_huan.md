# Bảng truy vết kết quả thực nghiệm — Đỗ Minh Huấn

Mỗi hình ảnh hoặc bảng số liệu sinh ra từ mã thực nghiệm phục vụ báo cáo hoặc tài liệu nộp phải được ghi nhận tại đây theo quy ước tại `docs/CONVENTIONS.md` mục 5.
Cuối kỳ trưởng nhóm (Phi) sẽ tổng hợp các bảng truy vết cá nhân thành Phụ lục D của Báo cáo chuyên đề.

| Số Hình / Bảng | Tệp kết quả sinh ra | Hàm / Ô notebook sinh ra | Mã Task | Mô tả tóm tắt |
|---|---|---|---|---|
| Bảng 1.1 | `docs/DATA_DICTIONARY.md` | Thống kê từ `continuous.csv` & `forecast_cnd.csv` | T004 | Từ điển dữ liệu 17 biến phụ tải, thời tiết, lịch và tệp CND |
| Bảng 1.2 | `results/tables/1_2_eda_summary.csv` | `notebooks/huan_eda.ipynb` (Ô 2) | T005 | Thống kê mô tả (n, thiếu, TB, ĐLC, phân vị, tương quan với `nat_demand`) của 16 biến trên train |
| Bảng 1.3 (tệp phụ trợ EDA mục 1.4) | `results/tables/1_3_eda_breakdown.csv` | `notebooks/huan_eda.ipynb` (Ô 8) | T005 | Chỉ số EDA phân tách (trích dẫn trong văn xuôi mục 1.4; tránh trùng số với Bảng 1.3 mục 1.5 của Phi cho `1_4_split_sizes.csv`) |
| Hình 1.1 | `results/figures/1_1_load_timeseries_anomalies.png` | `notebooks/huan_eda.ipynb` (Ô 3) | T005 | Chuỗi phụ tải trung bình/cực tiểu theo tuần (`train` & `val`), 4 tuần khởi động và 8 giờ tải thấp bất thường |
| Hình 1.2 | `results/figures/1_2_load_distribution_peak.png` | `notebooks/huan_eda.ipynb` (Ô 4) | T005 | Phân bố `nat_demand` trên `train`, ngưỡng cao điểm 90% (1.450,75 MWh) và tỷ lệ nhãn +1/-1 (`train` vs `val`) |
| Hình 1.3 | `results/figures/1_3_diurnal_weekly_profile.png` | `notebooks/huan_eda.ipynb` (Ô 5) | T005 | Hồ sơ phụ tải trung bình ± 1 ĐLC theo 24 giờ (ngày làm việc/cuối tuần/lễ) và theo 7 thứ trong tuần trên `train` |
| Hình 1.4 | `results/figures/1_4_load_vs_temperature.png` | `notebooks/huan_eda.ipynb` (Ô 6) | T005 | Mật độ và trung bình phụ tải theo nhiệt độ trung bình 3 thành phố (`T2M_mean`), tách ngày làm việc và cuối tuần/lễ |
| Hình 1.5 | `results/figures/1_5_correlation_heatmap.png` | `notebooks/huan_eda.ipynb` (Ô 7) | T005 | Ma trận tương quan Pearson giữa `nat_demand`, 12 biến thời tiết tại 3 thành phố và 2 biến lịch trên `train` |
| Hình 4.2 | `results/figures/4_2_gd_momentum_loss.png` | `src/optim_linear.py` (`run` → `plot_gd_momentum_loss`) | T003 | Đường mất mát (MSE + L2) theo số lần cập nhật của GD, Momentum, Mini-batch và SGD, cùng w₀ = 0 và cùng η |
| Bảng 4.2 | `results/tables/4_2_gd_vs_closed_form.csv` | `src/optim_linear.py` (`run` → `save_gd_vs_closed_form_table`) | T003 | Val/train loss (MSE + L2) của nghiệm đóng, GD, Momentum, Mini-batch, SGD; số lần cập nhật đạt đích và sai số finite-diff |
| Hình 4.4 | `results/figures/4_4_lr_sweep.png` | `src/optim_linear.py` (`run` → `plot_lr_sweep`) | T016 | Quét 5 giá trị tốc độ học η theo thang log cho GD theo lô: so sánh có z-score và không z-score (chậm, tốt, dao động, phân kỳ) |
| Bảng 4.4 | `results/tables/4_4_lr_sweep.csv` | `src/optim_linear.py` (`run` → `lr_sweep`) | T016 | Bảng kết quả quét η (hệ số co 1−ηλ_max, train/val loss, số bước đạt đích, phân loại trạng thái hội tụ) có và không z-score |
| Bảng 4.5 | `results/tables/4_5_hessian_condition.csv` | `src/optim_linear.py` (`run` → `hessian_condition_number`) | T016 | Trị riêng nhỏ/lớn nhất, số điều kiện Hessian κ(H) (OLS & Ridge) và ngưỡng ổn định η_max = 2/λ_max có và không z-score |
| Phụ lục A (B7.1a) | In đối chiếu stdout (`python -m src.hand_calc_huan`) | `src/hand_calc_huan.py` (`six_samples`, `one_step_logistic_gd`, `print_results`) | T017 | Đối chiếu một bước GD hồi quy logistic trên 6 mẫu chung (`tai_tb_3_tre`, `tai_tre_336`), sai lệch tối đa 4,89×10⁻⁵ ≤ 10⁻⁴ |
| Bảng 6.3 | `results/tables/6_3_cnd_compare_val.csv` | `src/cnd_compare.py` (`run` → `evaluate_split`, `compare_models`) | T029 | Tổng hợp R2 trên tập kiểm định (`val`, 26 tuần): MAPE (có/không 5 giờ tải thấp), MAE, RMSE, sai số đỉnh/đáy/năng lượng tuần, Skill Score và số tuần tốt hơn CND |
| Bảng 6.3b | `results/tables/6_3b_cnd_compare_weekly_val.csv` | `src/cnd_compare.py` (`run` → `weekly_metrics`, `compare_models`) | T029 | Chi tiết từng tuần (26 tuần `val` × 5 mô hình) cho MAPE, MAE, RMSE, sai số đỉnh/đáy/năng lượng và cờ `tot_hon_cnd` |
