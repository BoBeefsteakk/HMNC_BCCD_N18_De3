---
id: T027
title: So sánh perceptron với tuyến tính và MLP
phase: P4
checklist: B4.4
owner: phi
status: done
due: 17/12/2026
files: src/evaluate.py,src/config.py,tests/test_evaluate_phi.py,run_all.py,docs/decisions/,results/tables,results/figures,docs/trace_phi.md
depends: T013
---
# T027 — So sánh perceptron với tuyến tính và MLP

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
So perceptron/Pocket với mô hình tuyến tính (B3) và MLP (B5) trên val; vẽ vùng quyết định trên 2 đặc trưng.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B4.4), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng (Tự kiểm hiểu) và ghi `docs/ai_usage_log.md`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.
- Không tự đặt thông số ngoài `src/config.py`.
- Không sửa file ngoài `files:`.

## Xong khi
- Bảng so sánh trên val và hình vùng quyết định; giải thích qua hàm mất mát perceptron.
- `python -m pytest` không có test đỏ; mỗi hình/bảng có một dòng trong `docs/trace_phi.md`.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi):
- `classification_scores` | qua | 20/12/2026
- `perceptron_loss_parts` | qua | 20/12/2026
- `_sign` | qua | 20/12/2026
- `perceptron_comparison` | qua | 20/12/2026
- `decision_plane` | qua | 20/12/2026
- `plot_decision_plane` | qua | 20/12/2026
- `run_b44` | qua | 20/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
