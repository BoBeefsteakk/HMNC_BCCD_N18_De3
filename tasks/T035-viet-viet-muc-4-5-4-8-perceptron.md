---
id: T035
title: Viết mục 4.5–4.8 Perceptron
phase: P4
checklist: B4.3
owner: viet
status: review
due: 19/12/2026
files: docs/trace_viet.md,docs/ai_usage_log.md
depends: T027
---
# T035 — Viết mục 4.5–4.8 Perceptron

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Việt tự viết mục 4.5–4.8 theo `docs/BAOCAO_DAN_Y.md`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/VIET.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B4.3), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, ký hiệu, định dạng, trích dẫn.
- Số liệu chỉ lấy từ `results/`.
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ 4.5–4.8, số liệu khớp `results/`.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Mục 4.5–4.8 (Việt tự viết, 17/12/2026).** Đã viết đủ 4 mục theo `docs/BAOCAO_DAN_Y.md` và đối chiếu số liệu khớp `results/`:
- **4.5 PLA và Pocket (B4.1):** bài toán phụ "giờ cao điểm" (nhãn ±1, ngưỡng phân vị 90% tính trên cả 209 tuần train trước khi bỏ 4 tuần khởi động → 34.440 giờ, 3.507 cao điểm = 10,18 %, 12 biến thời tiết), đầy đủ quy ước $\tilde{x}=(x,1) \in \mathbb{R}^{13}$, $\tilde{w}^{(0)}=0$, $y_i g_i \le 0$ (kể cả $g_i=0$), thứ tự duyệt, dừng ở 50 epoch / 0 lỗi, cơ chế Pocket.
- **4.6 Khả tách tuyến tính (B4.2):** LP khả thi theo [3, §8.6.1] (`scipy.optimize.linprog`, HiGHS), khớp Bảng 4.6 (`4_6_kha_tach_lp.csv`, `Infeasible` ở cả gốc và z-score), giải thích bất biến affine và hệ quả với Novikoff / Pocket.
- **4.7 Thực nghiệm perceptron (B4.3):** khớp Bảng 4.1 (`4_1_pla_pocket_epoch_error.csv`), Hình 4.1 (`4_1_pla_pocket_epoch_error.png`) với 5 hạt giống 2044–2048 (ĐLC chia $n-1$), đối chiếu mốc đoán toàn $-1$ (3.507 lỗi = 10,18 % vs Pocket z-score xáo 3.248,2 = 9,43 %), và kiểm chứng bất biến theo $\eta \in \{0{,}01;\,0{,}3;\,1;\,7\}$ khớp Bảng 4.3 (`4_3_pla_eta_invariance.csv`, sai lệch max $9{,}8\times 10^{-14}$).
- **4.8 So sánh với tuyến tính và MLP (B4.4):** khớp Bảng 4.7 (`4_7_so_sanh_perceptron.csv`) và Hình 4.5 (`4_5_vung_quyet_dinh.png`, từ T027 của Phi) trên tập val; giải thích qua hàm mất mát $J_P$ không phạt mẫu đúng sát biên (2.157 PLA / 2.227 Pocket), vì sao Ridge trên ±1 kém nhất dù $J_P/n=0{,}0194$ nhỏ nhất, ưu thế dự báo tải liên tục rồi so ngưỡng (Ridge B3, MLP B5), và vùng quyết định 2 chiều trên `tai_tb_3_tre` (trung bình 3 mốc trễ 336/504/672 giờ) và `tai_tre_336`.
- Truy vết: Hình 4.1, Bảng 4.1, 4.3, 4.6 đã có trong `docs/trace_viet.md`; Hình 4.5 và Bảng 4.7 do Phi sinh ở T027 (`docs/trace_phi.md`).
- Tự kiểm hiểu (model hỏi): không có (task viết báo cáo, không viết mã).

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
