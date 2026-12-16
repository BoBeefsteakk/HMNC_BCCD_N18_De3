---
id: T020
title: PCA, LDA và chọn đặc trưng
phase: P3
checklist: B6.3,B6.4
owner: viet
status: review
due: 16/12/2026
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
- Diễn giải PCA chuyển cho T033 (Huấn), đã gửi ghi chú loadings (Phi chốt 16/12/2026).

**Thông số (Phi đã chốt trong `src/config.py`, 14–15/12):** `PCA_VAR_THRESHOLD = 0.90` (k = 5), `LDA_SW_RIDGE = 1e-3` (`_class_stats` cộng vào S_W khi suy biến và cảnh báo), `SELECT_LASSO_ALPHAS`, `SELECT_CORR_MAX`, `SELECT_FILTER_K`. Họ lọc Phi làm ở `evaluate.filter_select` (T028, trên `main`).

**Chọn đặc trưng B6.4 (16/12/2026), Bảng 3.9.** `run_selection` → `selection_table` trong `src/features.py`; dữ liệu `evaluate.model_tables()` (29 cột, train bỏ tuần khởi động, val), X chuẩn hóa bằng `evaluate.zscore_by_train`; chỉ train/val. Lệnh `python run_all.py --only features` (16 s).
- Bọc (`sfs_forward`): SFS tiến, ridge nghiệm đóng λ = `B3_LAMBDA`, mỗi bước thêm cột làm MAPE val nhỏ nhất, dừng khi không giảm. Giữ 9 cột theo thứ tự thêm: `tai_tb_3_tre`, `T2M_san`, `holiday`, `tai_dlc_3_tre`, `TQL_toc`, `cuoi_tuan`, `W2M_toc`, `gio_sin`, `cdh_q75`. MAPE val 13,41 % (chỉ hệ số tự do) → 4,41 %.
- Nhúng (`lasso_select`): sklearn `Lasso` trên X z-score, đích MWh; α = 1 có MAPE val nhỏ nhất (4,54 %), giữ 19 cột (tên đầy đủ ở cột `dac_trung_giu` của bảng). α = 1e-3 và 1e-2 giữ cả 29 cột và sklearn báo chưa hội tụ (cột `hoi_tu` = False); hai α này không được chọn.
- Không chắc, hỏi Phi: lưới α (1e-3…1) so với đích ở thang MWh là nhỏ nên Lasso gần như không loại cột. Thử riêng (không đưa vào bảng): nếu chuẩn hóa cả đích theo train thì α = 1e-2 tốt nhất, giữ 16 cột, MAPE val 4,54 %. Giữ cách hiện tại (đúng mô tả của Phi) trừ khi Phi đổi.

