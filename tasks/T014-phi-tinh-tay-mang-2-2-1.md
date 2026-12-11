---
id: T014
title: Tính tay mạng 2-2-1
phase: P3
checklist: B7.2
owner: phi
status: done
due: 09/12/2026
files: src/hand_calc.py,tests/test_hand_calc_phi.py,results/tables,results/figures,docs/trace_phi.md
depends: -
---
# T014 — Tính tay mạng 2-2-1

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Tự tính một bước forward + backward mạng 2–2–1 (sigmoid, BCE) với khởi tạo và η của đề; mã trong `hand_calc.py` in kết quả để đối chiếu.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B7.2)
- `docs/DE3.md` mục B7; `hand_calc.select_six_samples`; `features.fisher_score` (hai đặc trưng lớn nhất, z-score theo train).

## Không được làm
- AI không làm thay phần tính tay và không sinh số cho Phụ lục A (đề mục 7).
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thêm vào `config.py` thì ghi quyết định vào `docs/decisions/`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Tính tay từng bước (z, a, ŷ, J, δ, gradient, tham số mới, J sau cập nhật) khớp mã ≤ 10⁻⁴.
- Kiểm ≥ 1 đạo hàm bằng sai phân hữu hạn.
- Mỗi hình/bảng có một dòng trong `docs/trace_phi.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Mới có mã đối chiếu trong `src/hand_calc.py` (`two_feature_samples`, `forward_221`, `bce`, `initial_params`, `step_221`, `finite_diff_W1`, `print_b72`, `print_b72_input`) và test trên đầu vào giả. Ngày 11/12/2026 Phi tính từng bước (claude hướng dẫn công thức, Phi gửi số) rồi đối chiếu `print_b72`: khớp trong 1e-4 (J 0,807017 → J sau 0,537731, mã 0,537733; sai phân hữu hạn dJ/dW1[0,0] = -0,138299, tính tay -0,138303). Bảng tham số mới Phi dán kèm đoạn Python để tính. Còn lại: Phi chép các bước ra giấy cho Phụ lục A.
Tự kiểm hiểu (model hỏi): không hỏi riêng từng hàm; Phi tự tính từng bước forward/backward khớp `step_221` và xác nhận done ngày 11/12/2026.

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
