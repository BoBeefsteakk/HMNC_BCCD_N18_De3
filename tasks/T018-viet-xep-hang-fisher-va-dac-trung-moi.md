---
id: T018
title: Xếp hạng Fisher và đặc trưng mới
phase: P3
checklist: B6.1,B6.2
owner: viet
status: review
due: 05/12/2026
files: src/features.py,tests/test_features_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: -
---
# T018 — Xếp hạng Fisher và đặc trưng mới

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Bảng xếp hạng Fisher và tương quan của đặc trưng gốc; xây ≥ 5 đặc trưng mới có cơ sở nghiệp vụ (trễ ≥ 240 giờ, trượt theo tuần, lịch, thời tiết).

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B6.1,B6.2)
- Kết quả T007; `docs/CONVENTIONS.md` mục 7 (trễ, Tref, Fisher); slide Chương 4.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Không dùng trễ < 240 giờ; thống kê chỉ tính trên train.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- `results/tables/3_*`: bảng Fisher đặc trưng gốc; bảng đặc trưng mới (tên, công thức, ý nghĩa, Fisher trước và sau).
- Nhận xét ≥ 3 đặc trưng mạnh/yếu theo ý nghĩa nghiệp vụ và nhóm đặc trưng dư thừa (ghi ở "Kết quả").
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Mã và bảng (07/12/2026).** Trong `src/features.py`: `run`, `original_feature_table`, `correlation_pairs`, `t_mean`, `tref_grid`, `new_feature_info`, `make_new_features`, `new_feature_table`, `plot_correlation` (không đổi `pca`, `fisher_score`). Lệnh `python run_all.py --only features` (1,8 s).
- Dữ liệu: chỉ train; nhãn ±1 giờ cao điểm, ngưỡng trên cả 209 tuần train, rồi bỏ 4 tuần khởi động: 34.440 giờ, 3.507 giờ +1 (giống bảng 4.1). Tref (lưới `config.TREF_QUANTILES`) cũng tính trên cả 209 tuần train.
- Đặc trưng gốc (15 = 12 thời tiết + 3 lịch): Bảng 3.1 (Fisher), 3.2 (tương quan), 3.3 (cặp theo |r|), Hình 3.1. Fisher cao nhất: T2M_dav 1,791; T2M_toc 1,717; T2M_san 1,378; thấp nhất TQL_dav 0,005. Cặp |r| lớn nhất: T2M_san–T2M_dav 0,958; T2M_toc–T2M_san 0,922; T2M_toc–T2M_dav 0,920; QV2M_san–QV2M_dav 0,917; Holiday_ID–holiday 0,871.
- 15 đặc trưng mới (Bảng 3.4): trễ 336/504/672, trung bình và ĐLC của 3 trễ, trung bình tuần trễ 240–407 giờ, sin/cos giờ, cuối tuần, t_tb, CDH với 5 Tref. Mọi đặc trưng từ phụ tải có trễ ≥ 240 giờ (`guards.lag_violations` rỗng, `run` dừng nếu vi phạm). Fisher cao nhất: tai_tb_3_tre 2,950; tai_tre_336 2,477; gio_cos 2,167 (giờ dạng số 0,0002).
- Test `tests/test_features_viet.py` (7 test mới): giá trị trễ, đổi phụ tải ở giờ t không làm đổi đặc trưng nào trước t + 240, ≥ 5 đặc trưng qua cổng 72 giờ, lịch và CDH, xếp hạng Fisher, cặp tương quan, cột bảng 3.4. `python -m pytest`: 138 passed, 1 skipped.

**Cần Phi xem / quyết:**
1. ĐLC của 3 trễ (`tai_dlc_3_tre`) đang chia n − 1; CONVENTIONS chưa nói. Fisher không đổi khi nhân hằng số nên bảng 3.4 không phụ thuộc lựa chọn này.
2. "Fisher trước và sau": mình hiểu là Fisher của đặc trưng liên quan trước biến đổi (giờ 0–23 → sin/cos; thứ 0–6 → cuối tuần; T2M tốt nhất → t_tb; t_tb → CDH). Đặc trưng trễ không có "trước" (nguồn là biến đích). Hiểu khác thì báo mình.
3. Hình 3.1 có thể trùng ý với Hình 1.5 (heatmap EDA của Huấn); giữ hay bỏ do Phi quyết khi ghép.
4. Chọn một Tref bằng MAPE trên val (CONVENTIONS mục 7) cần mô hình, chưa làm ở T018.

