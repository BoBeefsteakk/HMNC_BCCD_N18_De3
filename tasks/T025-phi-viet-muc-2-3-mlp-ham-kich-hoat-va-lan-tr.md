---
id: T025
title: Viết mục 2.3 MLP, hàm kích hoạt và lan truyền ngược
phase: P3
checklist: B2.1
owner: phi
status: review
due: 16/12/2026
files: docs/trace_phi.md,docs/ai_usage_log.md
depends: T012
---
# T025 — Viết mục 2.3 MLP, hàm kích hoạt và lan truyền ngược

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Phi tự viết mục 2.3 (~1,5 trang): MLP, hàm kích hoạt (tanh, sigmoid, ReLU), hàm mất mát có L2, khởi tạo, lan truyền ngược BP1–BP4, kiểm tra gradient. Dàn ý: `docs/BAOCAO_DAN_Y.md` bảng mục 2.

## Đầu vào cần đọc
- `docs/BAOCAO_DAN_Y.md` (Chương 2, mục 2.3), `docs/CHECKLIST.md` (B2.1), `docs/CONVENTIONS.md` (ký hiệu)
- Tài liệu: [1, tr. 115–146]; [2, tr. 214–232]
- `src/mlp.py` (`forward`, `loss`, `backward`, `_phi_prime`, `grad_check`), `results/tables/5_1_mlp_grad_check.csv`, `tasks/T012-phi-tu-cai-dat-mlp-va-kiem-tra-gradient.md`
- Mục 2.1 của Huấn trong `Chuong_1_Hoan_chinh.docx` hoặc bản 2.1 mới nhất (thống nhất ký hiệu, cách trích dẫn)

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà ký hiệu, công thức, số liệu, định dạng và trích dẫn.
- Ký hiệu phải thống nhất với mục 2.1 của Huấn (w, η, J, λ, β).
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ các ý: công thức forward, hàm mất mát có L2 (bias không phạt), BP1–BP4, đạo hàm hàm kích hoạt, kiểm tra gradient (ngưỡng 1e-6).
- Công thức khớp `src/mlp.py` (kích thước W[l] là (d_l, d_{l-1}), Z = A_prev Wᵀ + b).
- Mỗi công thức có số, mỗi mục có trích dẫn.
- Ghi `docs/ai_usage_log.md` nếu có dùng AI để rà.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
