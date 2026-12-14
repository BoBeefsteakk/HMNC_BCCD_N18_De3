---
id: T029
title: So sánh với CND và mô hình cơ sở, viết mục 6.3
phase: P4
checklist: R2
owner: huan
status: todo
due: 17/12/2026
files: src/cnd_compare.py,tests/test_cnd_compare_huan.py,results/tables,docs/trace_huan.md
depends: -
---
# T029 — So sánh với CND và mô hình cơ sở, viết mục 6.3

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Mã so mô hình với dự báo CND, trễ 336 giờ và trung bình tuần 2–4: MAPE, RMSE, sai số đỉnh/đáy/năng lượng, chỉ số kỹ năng, số tuần tốt hơn CND. Chạy thử trên val; `--final` do Phi chạy ở task B9.1. Huấn tự viết mục 6.3.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng R2), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng (Tự kiểm hiểu) và ghi `docs/ai_usage_log.md`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.
- Không tự đặt thông số ngoài `src/config.py`.
- Không sửa file ngoài `files:`.

## Xong khi
- Hàm chạy được cho cả val và test (test chỉ mở qua `--final`); bảng trên val; mục 6.3 nháp.
- `python -m pytest` không có test đỏ; mỗi hình/bảng có một dòng trong `docs/trace_<tên>.md`.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