**Phi trả lời 4 điểm trên (07/12/2026):**
1. Chấp nhận ĐLC của 3 trễ chia n − 1 (Fisher không đổi theo lựa chọn này). Dòng trong `docs/decisions` do Phi ghi (thư mục của Phi).
2. Chấp nhận cách hiểu "Fisher trước và sau" như trên. Báo cáo ghi rõ đặc trưng trễ không có "trước" vì nguồn là biến đích.
3. Giữ cả Hình 3.1 và Hình 1.5 tới lúc ghép báo cáo (T010), khi đó chọn bỏ một hình.
4. Chọn Tref bằng MAPE trên val chuyển sang T020 hoặc khi có mô hình tuyến tính (T016).

- Sau tự kiểm hiểu: `run` dừng nếu `make_new_features` sinh cột không khai trong `new_feature_info` (cổng 72 giờ đọc trễ từ đó, cột lạ sẽ lọt); test `test_make_new_features_columns_match_info`. Bảng không đổi. `python -m pytest`: 139 passed, 1 skipped.

**Nhận xét đặc trưng mạnh/yếu và nhóm dư thừa (Việt tự viết, 07/12/2026):**

Nhom dac trung manh (dong gop chinh vao kha nang phan tach lop):

Dac trung tre cua phu tai va gio_cos (Bang 3.4): Cac dac trung tre phu tai va bien doi cosin theo gio dat Fisher J cao nhat toan bo tap dac trung moi: tai_tb_3_tre (J = 2,950), tai_tre_336 (J = 2,477), tai_tre_504 (J = 2,332), tai_tre_672 (J = 2,286) va gio_cos (J = 2,167, cao hon han bien gio 0-23 goc co J = 0,0002). Trong do, cos(2 * pi * h / 24) tach truc tiep khung gio giua ngay/ban ngay khoi ban dem/rang sang, phu hop voi quy luat xuat hien gio cao diem cua phu tai.

Nhom nhiet do T2M va bien dan xuat (Bang 3.1 & 3.4): Ba bien nhiet do goc dan dau Bang 3.1 gom T2M_dav (J = 1,791), T2M_toc (J = 1,717) va T2M_san (J = 1,378). Cac bien phai sinh theo nhiet do nhu cdh_q10 (J = 1,722), cdh_q25 (J = 1,707) va t_tb (J = 1,701) cung giu muc phan tach cao nho phan anh nhu cau lam mat theo nhiet do.

Nhom dac trung yeu (kha nang phan tach don bien thap):

Nhom TQL (Bang 3.1): TQL_toc (J = 0,013, hang 10), TQL_san (J = 0,008, hang 14) va TQL_dav (J = 0,005, hang 15 - thap nhat) co Fisher J rat nho du gia tri bien phan bo trong khoang 0 den 0,485 voi trung binh 0,085 - 0,152 va do lech chuan 0,067 - 0,089. Nguyen nhan la bien thien cua luong nuoc may/mua (TQL) khong gan voi co che hinh thanh gio cao diem theo khung gio hoat dong, khien hai lop co phan phoi trung lap manh theo tieu chi Fisher.

Cac bien yeu khac: gio_sin chi dat J = 0,017 (thap hon nhieu so voi gio_cos o muc 2,167) vi mang dau trai nguoc giua hai nua chu ky ngay khi xet don bien; ngoai ra school (J = 0,010), W2M_toc (J = 0,011) va cac bien QV2M (J = 0,013 - 0,051) cung co gia tri phan tach don bien thap.

Nhom dac trung du thua (tuong quan cao theo Bang 3.3):

Cum 3 bien nhiet do T2M: T2M_san - T2M_dav (r = 0,958), T2M_toc - T2M_san (r = 0,922) va T2M_toc - T2M_dav (r = 0,920) tuong quan rat chat voi nhau; du deu dung dau Bang 3.1 nhung giu ca ba gay trung lap thong tin nhiet do, co the gop/dai dien bang t_tb (J = 1,701).

Cum do am QV2M va cap bien ngay le: QV2M_san - QV2M_dav (r = 0,917), QV2M_toc - QV2M_san (r = 0,855), QV2M_toc - QV2M_dav (r = 0,821) va Holiday_ID - holiday (r = 0,871) co muc tuong quan cao, phan anh thong tin trung lap trong tung nhom bien.
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")
Tự kiểm hiểu (model hỏi): make_new_features | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): new_feature_info | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): new_feature_table | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): original_feature_table | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): correlation_pairs | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): t_mean | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): tref_grid | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): plot_correlation | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): run | qua | 07/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
