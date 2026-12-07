---
id: T016
title: Thí nghiệm tốc độ học và z-score
phase: P3
checklist: B3.3,B2.1
owner: huan
status: todo
due: 10/12/2026
files: src/optim_linear.py,tests/test_optim_linear_huan.py,results/tables,results/figures,docs/trace_huan.md
depends: -
---
# T016 — Thí nghiệm tốc độ học và z-score

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Quét ≥ 4 giá trị η theo thang log, so có/không z-score, giải thích bằng số điều kiện. Tự viết phần lý thuyết GD, SGD, mini-batch, momentum cho Chương 2.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B3.3,B2.1)
- Kết quả T003; slide Chương 1.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7). Phần lý thuyết B2.1 bạn tự viết trên Google Docs.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Hình và bảng `4_*` trong `results/` chỉ ra hội tụ chậm, dao động, phân kỳ.
- Số điều kiện của Hessian có trong một bảng ở `results/tables/`.
- Phần lý thuyết GD có trích dẫn, gửi Phi.
- Mỗi hình/bảng có một dòng trong `docs/trace_huan.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
