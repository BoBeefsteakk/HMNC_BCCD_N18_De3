---
id: T037
title: Viết mục 6.1, 6.2, 6.4 của Chương 6
phase: P4
checklist: R1
owner: phi
status: done
due: 20/12/2026
files: docs/trace_phi.md,docs/ai_usage_log.md
depends: T030,T031
---
# T037 — Viết mục 6.1, 6.2, 6.4 của Chương 6

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Phi tự viết kết quả tập kiểm tra, giao thức không rò rỉ và sai số theo bối cảnh. Mục 6.3 do Huấn, 6.5 do Việt (task T021).

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng R1), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, ký hiệu, định dạng, trích dẫn.
- Số liệu chỉ lấy từ `results/`.
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ 6.1, 6.2, 6.4, khớp `results/tables/6_*`.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Đã viết 6.1, 6.2, 6.4 ngoài git và ghép vào bản báo cáo chung; số liệu đối chiếu với `results/tables/6_*`, `9_*`.
Tự kiểm hiểu (model hỏi): không có (task viết báo cáo). Các hàm sinh số liệu đã tự kiểm ở T015, T030, T031.

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
