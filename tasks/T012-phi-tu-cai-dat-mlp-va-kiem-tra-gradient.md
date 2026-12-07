---
id: T012
title: Tự cài đặt MLP và kiểm tra gradient
phase: P3
checklist: B5.1,B5.2
owner: phi
status: review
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
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Đã làm: lớp MLP trong src/mlp.py gồm khởi tạo (Xavier, He, zeros), lan truyền thuận, hàm mất mát J = 1/(2n)·Σ(ŷ−y)² + (l2/2)·ΣW², lan truyền ngược theo BP1–BP4 dạng lô, fit mini-batch (SGD và momentum, xáo mẫu mỗi epoch), predict và grad_check (sai phân trung tâm).
Lệnh đã chạy: python -m pytest (130 passed, 1 skipped là lda_two_class của T020; hai test test_b5_* không còn SKIP) và python run_all.py --only mlp.
Số liệu: kiểm gradient 5 cấu hình (tanh, sigmoid, relu; 1 và 2 tầng ẩn; có và không L2), sai số tương đối lớn nhất 3,5e-10, ngưỡng 1e-6. Bảng: results/tables/5_1_mlp_grad_check.csv.
Đã thử cố ý sửa sai _phi_prime của tanh (1 - a thay vì 1 - a**2): grad_check đỏ ở các tầng ẩn (sai số lớn nhất 0,378), tầng ra vẫn đúng; test "mất mát giảm" vẫn xanh nên không đủ để bắt lỗi.
Còn dở: B5.3–B5.5 (thí nghiệm kiến trúc, khởi tạo, SGD so với momentum, L2, đối chứng sklearn) làm ở T013. B5_MOMENTUM_BETA = 0,9 là giá trị tạm. Chưa ghi quyết định về hàm mất mát vào docs/decisions.
Tự kiểm hiểu (model hỏi): __init__, _forward_cache, forward, loss | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): backward, _phi_prime (đã tự sửa sai cố ý dòng tanh, đọc lỗi grad_check) | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): fit, predict, grad_check (xáo mẫu, beta = 0 là SGD, tính hết gradient rồi mới cập nhật, mục đích kiểm gradient) | qua | 07/12/2026

## Ghi chú AI đã dùng
Có. Claude Code viết mã MLP (khởi tạo, forward, loss, backward, fit, predict, grad_check, grad_check_table, run) và test; ghi trong docs/ai_usage_log.md (loại M, kèm tên hàm). Tôi đã qua tự kiểm hiểu cho cả ba nhóm hàm và tự sửa một lỗi cố ý để đọc kết quả kiểm gradient.
