---
id: T026
title: Viết mục 2.5 Các chỉ số đánh giá
phase: P3
checklist: B2.1
owner: phi
status: review
due: 17/12/2026
files: docs/trace_phi.md,docs/ai_usage_log.md
depends: -
---
# T026 — Viết mục 2.5 Các chỉ số đánh giá

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Phi tự viết mục 2.5 (~0,5 trang): các chỉ số dùng trong báo cáo (MAPE theo tuần rồi lấy trung bình, MAE, RMSE, chỉ số kỹ năng, sai số đỉnh/đáy/năng lượng tuần theo [7]; chỉ số phụ cho bài toán cao điểm). Dàn ý: `docs/BAOCAO_DAN_Y.md` bảng mục 2.

## Đầu vào cần đọc
- `docs/BAOCAO_DAN_Y.md` (mục 2.5), `docs/CHECKLIST.md` (B2.1), `docs/CONVENTIONS.md` mục 4 (định nghĩa chỉ số)
- Tài liệu [7] (nguồn đề)
- Mục 1.2 của Huấn (đã nêu công thức MAPE và chỉ số kỹ năng, tránh lặp, chỉ trỏ lại khi cần)

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà ký hiệu, công thức, số liệu, định dạng và trích dẫn.
- Ký hiệu phải thống nhất với mục 2.1 của Huấn (w, η, J, λ, β).
- Không sửa file ngoài `files:`.

## Xong khi
- Mỗi chỉ số có công thức đánh số, đơn vị, ý nghĩa và khi nào dùng.
- Khớp mục 1.2 của Huấn và `docs/CONVENTIONS.md` mục 4, không mâu thuẫn ký hiệu.
- Có trích dẫn [7].
- Ghi `docs/ai_usage_log.md` nếu có dùng AI để rà.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
