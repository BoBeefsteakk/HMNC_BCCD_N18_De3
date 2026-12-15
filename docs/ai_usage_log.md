# Nhật ký sử dụng AI (nguồn cho Phụ lục C của báo cáo)

**Cách ghi (giảm tối đa):** cuối mỗi task, trước khi đặt `status review`, mỗi **loại việc** đã dùng AI ghi MỘT dòng, gộp mọi phiên trong task đó. Không ghi từng câu hỏi. Chỉ thêm dòng, không sửa dòng của người khác. Khai báo trung thực không bị trừ điểm (đề mục 7).

| Mã | Loại | Phải ghi thêm |
|---|---|---|
| T | Tra cứu, giải thích khái niệm | không cần chi tiết (gộp cả tuần cũng được) |
| G | Gỡ lỗi, hỏi cách dùng hàm | tệp |
| M | AI viết hoặc sửa mã | **tên hàm** trong dấu `...` |
| B | Sửa chính tả, diễn đạt báo cáo (chỉ sửa chữ, không sinh đoạn mới) | mục báo cáo |
| D | Dàn ý, tài liệu hướng dẫn, đối chiếu số liệu, ôn vấn đáp | phần liên quan |
| R | Gợi ý tài liệu tham khảo | nguồn nhóm đã đọc |

Cột `Người` ghi `Phi`, `Huấn` hoặc `Việt`; cột `Task` ghi mã task (`T003`) hoặc `LEAD`. Kiểm định dạng: `python scripts\ai_log.py check`. Phi gộp thành bảng Phụ lục C: `python scripts\ai_log.py appendix`.

