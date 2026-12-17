---
id: T030
title: Phân tích sai số theo bối cảnh và thử thích nghi
phase: P4
checklist: R3
owner: phi
status: doing
due: 18/12/2026
files: src/evaluate.py,src/config.py,tests/test_evaluate_phi.py,docs/decisions/,results/tables,docs/trace_phi.md
depends: -
---
# T030 — Phân tích sai số theo bối cảnh và thử thích nghi

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
MAPE theo giờ trong ngày, loại ngày; thử ít nhất 1 cách thích nghi (cửa sổ trượt hoặc tăng trọng số mẫu gần). Trên val; phần (a)/(b) lấy khi chạy `--final`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng R3), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng (Tự kiểm hiểu) và ghi `docs/ai_usage_log.md`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.
- Không tự đặt thông số ngoài `src/config.py`.
- Không sửa file ngoài `files:`.

## Xong khi
- Bảng MAPE theo nhóm và bảng có/không thích nghi trên val.
- `python -m pytest` không có test đỏ; mỗi hình/bảng có một dòng trong `docs/trace_<tên>.md`.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
