---
id: T017
title: Tính tay một bước GD logistic
phase: P3
checklist: B7.1
owner: huan
status: todo
due: 10/12/2026
files: src/hand_calc_huan.py,tests/test_hand_calc_huan.py,results/tables,results/figures,docs/trace_huan.md
depends: -
---
# T017 — Tính tay một bước GD logistic

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
B7.1(a): tự tính một bước GD theo lô cho hồi quy logistic trên 6 mẫu (w̃(0) = 0, η = 0,1, J = trung bình BCE).

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B7.1)
- `docs/DE3.md` mục B7; `hand_calc.select_six_samples`; `features.fisher_score`.

## Không được làm
- AI không làm thay phần tính tay và không sinh số cho Phụ lục A (đề mục 7).
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Tính tay từng bước (ŷ, J, ∇J, w̃(1), J sau cập nhật) khớp mã ≤ 10⁻⁴.
- Mỗi hình/bảng có một dòng trong `docs/trace_huan.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