| Ngày | Công cụ | Loại | Việc | Tệp / phần báo cáo | Người | Task |
|---|---|---|---|---|---|---|
| 16/11/2026 | Claude Code (claude-opus-5-5, claude-sonnet-5-5) | M | Dựng khung repo: cấu hình, cổng chặn rò rỉ, stub giao diện, test, script tải dữ liệu, `run_all.py`, `TEAM.md`, `docs/CONVENTIONS.md`, README. Không cài đặt thuật toán lõi | `src/config.py`, `src/guards.py`, `src/*.py` (stub), `tests/`, `data/download_data.py`, `run_all.py`, `TEAM.md`, `docs/CONVENTIONS.md`, `README.md` | Phi | LEAD |
| 17/11/2026 | Claude Code, sub-agent Sonnet 5.5 | M | Chép yêu cầu đề, checklist, file nhiệm vụ từng người, hệ thống task, script `tasks.py`, agent và prompt | `docs/DE3.md`, `docs/CHECKLIST.md`, `docs/PHI.md`, `docs/HUAN.md`, `docs/VIET.md`, `tasks/`, `scripts/tasks.py`, `.claude/agents/`, `prompts/` | Phi | LEAD |
| 17/11/2026 | Antigravity (agy 1.5.9) | M | Viết script kiểm môi trường và test chặn số lạ | `scripts/doctor.py`, `tests/test_no_magic_numbers.py` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | M | CI, mẫu PR, CODEOWNERS | `.github/` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Nới luật AI về mã trong tài liệu hướng dẫn; dựng dàn ý Chương 1 và 2 (không viết đoạn báo cáo) | `TEAM.md`, `AGENTS.md`, `docs/`, `.claude/agents/`, `prompts/`, `tasks/`, `docs/BAOCAO_DAN_Y_C1_C2.md` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Ghi "ngưỡng hiểu" vào hướng dẫn review | `TEAM.md`, `docs/PHI.md`, `docs/decisions/README.md` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Chuyển bước kiểm hiểu sang model chủ động hỏi | `TEAM.md`, `docs/PHI.md`, `.claude/agents/`, `prompts/`, `tasks/_TEMPLATE.md`, `.github/` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Đổi định dạng nhật ký AI (6 loại, một dòng mỗi loại mỗi task), viết `scripts/ai_log.py` | `docs/ai_usage_log.md`, `scripts/ai_log.py`, `tests/test_ai_log.py` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Dựng dàn ý đầy đủ báo cáo (bìa đến phụ lục, không viết đoạn báo cáo) | `docs/BAOCAO_DAN_Y.md` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | M | Thêm hằng số quyết định và `get_run_seeds` | `src/config.py` (`get_run_seeds`), `tests/test_config_decisions.py` | Phi | LEAD |
| 17/11/2026 | Claude Code (claude-sonnet-5-5) | D | Ghi các quyết định vào quy ước, dàn ý, nhật ký quyết định | `docs/CONVENTIONS.md`, `docs/BAOCAO_DAN_Y.md`, `docs/decisions/README.md` | Phi | LEAD |
| 18/11/2026 | Claude Code (claude-sonnet-5-5) | M | Nạp dữ liệu, chia tuần, nhãn cao điểm, giờ phụ tải thấp, test | `src/data_prep.py` (`parse_raw`, `week_starts`, `split_weeks`, `peak_label`, `low_load_hours`, `drop_warmup`), `tests/test_data_prep.py`, `src/config.py` | Phi | T001 |
| 18/11/2026 | Claude Code (claude-sonnet-5-5) | D | Khảo sát dữ liệu thật, ghi chú dữ liệu và quy ước | `docs/CONVENTIONS.md`, `docs/decisions/README.md`, `tasks/T001-phi-nap-du-lieu-phu-tai-va-chia-tuan.md` | Phi | T001 |
| 18/11/2026 | Claude Code (claude-sonnet-5-5) | D | Thêm mục "Việc chính của từng người" vào README | `README.md` | Phi | LEAD |
| 18/11/2026 | Claude Code (claude-sonnet-5-5) | D | Chuyển phần báo cáo và hồ sơ sang Huấn trong các tài liệu phân công | `README.md`, `docs/CHECKLIST.md`, `docs/PHI.md`, `docs/HUAN.md`, `TEAM.md`, `scripts/tasks.py`, `tasks/T008-T010` | Phi | LEAD |
| 18/11/2026 | Claude Code (claude-sonnet-5-5) | M | Nạp CND, căn nhãn giờ, MAPE theo độ dịch trên val, test | `src/data_prep.py` (`load_cnd`, `align_cnd`, `cnd_mape`, `select_cnd_shift`), `tests/test_data_prep.py`, `src/config.py` | Phi | T002 |
| 21/11/2026 | Antigravity (Gemini 3.8 Flash) | D | Trích xuất siêu dữ liệu từ PDF, đối chiếu số liệu thống kê mô tả 17 biến | docs/DATA_DICTIONARY.md | Huấn | T004 |
| 22/11/2026 | Claude Code (claude-opus-5-5) | M | Viết PLA, Pocket, đếm lỗi; chạy thử trên dữ liệu tổng hợp | `src/perceptron.py` (`count_errors`, `pla`, `pocket`, `_check_inputs`, `_epoch_order`) | Việt | T006 |
| 22/11/2026 | Claude Code (claude-opus-5-5) | D | Hỏi kiểm hiểu `pla` (3 câu + sửa nhỏ), ôn vấn đáp B4.1 | `tasks/T006-viet-tu-cai-dat-pla-va-pocket.md` | Việt | T006 |
| 22/11/2026 | Claude Code (claude-opus-5-5) | M | Viết PCA và tiêu chí Fisher, test tính tay được trên dữ liệu tổng hợp | `src/features.py` (`pca`, `fisher_score`), `tests/test_features_viet.py` | Việt | T007 |
| 22/11/2026 | Claude Code (claude-opus-5-5) | D | Soạn câu hỏi ôn kiểm hiểu `pocket`, `count_errors`, `pca`, `fisher_score` (tài liệu ôn cá nhân, không nộp) | B4.1, B6.1, B6.3 | Việt | T007 |
| 22/11/2026 | Claude Code (claude-opus-5-5) | M | Thêm test đếm lỗi độc lập cho Pocket (bắt lỗi `count_errors` bỏ sót g = 0) | `tests/test_perceptron_viet.py` | Việt | T006 |
| 23/11/2026 | Antigravity (Gemini 3.8 Flash) | M | Cài đặt các hàm tối ưu tuyến tính, L2 loss, gradient, nghiệm đóng, xuất hình và bảng | `src/optim_linear.py` (`mse_l2_loss`, `mse_l2_grad`, `ridge_closed_form`, `finite_diff_check`, `gd`, `sgd`, `minibatch_gd`, `momentum_gd`, `updates_to_reach`, `plot_gd_momentum_loss`, `save_gd_vs_closed_form_table`, `run`), `tests/test_optim_linear_huan.py` | Huấn | T003 |
| 23/11/2026 | Antigravity (Gemini 3.8 Flash) | D | Hỏi kiểm hiểu gd, momentum, loss/grad (3 câu + sửa nhỏ), đối chiếu nghiệm giải tích | `tasks/T003-huan-tu-cai-dat-gd-sgd-mini-batch-va-nghiem-d.md` | Huấn | T003 |
| 24/11/2026 | Claude Code (claude-opus-5-5) | M | Viết thí nghiệm lỗi theo epoch PLA/Pocket (4 cấu hình, 5 hạt giống), bảng và hình 4.1, test | `src/perceptron.py` (`run`, `epoch_error_runs`, `epoch_error_table`, `plot_epoch_errors`, `_zscore_fit`, `_pad_last`, `_run_std`), `tests/test_perceptron_viet.py` | Việt | T011 |
| 25/11/2026 | Antigravity | M | Viết mã notebook EDA, tính thống kê mô tả, bảng chỉ số phân tách và vẽ 5 hình phân tích dữ liệu trên train/val | `notebooks/huan_eda.ipynb` (Ô 1–8, gọi `data_prep.load_raw`, `split_weeks`, `peak_threshold`, `low_load_hours`), `results/tables/1_2_eda_summary.csv`, `results/tables/1_3_eda_breakdown.csv`, `results/figures/1_1..1_5_*.png` | Huấn | T005 |
| 26/11/2026 | Antigravity | D | Hỏi kiểm hiểu mã notebook EDA (3 câu + sửa nhỏ) và giải thích số liệu kiểm chứng | `tasks/T005-huan-bai-toan-nghiep-vu-va-eda.md` | Huấn | T005 |
| 26/11/2026 | Claude Code (claude-sonnet-5-5) | M | Viết mã xuất bảng kích thước các tập, test | `src/data_prep.py` (`split_size_table`, `run`), `tests/test_data_prep.py`, `results/tables/1_4_split_sizes.csv` | Phi | LEAD |
| 26/11/2026 | Claude Code (claude-opus-5-5) | D | Dàn ý đoạn "kết quả PLA và Pocket ban đầu", đối chiếu số liệu với bảng 4.1 và hình 4.1 | Báo cáo tiến độ, phần PLA/Pocket ban đầu (`results/tables/4_1_pla_pocket_epoch_error.csv`) | Việt | T008 |
| 26/11/2026 | Claude Code (claude-opus-5-5) | B | Sửa chữ, tách đoạn, định dạng theo đề mục 2.3, chèn hình 4.1 và bảng 4.1 từ kết quả có sẵn (không sinh đoạn mới) | Báo cáo tiến độ, phần PLA/Pocket ban đầu | Việt | T008 |
| 21/11/2026 | Claude Code (claude-sonnet-5-5) | D | Nghiệm thu và đối chiếu T001, T002, T004; ghi lịch thi | `tasks/`, `docs/`, `README.md` | Phi | LEAD |
| 22/11/2026 | Claude Code (claude-sonnet-5-5) | M | Thêm hằng số số epoch tối đa của PLA/Pocket | `src/config.py` (`PERCEPTRON_MAX_EPOCHS`) | Phi | LEAD |
| 22/11/2026 | Claude Code (claude-sonnet-5-5) | D | Đối chiếu công thức Fisher với slide, ghi quy ước; soạn task T011 | `docs/CONVENTIONS.md`, `tasks/T011-viet-hinh-loi-theo-epoch-cua-pla-va-pocket.md` | Phi | LEAD |
| 23/11/2026 | Claude Code (claude-sonnet-5-5) | D | Nghiệm thu T006, T007 | `tasks/` | Phi | LEAD |
| 24/11/2026 | Claude Code (claude-sonnet-5-5) | D | Đồng bộ mốc ngày, trạng thái README, tạo tệp truy vết | `docs/HUAN.md`, `docs/VIET.md`, `README.md`, `docs/trace_phi.md`, `docs/trace_viet.md` | Phi | LEAD |
| 24/11/2026 | Claude Code (claude-sonnet-5-5) | D | Review, nghiệm thu T011; ghi quy ước ngưỡng 209 tuần và độ lệch chuẩn chia n − 1 | `docs/CONVENTIONS.md`, `tasks/` | Phi | T011 |
| 25/11/2026 | Claude Code (claude-sonnet-5-5) | D | Review mã, chạy lại kết quả, nghiệm thu T003; tick CHECKLIST | `docs/CHECKLIST.md`, `tasks/` | Phi | T003 |
| 26/11/2026 | Claude Code (claude-sonnet-5-5) | D | Review, chạy lại notebook, nghiệm thu T005; tick CHECKLIST | `docs/CHECKLIST.md`, `tasks/` | Phi | T005 |
| 26/11/2026 | Claude Code (claude-sonnet-5-5) | D | Lập lịch, gợi ý dàn ý và prompt kiểm bài cho mục cách chia dữ liệu, đối chiếu số liệu, review PR của thành viên | Báo cáo tiến độ, mục cách chia dữ liệu | Phi | T008 |
| 26/11/2026 | Claude Code (claude-sonnet-5-5) | T | Giải thích khái niệm: cách chia dữ liệu và rò rỉ, z-score, PLA/Pocket | Ôn kiến thức, báo cáo tiến độ | Phi | T008 |
| 26/11/2026 | Claude Code (claude-sonnet-5-5) | D | Tổng hợp quy định trình bày của đề vào quy ước nhóm | `docs/CONVENTIONS.md` | Phi | LEAD |
| 01/12/2026 | Claude Code (claude-sonnet-5-5) | D | Soạn tệp task giai đoạn P3 (T012–T023) từ checklist và lộ trình của đề | `tasks/` | Phi | LEAD |
| 01/12/2026 | Claude Code (claude-sonnet-5-5) | M | AI viết phần đầu MLP: khởi tạo, lan truyền thuận, hàm mất mát và test (`__init__`, `_forward_cache`, `forward`, `loss`, `_sigmoid`, `_relu`, `_phi_prime`, `backward`, `fit`, `predict`, `grad_check`, `grad_check_table`, `run`) | `src/mlp.py`, `tests/test_mlp_phi.py` | Phi | T012 |
| 07/12/2026 | Claude Code (claude-opus-5-5) | M | Tách thân PLA thành `_pla_steps` có tốc độ học η (`pla` giữ chữ ký, gọi η = 1); viết `eta_invariance_table` và phần ghi bảng 4.3 trong `run`; test bất biến theo η khi w̃(0) = 0 | `src/perceptron.py` (`_pla_steps`, `pla`, `eta_invariance_table`, `run`), `tests/test_perceptron_viet.py` | Việt | T019 |
| 07/12/2026 | Claude Code (claude-opus-5-5) | D | Hỏi tự kiểm hiểu `_pla_steps`, `eta_invariance_table`; rà lịch các task P3 và soạn nháp tin nhắn trả lời Phi | `tasks/T019-viet-kiem-kha-tach-va-bat-bien-theo-eta.md` | Việt | T019 |
| 07/12/2026 | Claude Code (claude-opus-5-5) | M | Viết bảng Fisher và tương quan đặc trưng gốc, 15 đặc trưng mới (trễ ≥ 240 giờ, lịch, nhiệt độ, CDH), bảng 3.1–3.4, hình 3.1, test | `src/features.py` (`run`, `original_feature_table`, `correlation_pairs`, `t_mean`, `tref_grid`, `new_feature_info`, `make_new_features`, `new_feature_table`, `plot_correlation`), `tests/test_features_viet.py` | Việt | T018 |
| 07/12/2026 | Claude Code (claude-opus-5-5) | D | Hỏi tự kiểm hiểu các hàm T018; đối chiếu nhận xét đặc trưng của Việt với số liệu train (không viết thay nhận xét) | `tasks/T018-viet-xep-hang-fisher-va-dac-trung-moi.md` | Việt | T018 |
| 07/12/2026 | Antigravity | M | Cài đặt thí nghiệm quét tốc độ học η có/không z-score, tính số điều kiện Hessian, xuất Hình 4.4 và Bảng 4.4–4.5, test | `src/optim_linear.py` (`hessian_condition_number`, `lr_sweep`, `plot_lr_sweep`, `_save_b33_tables`, `run`), `tests/test_optim_linear_huan.py` | Huấn | T016 |
| 07/12/2026 | Antigravity | D | Hỏi tự kiểm hiểu 4 câu cho `hessian_condition_number` và `lr_sweep`; đối chiếu số liệu `results/` cho Chương 1 và mục 2.1 | `tasks/T016-huan-thi-nghiem-toc-do-hoc-va-z-score.md`, Chương 1 (1.1–1.4) và Chương 2 (2.1) | Huấn | T016 |
| 07/12/2026 | Antigravity | B | Sửa diễn đạt, ký hiệu công thức OMML và chuẩn hóa định dạng Word (A4, Times New Roman 13 pt, giãn dòng 1,3, Heading 1/2/3) theo góp ý review | Chương 1 (1.1–1.4) và Chương 2 (2.1) | Huấn | T016 |
| 07/12/2026 | Antigravity | B | Hỗ trợ ghép tệp, rà soát chính tả và định dạng Word cho bản báo cáo tiến độ (giữ nguyên nội dung của Phi và Việt) | Báo cáo tiến độ 2–3 trang (tệp `.docx` ngoài git) | Huấn | T008 |
| 07/12/2026 | Antigravity | D | Đối chiếu số liệu và đường dẫn bảng/hình trong báo cáo tiến độ với `results/` | `tasks/T008-huan-bao-cao-tien-do-2-3-trang.md` | Huấn | T008 |
| 08/12/2026 | Claude Code (claude-sonnet-5-5) | D | Đối chiếu số liệu, tham chiếu chéo và định dạng mục 1.5 với `results/` và Chương 1 của Huấn (không viết hộ nội dung) | `tasks/T024-phi-viet-muc-1-5-tien-xu-ly-va-chia-du-lieu.md` | Phi | T024 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | M | Viết `fit`, `mse`, `prepare_data`, `mape_of`, `train_one`, `gradient_flow_table`, `sklearn_comparison`, `plot_curves`, `run` (thí nghiệm MLP B5.3–B5.5) | `src/mlp.py`, `src/config.py`, `tests/test_mlp_phi.py` | Phi | T013 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | M | Viết `weekly_mape`, `model_tables`, `zscore_by_train`, `lag_table`, `leakage_experiment`, `run` (R1) | `src/evaluate.py`, `src/config.py`, `tests/test_evaluate_phi.py` | Phi | T015 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | M | Viết `two_feature_samples`, `forward_221`, `bce`, `initial_params`, `step_221`, `finite_diff_W1`, `print_b72`, `print_b72_input` (mã đối chiếu; không làm phần tính tay) | `src/hand_calc.py`, `src/config.py`, `tests/test_hand_calc_phi.py` | Phi | T014 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | D | Hướng dẫn công thức từng bước và kiểm từng số Phi tính cho B7.2, đối chiếu với mã | `tasks/T014-phi-tinh-tay-mang-2-2-1.md` | Phi | T014 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | D | Giải thích và hỏi tự kiểm hiểu các hàm R1 | `tasks/T015-phi-giao-thuc-du-bao-khong-ro-ri.md` | Phi | T015 |
| 11/12/2026 | Claude Code (claude-sonnet-5-5) | D | Giải thích và hỏi tự kiểm hiểu các hàm B5.3–B5.5 | `tasks/T013-phi-thi-nghiem-mlp-va-doi-chung-thu-vien.md` | Phi | T013 |
| 13/12/2026 | Claude Code (claude-opus-5-5) | M | Viết kiểm khả tách bằng LP khả thi và bảng 4.6, thêm vào `run`; test (khả tách, lật nhãn, XOR, khớp PLA hội tụ) | `src/perceptron.py` (`check_separable_lp`, `separability_lp`, `_lp_verdict`, `separability_table`, `run`), `tests/test_perceptron_viet.py` | Việt | T019 |
| 13/12/2026 | Claude Code (claude-opus-5-5) | D | Rà tình trạng các task trễ hạn T019–T023, soạn nháp tin nhắn trả lời Phi | `tasks/T019-viet-kiem-kha-tach-va-bat-bien-theo-eta.md` | Việt | T019 |
| 13/12/2026 | Claude Code (claude-opus-5-5) | M | Viết LDA hai lớp và nhiều lớp, bảng và hình PCA 12 biến thời tiết (phương sai, loadings, sai số tái tạo), test | `src/features.py` (`lda_two_class`, `lda_multiclass`, `_class_stats`, `_unit_sign`, `reconstruction_error`, `pca_variance_table`, `pca_loading_table`, `plot_pca_variance`, `run`), `tests/test_features_viet.py` | Việt | T020 |
| 13/12/2026 | Claude Code (claude-opus-5-5) | M | Viết mã đối chiếu tính tay (không tính tay thay, không in kết quả trước khi Việt tính) | `src/hand_calc_viet.py` (`six_samples`, `pla_epoch_steps`, `pca_6x2`, `lda_6x2`, `print_input`, `print_results`), `tests/test_hand_calc_viet.py` | Việt | T022 |
| 14/12/2026 | Claude Code (claude-opus-5-5) | T | Giải thích khái niệm cho mục 2.2: hàm mất mát perceptron J_P, PLA như SGD lô 1, bất biến theo η, định lý Novikoff, Pocket, LP khả thi | Chương 2 (2.2) | Việt | T023 |
| 14/12/2026 | Claude Code (claude-opus-5-5) | D | Dàn ý và câu hỏi gợi ý mục 2.2 (không viết đoạn), đối chiếu ký hiệu với `src/perceptron.py` và mục 2.1 của Huấn | Chương 2 (2.2) | Việt | T023 |
| 14/12/2026 | Claude Code (claude-opus-5-5) | B | Rà và sửa chính tả, ký hiệu, trích dẫn mục 2.2 (bỏ số trang chưa kiểm, điền số công thức (2.4), đổi w₀ thành w_{d+1}); dựng file Word với công thức OMML; 15/12: chèn trích dẫn tạm [2, tr. 175–183] cho định lý Novikoff (2.2.4) theo góp ý của Phi | Chương 2 (2.2) | Việt | T023 |
| 14/12/2026 | Antigravity | M | Viết mã đối chiếu tính tay B7.1(a) hồi quy logistic và test tổng hợp (không tính tay thay, không in đáp án trước khi Huấn tính) | `src/hand_calc_huan.py` (`sigmoid`, `bce_loss`, `logistic_grad`, `one_step_logistic_gd`, `six_samples`, `verify_hand_calc`, `print_input`, `print_results`), `tests/test_hand_calc_huan.py` | Huấn | T017 |
| 14/12/2026 | Antigravity | D | Hướng dẫn 5 bước công thức, đối chiếu kết quả tính tay ≤ 10⁻⁴ và hỏi tự kiểm hiểu 4 câu cho `src/hand_calc_huan.py` | `tasks/T017-huan-tinh-tay-mot-buoc-gd-logistic.md` | Huấn | T017 |
| 14/12/2026 | Claude Code (claude-opus-5-5) | D | Dàn ý chi tiết, câu hỏi kiểm hiểu, rà công thức, ký hiệu và số liệu so với `src/mlp.py`, `results/` và mục 2.1; Phi tự viết toàn bộ đoạn văn | Báo cáo mục 2.3, Chương 5, mục 6.2 | Phi | T025 |
| 14/12/2026 | Claude Code (claude-opus-5-5) | D | Dàn ý, rà định nghĩa chỉ số so với `docs/CONVENTIONS.md` và Chương 1; Phi tự viết toàn bộ đoạn văn | Báo cáo mục 2.5 | Phi | T026 |
| 15/12/2026 | Claude Code (claude-opus-5-5) | M | Cộng `LDA_SW_RIDGE`·I vào S_W khi suy biến (đề B7.3) và phát cảnh báo thay vì báo lỗi; sửa test tương ứng | `src/features.py` (`_class_stats`, `lda_multiclass` chỉ sửa chú thích), `tests/test_features_viet.py` | Việt | T020 |
