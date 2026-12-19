---
id: T031
title: Chạy tập kiểm tra một lần và bootstrap
phase: P4
checklist: B9.1
owner: phi
status: done
due: 19/12/2026
files: src/evaluate.py,run_all.py,tests/test_evaluate_phi.py,results/tables,results/figures,docs/trace_phi.md,src/config.py,docs/ai_usage_log.md,.gitignore,results/logs,scripts/tasks.py,TEAM.md
depends: T027,T028,T029,T030
---
# T031 — Chạy tập kiểm tra một lần và bootstrap

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chốt mọi mô hình rồi chạy `python run_all.py --final` đúng một lần: bảng mọi mô hình và mô hình cơ sở, CI 95% bootstrap theo tuần, tách (a) 37 tuần và (b) 14 tuần.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B9.1), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- Không chọn lại mô hình sau khi xem tập kiểm tra.
- Chạy `--final` đúng một lần.
- Không sửa file ngoài `files:`.

## Xong khi
- Mọi mô hình đã chốt trước khi chạy; bảng kết quả có CI.
- `python -m pytest` không có test đỏ; mỗi hình/bảng có một dòng trong `docs/trace_<tên>.md`.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi):
- `b91_context` | qua | 20/12/2026
- `final_models` | qua | 20/12/2026
- `summary_from_weekly` | qua | 20/12/2026
- `b91_tables` | qua | 20/12/2026
- `run_b91` | qua | 20/12/2026
- `paired_week_test` | qua | 20/12/2026
- `paired_test_from_saved` | qua | 20/12/2026
- `run_all._Tee` (ghi nhật ký UTF-8 theo stage) | qua | 20/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
