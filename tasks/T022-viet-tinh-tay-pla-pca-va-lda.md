---
id: T022
title: Tính tay PLA, PCA và LDA
phase: P3
checklist: B7.1,B7.3
owner: viet
status: review
due: 16/12/2026
files: src/hand_calc_viet.py,tests/test_hand_calc_viet.py,results/tables,results/figures,docs/trace_viet.md
depends: -
---
# T022 — Tính tay PLA, PCA và LDA

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
B7.1(b): một epoch PLA trên 6 mẫu. B7.3: PCA 6×2 và LDA hai lớp.

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B7.1,B7.3)
- `docs/DE3.md` mục B7; `hand_calc.select_six_samples`.

## Không được làm
- AI không làm thay phần tính tay và không sinh số cho Phụ lục A (đề mục 7).
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi giá trị đề xuất vào task và báo Phi.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Tính tay từng bước khớp mã ≤ 10⁻⁴; đúng quy ước dấu véc tơ riêng và ‖w‖ = 1.
- Mỗi hình/bảng có một dòng trong `docs/trace_viet.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Mã đối chiếu (13/12/2026).** `src/hand_calc_viet.py`: `six_samples` (6 mẫu của `hand_calc.two_feature_samples`, nhãn đổi ±1 bằng 2y − 1, làm tròn 4 chữ số rồi mới tính để khớp tính tay), `pla_epoch_steps` (B7.1b), `pca_6x2`, `lda_6x2` (B7.3), `print_input`, `print_results`. Test `tests/test_hand_calc_viet.py` trên 6 mẫu giả (không phải mẫu Phụ lục A).
- Hai đặc trưng: `tai_tb_3_tre`, `tai_tre_336` (khớp tin nhắn của Phi). In dữ kiện: `python -m src.hand_calc_viet --input`.
- **Tính tay (Việt, 13/12/2026):** PLA một epoch, PCA 6×2, LDA hai lớp; tính xong mới chạy `python -m src.hand_calc_viet` để đối chiếu. Mọi số khớp mã đến 4 chữ số, trừ g ở bước 6 của PLA: tay −0,7930, mã −0,7929 (giá trị đúng −0,79294988, lệch 5·10⁻⁵ ≤ 10⁻⁴, do làm tròn). Phụ lục A ghi −0,7929.
- PLA: chỉ bước 1 cập nhật (g = 0 coi là sai); bước 2–6 đều đúng, w̃ cuối epoch = (2,0197; 2,0429; 1). PCA: λ = (2,9689; 0,0091), PC1 giải thích 99,69 %. LDA: det(S_W) = 0,0158 > 0 nên không cần cộng 10⁻³·I; w = (0,9984; −0,0572).
- Hỏi Phi: `hand_calc_viet` chưa nằm trong `run_all.py` (file của Phi); cần gắn thì Phi gắn.
- Tự kiểm hiểu (model hỏi): `six_samples`, `pla_epoch_steps`, `pca_6x2`, `lda_6x2` | qua | 17/12/2026 (3 câu: làm tròn X 4 chữ số trước khi tính để khớp tính tay ≤ 10⁻⁴ và `2y − 1` đổi nhãn {0, 1} → ±1, bỏ dấu `=` ở `yi·g <= 0` khi w̃(0) = 0 làm w̃ đứng im ở 0 cả epoch; đổi mẫu số hiệp phương sai từ n − 1 = 5 sang n = 6 thì hiệp phương sai và trị riêng nhân 5/6, véc tơ riêng và tỉ lệ phương sai không đổi; cộng 10⁻³·I chỉ khi S_W suy biến vì cộng khi khả nghịch sẽ kéo lệch hướng w, `X @ w` ở LDA giữ nguyên phân tách còn PCA cần trừ tâm `Xc`. Sửa nhỏ: đổi `yi * g <= 0` thành `yi * g < 0`, đoán trước đúng 2 test PLA đỏ và w = [0, 0, 0], 2 test PCA/LDA xanh; chạy 2 đỏ 2 xanh khớp dự đoán, đã trả lại)

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