**LDA 3 loại ngày B6.4 (16/12/2026), Bảng 3.10.** `lda_day_type_table`: mỗi ngày là véc tơ 24 giờ chia trung bình ngày (`day_profiles`); loại ngày: lễ nếu cờ `holiday` bật ở quá nửa số giờ (nhãn giờ đã lùi 1 giờ nên ngày trước lễ có 1 giờ bật cờ, ngày lễ có 23 giờ), cuối tuần nếu Thứ Bảy/Chủ Nhật, còn lại làm việc. `lda_multiclass` k = 2, trị riêng `lda_eigvals`, phân loại theo trung bình lớp gần nhất trong không gian chiếu (`nearest_mean_predict`).
- Train 1.463 ngày (985 / 386 / 92), val 182 ngày (123 / 48 / 11). λ₁ = 8,03, λ₂ = 0,127. Độ chính xác train 0,925, val 0,912 (làm việc 0,984, cuối tuần 0,750, lễ 0,818).
- 24 cột cộng lại bằng 24 nên S_W suy biến: đã cộng 1e-3·I (dòng `sw_cong_ridge`). Đối chiếu: bỏ một cột giờ thì S_W không suy biến, λ₁ = 8,04, val 0,896 (lệch 3 ngày); ridge có ảnh hưởng nhẹ, không bằng 0.
- Test: `tests/test_features_viet.py` thêm 6 test (SFS chọn đúng cột thật, đường MAPE giảm ngặt, mô hình rỗng = trung bình train; Lasso α lớn giữ ít cột hơn; nhãn loại ngày với cờ lễ lệch 1 giờ; λ khớp `scipy.linalg.eigh(S_B, S_W)`; phân loại trung bình gần nhất). `python -m pytest`: 176 qua, không SKIP.
- Chưa merge `origin/main` vào nhánh: merge xung đột ở `docs/ai_usage_log.md` (dòng T020 15/12 của Việt và dòng T028 của Phi cùng thêm sau một dòng). Theo TEAM.md mục 4, mình dừng, chưa tự giải.
- Tự kiểm hiểu (model hỏi): `_class_stats` | qua | 16/12/2026 (3 câu: chia S_W cho n có đổi w không, khi S_W suy biến thì sao, qua sau khi trả lời lại theo mã; vì sao S_W của bảng 3.10 chỉ hạng 23 dù có 1.463 ngày; cộng 1e-3·I làm gì với trị riêng và vì sao phải nêu rõ. Sửa nhỏ: thêm `S_W = S_W / len(y)` trước `rank`, đoán trước đúng 2 test đỏ (ridge mạnh lên 4 lần; λ phóng đại 180 lần), chạy khớp, đã trả lại)
- Tự kiểm hiểu (model hỏi): `sfs_forward`, `_ridge_val_mape`, `selection_table` | qua | 16/12/2026 (3 câu: path[0] là mô hình chỉ có hệ số tự do = trung bình train, vì sao MAPE 13,41 %; MAPE val sau khi chọn trên val bị lạc quan, so sánh khách quan dùng tập kiểm tra, không chọn bằng test; SFS tham lam bỏ lỡ cặp bổ trợ (ví dụ gio_sin/gio_cos), 436 lần gọi so với 2²⁹ tập con. Sửa nhỏ: thay `break` bằng `pass`, đoán trước đúng assert giảm ngặt đỏ, hai assert còn lại xanh; chạy 1 đỏ 28 xanh, đã trả lại)
- Tự kiểm hiểu (model hỏi): `lasso_select` | qua | 16/12/2026 (3 câu: phạt L1 có lực kéo hằng α nên đưa hệ số về đúng 0, L2 thì không; α so với thang MWh của phần dư nên lưới 1e-3…1 gần như không loại cột, chuẩn hóa đích làm α không đơn vị; ý nghĩa hoi_tu = False, vì sao chọn α = 1 vẫn đứng, vì sao không cần hạt giống. Sửa nhỏ: đổi bộ lọc cảnh báo sang "ignore", 29 test vẫn xanh, giải thích đúng hoi_tu luôn True và lỗ hổng test thiếu ca không hội tụ; đã trả lại)
- Tự kiểm hiểu (model hỏi): `day_profiles` | qua | 16/12/2026 (3 câu: hàng chia trung bình ngày nên tổng bằng 24, S_W hạng 23 (hỏi ở `_class_stats`); ngưỡng quá nửa số giờ vì nhãn giờ lùi 1 giờ, "có giờ nào bật" cho 136 thay vì 92 ngày lễ; lễ ưu tiên hơn cuối tuần, chia trung bình ngày để LDA nhìn hình dạng chứ không nhìn mức tải theo năm. Sửa nhỏ: đổi ngưỡng thành `> 0`, nhãn thành [2, 2, 1], 1 đỏ 28 xanh, giải thích sau khi chạy; đã trả lại)
- Tự kiểm hiểu (model hỏi): `lda_eigvals`, `_between_scatter` | qua | 16/12/2026 (3 câu: nhân trái wᵀ suy ra thương Rayleigh = λ, mẫu số > 0 vì ‖w‖ = 1 và S_W xác định dương; S_B hạng ≤ C − 1 vì Σ n_c(m_c − m) = 0, đọc λ₁ = 8,03 ≫ λ₂ = 0,127; bỏ trọng số n_c thì lớp ít mẫu (lễ) có tiếng nói lớn hơn. Sửa nhỏ: bỏ n_c trong S_B, đoán trước đúng chỉ test `lda_eigvals` đỏ (λ nhỏ đi 60 lần), test `lda_multiclass` xanh vì các lớp bằng nhau nên W không đổi; chạy khớp, đã trả lại)
- Tự kiểm hiểu (model hỏi): `nearest_mean_predict`, `lda_day_type_table`, `run_selection` | qua | 16/12/2026 (3 câu: kích thước `dist` (182, 3) qua broadcasting; tâm lớp chỉ tính từ train, tính từ val là rò rỉ nhãn; train 0,925 / val 0,912 sát nhau vì mô hình ít tham số so với 1.463 ngày, `run_selection` chỉ đọc train/val, `final` không mở test. Sửa nhỏ: đổi `argmin` thành `argmax`, đoán trước đúng chỉ test `nearest_mean_predict` đỏ ở assert đầu, độ chính xác val sẽ tụt mạnh; chạy 1 đỏ 28 xanh, đã trả lại)

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
