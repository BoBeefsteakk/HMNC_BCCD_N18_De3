---
id: T021
title: PCA đường ngày và LDA loại ngày
phase: P3
checklist: R4
owner: viet
status: done
due: 16/12/2026
files: src/features.py,tests/test_features_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: T020
---
# T021 — PCA đường ngày và LDA loại ngày

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
R4: PCA trên véc tơ 24 giờ chia trung bình ngày; LDA 3 loại ngày + ma trận nhầm lẫn; độ nhạy nhiệt độ từng giờ (MWh/°C) so với bài [7].

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng R4)
- `docs/DE3.md` mục R4; bài [7] (tự đọc để lấy số đối chiếu).

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Không đưa số từ [7] khi chưa tự kiểm trong bài.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Hình thành phần chính, ma trận nhầm lẫn, bảng độ nhạy `6_*` trong `results/`.
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
**R4 (16/12/2026, xong mã, hình, bảng).** `run_r4` trong `src/features.py`, chạy bằng `python run_all.py --only features` (14 s); chỉ đọc train/val. Bảng 3.x của T020 không đổi sau khi tách `day_types`, `lda_day_type_fit`.
- PCA đường ngày (`daily_pca_tables`, Hình/Bảng 6.10, 6.11): 1.463 ngày train, véc tơ 24 giờ chia trung bình ngày, không z-score (cùng đơn vị). PC1 78,8 %, PC2 9,9 %, PC3 3,1 % (tích lũy 91,9 %). Điểm chiếu PC1 trung bình: làm việc +0,139, cuối tuần −0,277, lễ −0,321.
- LDA 3 loại ngày, ma trận nhầm lẫn val (Hình 6.11, Bảng 6.12): làm việc 121/123 đúng; cuối tuần 36/48 đúng, 12 ngày bị đoán là lễ; lễ 9/11 đúng, 2 ngày bị đoán là cuối tuần. Độ chính xác val 0,912, khớp Bảng 3.10.
- Độ nhạy nhiệt độ (`temperature_sensitivity`, Hình 6.12, Bảng 6.13): hệ số của t_tb (trung bình T2M ba thành phố), hồi quy thường trên train. Có kiểm soát loại ngày và mức tải `tai_tb_tuan_tre_240`: từng giờ từ −1,0 (17 giờ) đến 21,4 MWh/°C (7 giờ), gộp mọi giờ (thêm biến giả giờ) 10,3 MWh/°C. Hồi quy đơn gộp mọi giờ 57,8 MWh/°C, nhưng con số này lẫn nhịp ngày (trưa vừa nóng vừa tải cao), không phải độ nhạy thuần.
- Không chắc: (1) kiểm soát bằng mức tải tuần trước có thể hút một phần hiệu ứng nhiệt theo mùa nên hệ số có kiểm soát có thể thấp; (2) chưa so với ≈ 74,8 MWh/°C trong [7]: Việt phải tự đọc [7] xem con số đó đo theo cách nào rồi mới so (không đưa số [7] vào mã).
- Test: thêm 4 test (`day_types`, `daily_pca_tables`, `confusion_table`, `temperature_sensitivity` khôi phục đúng hệ số 50 trên dữ liệu tổng hợp). `python -m pytest`: 184 qua.
- UNKNOWN: hỏi Phi số hình, bảng chính thức của mục 6.5 (đang dùng tạm 6_10–6_13 để không trùng 6.3 của Huấn, 6.4 của Phi) và ai viết đoạn diễn giải mục 6.5.
- Còn dở: diễn giải 2–3 thành phần, so sánh với [7] (Việt tự đọc [7]), chờ Phi chốt số hình/bảng mục 6.5.
- Tự kiểm hiểu (model hỏi): `daily_pca_tables`, `plot_daily_pca` | qua | 17/12/2026 (3 câu: không z-score vì 24 cột cùng đơn vị tỉ số và giữ khác biệt phương sai theo giờ, tổng hàng bằng 24 nên `cov·1 = 0` và trị riêng nhỏ nhất bằng 0; kích thước `scores` `(n, k)`, dịch tâm về gốc trung tâm nên trung bình train bằng 0, `pca(P, k)` giữ nguyên `explained_ratio` vì chia tổng đủ `d` trị riêng; đổi dấu PC1 lật hình và điểm chiếu nhưng kết luận không đổi, cần quy ước dấu để tái lập. Sửa nhỏ: bỏ `- res["mean"]` ở `scores`, giải thích đúng độ lệch `+ mean @ comps.T`, 33 test vẫn xanh vì test chưa assert trung bình 0; đã trả lại)
- Tự kiểm hiểu (model hỏi): `confusion_table`, `plot_confusion`, `lda_day_type_fit`, `day_types` | qua | 17/12/2026 (3 câu: hàng = thực tế, cột = dự đoán, vị trí ô `(1, 2)=12` và `(2, 1)=2`, truyền `labels=[0, 1, 2]` để cố định 3×3; chia tổng hàng cho recall từng lớp và tránh lớp đông làm mờ lớp lễ khi tô màu; cuối tuần ↔ lễ hay nhầm do hình dạng ngày nghỉ sát nhau trên PC1 và `λ₁ = 8,03 ≫ λ₂ = 0,127`, `W` và tâm lớp chỉ học trên train để tránh rò rỉ. Sửa nhỏ: đảo `(y, pred)` thành `(pred, y)`, giải thích đúng chuyển vị bảng 6.12 đổi chỗ 12 và 2, 33 test vẫn xanh vì ma trận val mẫu trong test đối xứng; đã trả lại)
- Tự kiểm hiểu (model hỏi): `temperature_sensitivity`, `plot_sensitivity`, `run_r4` | qua | 17/12/2026 (3 câu: hồi quy đơn 57,8 MWh/°C bị lẫn nhịp ngày–đêm, bỏ giờ 0 trong 23 biến giả để tránh đa cộng tuyến hoàn hảo với cột 1; dùng OLS giữ nguyên đơn vị MWh/°C và tránh chệch co rút của Ridge, `tai_tb_tuan_tre_240` mang quán tính nhiệt mùa nên có thể hút bớt hiệu ứng nhiệt; lọc `WARMUP_WEEKS` để bỏ `NaN` biến trễ, `run_r4` đọc train/val không chạm test, chưa đưa số [7] khi chưa tự đọc. Sửa nhỏ: bỏ lọc warmup, đoán trước đúng `LinAlgError: SVD did not converge` do `NaN` ở `lstsq`, chạy 1 đỏ 32 xanh khớp dự đoán; đã trả lại)
- **Mục 6.5 (18/12/2026, xong).** Việt viết 6.5.1 (diễn giải PC1–PC3: PC1 = giờ hành chính so với ban đêm, chỉ PC1 tách loại ngày; PC2, PC3 có điểm chiếu trung bình theo loại ngày ≈ 0) và 6.5.2 (so với [7]). Đã tự đọc [7] mục 2.1, Hình 1: 74,8 MWh/°C là hệ số góc đường khớp tải toàn quốc theo T2M riêng Panama City, có vẻ theo giờ; bài không nêu cách khớp, R², giai đoạn. Đặt cạnh hồi quy đơn 57,8 (gần kiểu đo của [7] nhất) và có kiểm soát 10,3 MWh/°C (thấp hơn vì biến giả giờ, loại ngày và `tai_tb_tuan_tre_240` tách nhịp ngày–đêm, loại ngày, mức nền theo mùa). File Word gửi Huấn ghép vào khung "CHỜ GHÉP MỤC 6.5" (Drive nhóm, thư mục Việt, `Viet_muc6.5_PhuLucA.docx`). Số hình, bảng 6.10–6.13 vẫn chờ Phi chốt.

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
