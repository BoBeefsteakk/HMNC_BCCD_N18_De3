---
id: T023
title: Lý thuyết và suy dẫn LDA
phase: P3
checklist: B2.1,B2.2
owner: viet
status: todo
due: 12/12/2026
files: docs/trace_viet.md
depends: -
---
# T023 — Lý thuyết và suy dẫn LDA

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Tự viết lý thuyết perceptron/PLA/Pocket, PCA, LDA, chọn đặc trưng (Chương 2) và suy dẫn B2.2(d): w ∝ S_W⁻¹(m1 − m0).

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B2.1,B2.2)
- `docs/CHECKLIST.md` B2.1, B2.2 (tài liệu và số trang phải trích).

## Không được làm
- AI không viết đoạn báo cáo và không làm thay suy dẫn (đề mục 7); chỉ giải thích khái niệm, dàn ý, sửa chính tả.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Bản viết (Google Docs) gửi Phi, ký hiệu khớp mã, có trích dẫn đã tự đọc.
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
