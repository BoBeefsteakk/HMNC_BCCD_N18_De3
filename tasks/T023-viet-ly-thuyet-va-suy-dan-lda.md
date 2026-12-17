---
id: T023
title: Lý thuyết và suy dẫn LDA
phase: P3
checklist: B2.1,B2.2
owner: viet
status: review
due: 16/12/2026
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
- 14/12: xong mục 2.2 (Perceptron, PLA, Pocket, kiểm khả tách LP), công thức (2.9)–(2.15); file Word `Chuong_2_2_Perceptron_Viet.docx` trên Drive nhóm (thư mục Việt). Báo Phi: 2.3 đánh tiếp từ (2.16).
- 15–16/12: xong mục 2.4 (Fisher, PCA, LDA, chọn đặc trưng) và suy dẫn B2.2(d) ở 2.4.4, công thức (2.23)–(2.31), đã đưa vào file Word Chương 2 trên Drive nhóm. Câu chữ 2.2, 2.4 do Việt tự viết; suy dẫn LDA 2.4.4 do Việt tự làm (trả lời Phi 16/12). AI chỉ dàn ý, câu hỏi gợi ý, rà soát, sửa chính tả và dựng công thức trong Word (xem `docs/ai_usage_log.md`, T023).
- Hỏi Phi: cả chương dùng w hay w̃ (2.1 dùng w); trùng ký hiệu ở 2.4: m₀/m₁ với m (mini-batch), λ (trị riêng) với λ (L2).
- Tự kiểm hiểu (model hỏi): không có (T023 không có hàm do AI viết)

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
