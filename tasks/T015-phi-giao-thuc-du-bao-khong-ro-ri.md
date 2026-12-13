---
id: T015
title: Giao thức dự báo không rò rỉ
phase: P3
checklist: R1
owner: phi
status: done
due: 12/12/2026
files: src/evaluate.py,src/config.py,tests/test_evaluate_phi.py,docs/decisions/,results/tables,results/figures,docs/trace_phi.md
depends: -
---
# T015 — Giao thức dự báo không rò rỉ

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Bảng đặc trưng – độ trễ nhỏ nhất – lý do hợp lệ, và thí nghiệm có/không rò rỉ (dùng nhầm L(h−24), L(h−168)) trên val.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng R1)
- `src/guards.py` (`lag_violations`, `min_safe_lag`); `docs/CONVENTIONS.md` mục 1.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Đặc trưng rò rỉ chỉ dùng trong thí nghiệm minh họa, không đưa vào mô hình chính.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thêm vào `config.py` thì ghi quyết định vào `docs/decisions/`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Bảng độ trễ và bảng so sánh có/không rò rỉ trong `results/tables/6_*`, đo trên val.
- Mỗi hình/bảng có một dòng trong `docs/trace_phi.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Đã cài trong `src/evaluate.py`: `weekly_mape`, `model_tables`, `zscore_by_train`, `lag_table`, `leakage_experiment`, `run`. Lệnh `python run_all.py --only evaluate` (in TODO cuối vì B9 chưa làm). MAPE val: sạch 4,56%; thêm L(h−168) 4,44%; thêm L(h−24) 4,29%; thêm cả hai 4,20%. `python -m pytest`: 147 đạt, 1 bỏ qua.
Tự kiểm hiểu (model hỏi): weekly_mape (trung bình theo tuần) | qua | 11/12/2026
Tự kiểm hiểu (model hỏi): lag_table (vì sao không dùng được số chưa xảy ra) | qua | 11/12/2026
Tự kiểm hiểu (model hỏi): leakage_experiment (vì sao không chọn mô hình rò rỉ) | qua | 11/12/2026
Tự kiểm hiểu (model hỏi): zscore_by_train (vì sao chỉ lấy thống kê của train) | qua | 11/12/2026
Tự kiểm hiểu (model hỏi): model_tables, run (vì sao chưa đụng tập kiểm tra) | qua | 11/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
