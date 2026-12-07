---
id: T012
title: Tự cài đặt MLP và kiểm tra gradient
phase: P3
checklist: B5.1,B5.2
owner: phi
status: doing
due: 07/12/2026
files: src/mlp.py,src/config.py,tests/test_mlp_phi.py,docs/decisions/,results/tables,results/figures,docs/trace_phi.md
depends: -
---
# T012 — Tự cài đặt MLP và kiểm tra gradient

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Cài `MLP` bằng NumPy (forward dạng lô, backward theo BP1–BP4, cập nhật mini-batch, ≥ 2 hàm kích hoạt ẩn, đầu ra tuyến tính + MSE) và `grad_check`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B5.1,B5.2)
- Docstring `src/mlp.py`; `tests/test_interfaces.py` (`test_b5_*`); slide Chương 3.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- Không dùng autograd. Không đổi chữ ký giao diện trong docstring.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thêm vào `config.py` thì ghi quyết định vào `docs/decisions/`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- `test_b5_gradient_check_passes_on_deep_net` và `test_b5_training_reduces_loss` xanh, KHÔNG SKIP.
- Sai số gradient ≤ 10⁻⁶ trên ≥ 2 kiến trúc (một kiến trúc ≥ 2 tầng ẩn); bảng sai số theo từng ma trận trọng số trong `results/tables/5_*`.
- Mỗi hình/bảng có một dòng trong `docs/trace_phi.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")
Tự kiểm hiểu (model hỏi): __init__, _forward_cache, forward, loss | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): backward, _phi_prime (đã tự sửa sai cố ý dòng tanh, đọc lỗi grad_check) | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): fit, predict, grad_check (xáo mẫu, beta = 0 là SGD, tính hết gradient rồi mới cập nhật, mục đích kiểm gradient) | qua | 07/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
