---
id: T029
title: So sánh với CND và mô hình cơ sở, viết mục 6.3
phase: P4
checklist: R2
owner: huan
status: doing
due: 17/12/2026
files: src/cnd_compare.py,tests/test_cnd_compare_huan.py,results/tables,docs/trace_huan.md
depends: -
---
# T029 — So sánh với CND và mô hình cơ sở, viết mục 6.3

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Mã so mô hình với dự báo CND, trễ 336 giờ và trung bình tuần 2–4: MAPE, RMSE, sai số đỉnh/đáy/năng lượng, chỉ số kỹ năng, số tuần tốt hơn CND. Chạy thử trên val; `--final` do Phi chạy ở task B9.1. Huấn tự viết mục 6.3.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng R2), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng (Tự kiểm hiểu) và ghi `docs/ai_usage_log.md`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.
- Không tự đặt thông số ngoài `src/config.py`.
- Không sửa file ngoài `files:`.

## Xong khi
- Hàm chạy được cho cả val và test (test chỉ mở qua `--final`); bảng trên val; mục 6.3 nháp.
- `python -m pytest` không có test đỏ; mỗi hình/bảng có một dòng trong `docs/trace_<tên>.md`.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
- **Mã R2 (`src/cnd_compare.py` & `tests/test_cnd_compare_huan.py`):**
  - Cài đặt đầy đủ: `skill_score`, `weekly_metrics` (MAPE, MAE, RMSE, sai số đỉnh/đáy/năng lượng tuần theo `[7]`), `baseline_predictions` (3 mô hình cơ sở: dự báo CND căn theo `config.CND_SHIFT_HOURS = -1`, trễ 336 giờ `config.BASELINE_LAG_HOURS`, trung bình cùng giờ các tuần 2–4 `config.FEATURE_LAGS_HOURS`), `compare_models`, `fit_and_predict_models`, `evaluate_split` và `run`.
  - Hỗ trợ cả `val` (`final=False`, tuyệt đối không đọc `test_a`/`test_b`) lẫn `test_a`, `test_b` (chỉ mở khi `final=True` đi qua `guards.open_test_set(final)` để Phi gọi ở task B9.1; có unit test chặn `TestSetLockError`).
- **Kết quả chạy thử trên tập kiểm định (`val`, 26 tuần — `results/tables/6_3_cnd_compare_val.csv` & `6_3b_cnd_compare_weekly_val.csv`):**
  - `du_bao_cnd`: MAPE `4,7036%` (bỏ 5 giờ tải thấp 20/01/2019: `4,0847%`), RMSE `66,61 MWh`, sai số đỉnh `44,32 MWh` (`2,76%`), năng lượng tuần `3,01%`.
  - `co_so_tre_336`: MAPE `6,3015%`, RMSE `99,15 MWh`, Skill vs CND `−0,3397`, thắng CND `8/26` tuần (`30,77%`).
  - `co_so_tb_tuan_2_4`: MAPE `5,2171%`, RMSE `80,32 MWh`, Skill vs CND `−0,1092`, thắng CND `7/26` tuần (`26,92%`).
  - `ridge_29_dac_trung`: MAPE `4,5579%` (bỏ 5 giờ tải thấp: `3,9101%`), RMSE `65,91 MWh`, sai số đỉnh `56,68 MWh` (`3,45%`), năng lượng tuần `2,25%`, Skill vs CND `+0,0310`, thắng CND **`16/26` tuần (`61,54%`)**.
  - `mlp_momentum` (`29-64-64-32-1`, sigmoid, momentum): MAPE `4,2787%` (bỏ 5 giờ tải thấp: `3,6438%`), RMSE `61,27 MWh`, sai số đỉnh `64,83 MWh` (`3,97%`), năng lượng tuần `2,31%`, Skill vs CND `+0,0903`, thắng CND **`19/26` tuần (`73,08%`)**.
- **Nháp mục 6.3:** đã soạn bản nháp mục 6.3 ngoài git theo kết quả `val` (chờ số `test_a`/`test_b` sau khi Phi chạy `--final` ở B9.1 để điền chốt).
- **Kiểm thử:** `python -m src.cnd_compare` chạy sạch trên `val`; `python -m pytest` (**173 passed, 0 failed**).
- Tự kiểm hiểu (model hỏi): (đang chờ Huấn trả lời 4 câu cho `src/cnd_compare.py` trước khi chuyển `status: review`)

## Ghi chú AI đã dùng
Đã thêm 1 dòng loại `M` vào `docs/ai_usage_log.md` cho `src/cnd_compare.py` và `tests/test_cnd_compare_huan.py`. Sẽ bổ sung dòng loại `D`/`B` sau khi hoàn tất Tự kiểm hiểu và rà mục 6.3.
