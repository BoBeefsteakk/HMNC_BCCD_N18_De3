---
id: T019
title: Kiểm khả tách và bất biến theo eta
phase: P3
checklist: B4.2,B4.3
owner: viet
status: todo
due: 09/12/2026
files: src/perceptron.py,tests/test_perceptron_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: -
---
# T019 — Kiểm khả tách và bất biến theo eta

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Cài `check_separable_lp` (LP khả thi bằng `scipy.optimize.linprog`) trên train; hoàn tất B4.3 (kiểm bất biến theo η khi w̃(0) = 0).

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B4.2,B4.3)
- Kết quả T006, T011; slide Chương 2.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Không tự đổi chữ ký hàm đã có; `pla` hiện không có tham số η, cần đổi thì báo Phi trước.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Bảng `results/tables/4_*` ghi trạng thái LP và kết luận khả tách.
- Test chứng minh kết quả không đổi theo η khi w̃(0) = 0.
- Rà đủ yêu cầu B4.3 (≥ 5 hạt giống, chuẩn hóa, thứ tự duyệt).
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
