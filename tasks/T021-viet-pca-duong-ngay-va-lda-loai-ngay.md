---
id: T021
title: PCA đường ngày và LDA loại ngày
phase: P3
checklist: R4
owner: viet
status: doing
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
- Còn dở: tự kiểm hiểu các hàm mới (chưa hỏi), diễn giải 2–3 thành phần, so sánh với [7].
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
