---
id: T032
title: Phân tích lỗi, mục 6.6 và Kết luận
phase: P4
checklist: B9.2
owner: phi
status: done
due: 20/12/2026
files: src/evaluate.py,src/config.py,tests/test_evaluate_phi.py,results/tables,docs/trace_phi.md,docs/ai_usage_log.md
depends: T031
---
# T032 — Phân tích lỗi, mục 6.6 và Kết luận

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Ít nhất 10 mẫu sai, phân nhóm nguyên nhân; hạn chế; khuyến nghị triển khai; trả lời 4 câu hỏi nghiên cứu trong Kết luận. Phi tự viết.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B9.2), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, ký hiệu, định dạng, trích dẫn.
- Số liệu chỉ lấy từ `results/`.
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ 10 mẫu, nhóm nguyên nhân dựa trên số liệu; Kết luận trả lời đủ 4 câu.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi):
- `error_analysis` | qua | 20/12/2026
- `error_analysis_from_saved` | qua | 20/12/2026
- `plot_hourly_mape` | qua | 20/12/2026
- `plot_hourly_mape_from_saved` | qua | 20/12/2026
- `hand_calc.run` | qua | 20/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
