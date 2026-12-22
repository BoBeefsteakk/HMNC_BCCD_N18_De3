---
id: T038
title: Slide vấn đáp tối đa 15 trang
phase: P5
checklist: HS
owner: phi
status: review
due: 24/12/2026
files: docs/trace_phi.md,docs/ai_usage_log.md
depends: T010
---
# T038 — Slide vấn đáp tối đa 15 trang

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Slide vấn đáp (mã HS) tối đa 15 trang, làm sau khi báo cáo chốt (T010). Số liệu, hình, bảng chỉ lấy từ `results/` và báo cáo cuối; hình, bảng bị cắt khỏi báo cáo vẫn được dùng. Huấn và Việt gửi Phi 2–3 ý chính và 1 hình hoặc bảng cho phần mình trước 22/12/2026; mỗi người tự trình bày phần mình khi vấn đáp.

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- AI được viết mã phần tự cài đặt (GD/SGD/mini-batch/momentum, PLA/Pocket, MLP + backprop, PCA, LDA), nhưng bạn phải giải thích được từng dòng và ghi `docs/ai_usage_log.md`.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- Tối đa 15 trang kể cả bìa; số liệu khớp `results/tables` và báo cáo; trả lời đủ 4 câu hỏi nghiên cứu.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Bản v10 (22/12/2026, ngoài git) đủ 15 trang, số kết quả chính khớp `results/tables`. Đã sửa: slide 3 và lời nói slide 5 ghi TQL là "lượng mưa lỏng" cho khớp báo cáo; slide 12 ghi rõ "khởi tạo 0" đo trên mạng 64-32 tanh. Còn: Phi xem lại, tự tick "Tôi giải thích được" rồi đặt done.
Tự kiểm hiểu (model hỏi): không có (slide, không viết hàm trong `src/`).

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
