---
id: T019
title: Kiểm khả tách và bất biến theo eta
phase: P3
checklist: B4.2,B4.3
owner: viet
status: review
due: 09/12/2026
files: src/perceptron.py,tests/test_perceptron_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: -
---
# T019 — Kiểm khả tách và bất biến theo eta

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Cài `check_separable_lp` (LP khả thi bằng `scipy.optimize.linprog`) trên train; hoàn tất B4.3 (kiểm bất biến theo η khi w̃(0) = 0).

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B4.2,B4.3)
- Kết quả T006, T011; slide Chương 2.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Không tự đổi chữ ký hàm đã có; `pla` hiện không có tham số η, cần đổi thì báo Phi trước.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Bảng `results/tables/4_*` ghi trạng thái LP và kết luận khả tách.
- Test chứng minh kết quả không đổi theo η khi w̃(0) = 0.
- Rà đủ yêu cầu B4.3 (≥ 5 hạt giống, chuẩn hóa, thứ tự duyệt).
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☑ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Bất biến theo η (04/12/2026, xong).** `pla` giữ nguyên chữ ký; thân vòng lặp tách ra `_pla_steps(X, y, max_epochs, shuffle, seed, eta)` (cập nhật w̃ <- w̃ + η·y_i·x̃_i), `pla` gọi với η = 1 nên kết quả cũ không đổi một bit (test `test_pla_is_eta_one_case_bit_for_bit`).
- Test `tests/test_perceptron_viet.py`: η ∈ {0,01; 0,3; 1; 7; 250}, dữ liệu khả tách (không xáo) và không khả tách (xáo, 5 hạt giống): số lỗi theo epoch trùng hẳn với η = 1; w̃_η/η khớp w̃_1 (rtol 1e-9); dấu g trên mọi mẫu như nhau.
- Đã chạy thử trên train thật (4 cấu hình gốc/z-score × cố định/xáo, η ∈ {0,01; 0,3; 7}, 50 epoch): số lỗi theo epoch trùng hẳn, sai lệch tương đối lớn nhất của w̃_η/η so với w̃_1 khoảng 1e-13 (làm tròn số thực). Lần chạy này không ghi bảng: muốn có bảng cho báo cáo thì cần Phi thêm danh sách η vào `src/config.py`.
- `python -m pytest`: 122 passed, 3 skipped.

**Bảng 4.3 (07/12/2026, xong).** Sau khi merge `main` (có `config.PLA_ETAS`), `run` gọi `eta_invariance_table` và ghi `results/tables/4_3_pla_eta_invariance.csv` (lệnh `python run_all.py --only perceptron`, 657 s). Train 34.440 giờ, 4 cấu hình như bảng 4.1, η ∈ {0,01; 0,3; 1; 7}:
- Số lỗi cuối theo η không đổi và trùng cột PLA của bảng 4.1: gốc/cố định 4105; gốc/xáo 5742,4 ± 2522,09; z-score/cố định 5776; z-score/xáo 4492,4 ± 1143,12 (5 hạt giống).
- Mọi lần chạy có cả dãy lỗi theo epoch trùng η = 1; sai lệch lớn nhất ‖w̃_η/η − w̃_1‖_∞ / ‖w̃_1‖_∞ ≤ 9,8·10⁻¹⁴ (làm tròn số thực); 0 mẫu đổi dấu g.
- Bảng 4.1 chạy lại ra y hệt bản cũ. Test `test_eta_invariance_table_rows_and_values`; dòng Bảng 4.3 trong `docs/trace_viet.md`. `python -m pytest`: 123 passed, 3 skipped.

**Khả tách bằng LP, Bảng 4.6 (13/12/2026, xong mã).** `check_separable_lp(X̃, y)` giải bài toán khả thi y_i·x̃_i·w̃ ≥ 1 với mọi i [3, §8.6.1] (`scipy.optimize.linprog`, HiGHS, mục tiêu 0, w̃ không chặn). Khả tách chặt tương đương hệ này có nghiệm, vì chia w̃ cho lề nhỏ nhất. Status 0 trả True, status 2 (vô nghiệm) trả False, status khác thì báo lỗi, không đoán. Hàm phụ: `separability_lp`, `_lp_verdict`, `separability_table`; `run` ghi `results/tables/4_6_kha_tach_lp.csv` trước bảng 4.1.
- Train 34.440 giờ (3.507 giờ +1), 12 biến thời tiết + hệ số tự do (13 ẩn, 34.440 ràng buộc): LP **vô nghiệm** ở cả dữ liệu gốc và z-score (status 2, HiGHS "Infeasible", khoảng 1 s mỗi lần). Kết luận: train **không khả tách tuyến tính**. Khớp bảng 4.1: PLA không lần nào về 0 lỗi sau 50 epoch, Pocket còn khoảng 3.250–3.500 lỗi.
- Test (`tests/test_perceptron_viet.py`): dữ liệu khả tách cho True và nghiệm LP có lề ≥ 1; lật nhãn cho False; XOR cho False; khớp với PLA hội tụ; các cột của bảng 4.6.
- Số bảng 4.6 vì 4.4 và 4.5 đã là của Huấn; Phi đổi số khi ghép thì báo mình.
- Sau tự kiểm hiểu: Việt thêm vào test XOR đặc trưng x₁·x₂, khi đó LP trả True; nghiệm tay w̃ = (2, 2, −4, −1) cho y·g = 1 ở cả 4 điểm. Trong `run` chỉ thêm đoạn gọi `separability_table` và ghi bảng. Chạy lại `python run_all.py --only perceptron` (806 s): bảng 4.1, 4.3, hình 4.1 không đổi một byte.
- `python -m pytest`: 165 passed, 0 skipped.
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")
Tự kiểm hiểu (model hỏi): _pla_steps | qua | 04/12/2026
Tự kiểm hiểu (model hỏi): eta_invariance_table | qua | 07/12/2026
Tự kiểm hiểu (model hỏi): check_separable_lp | qua | 13/12/2026
Tự kiểm hiểu (model hỏi): separability_lp | qua | 13/12/2026
Tự kiểm hiểu (model hỏi): _lp_verdict | qua | 13/12/2026
Tự kiểm hiểu (model hỏi): separability_table | qua | 13/12/2026

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
