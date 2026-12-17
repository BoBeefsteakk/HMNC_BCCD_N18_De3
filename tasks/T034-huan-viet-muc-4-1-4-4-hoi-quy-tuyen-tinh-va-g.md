---
id: T034
title: Viết mục 4.1–4.4 Hồi quy tuyến tính và GD
phase: P4
checklist: B3.4
owner: huan
status: review
due: 17/12/2026
files: docs/trace_huan.md,docs/ai_usage_log.md
depends: T016
---
# T034 — Viết mục 4.1–4.4 Hồi quy tuyến tính và GD

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Huấn tự viết mục 4.1–4.4 theo `docs/BAOCAO_DAN_Y.md`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `src/config.py`
- `docs/CHECKLIST.md` (dòng B3.4), `docs/BAOCAO_DAN_Y.md`

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, ký hiệu, định dạng, trích dẫn.
- Số liệu chỉ lấy từ `results/`.
- Không sửa file ngoài `files:`.

## Xong khi
- Đủ 4.1–4.4, số liệu khớp `results/`.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
**Mục 4.1–4.4 (hoàn tất bản Word chuẩn ngoài git `Chuong_4_1_den_4_4_Huan_SACH.docx`, 5 trang A4, Times New Roman 13 pt, giãn dòng 1,3, Heading 1–2 chuẩn, đã kiểm xuất PDF không tràn/không tách bảng):**
- **4.1 Hồi quy tuyến tính, GD, SGD và mini-batch:** đầy đủ thiết lập bài toán hồi quy Ridge trên 29 đặc trưng sạch (`λ = 0,1`, không phạt bias), Bảng 4.2 (`4_2_toi_uu_tuyen_tinh.csv`) đối chiếu nghiệm đóng, GD toàn lô, SGD, mini-batch 64/256 và Momentum (cả 5 bộ tối ưu hội tụ sát nghiệm đóng: MAPE val `4,5579%`, sai lệch trọng số `< 10⁻⁴` với GD/Momentum).
- **4.2 Vai trò của Momentum:** Hình 4.2 (`4_2_gd_momentum_loss.png`) so sánh trực tiếp đường cong mất mát giữa GD, SGD, mini-batch và GD + Momentum (`β = 0,9`), giải thích cơ chế giảm dao động theo phương độ cong lớn và tăng tốc dọc đáy thung lũng hẹp.
- **4.3 Thí nghiệm tốc độ học và chuẩn hóa z-score:** Bảng 4.4 (`4_4_quyet_dinh_eta.csv`) và Hình 4.4 (`4_4_eta_zscore_comparison.png`) quét 5 giá trị `η` theo thang log cho hai chế độ có/không z-score; giải thích bằng số điều kiện Hessian (`κ(H) = 35,11` có z-score vs `1,19×10⁶` không z-score) và ngưỡng ổn định `η = 2/λ_max`, chỉ rõ đủ ba vùng hội tụ chậm, dao động tắt dần và phân kỳ.
- **4.4 Kiểm tra tính đúng bằng sai phân hữu hạn và đối chiếu nghiệm đóng:** Bảng 4.5 (`4_5_kiem_tra_gradient_ridge.csv`), sai số tương đối lớn nhất `6,88×10⁻¹¹ <= 10⁻⁶` trên float64 và chênh lệch nghiệm so với nghiệm đóng/scikit-learn `<= 10⁻⁶`.
- Truy vết: toàn bộ Bảng 4.2, 4.4, 4.5 và Hình 4.2, 4.4 đã có đầy đủ trong `docs/trace_huan.md` (T016).
- Tự kiểm hiểu (model hỏi): không có (task viết báo cáo, không viết mã).

## Ghi chú AI đã dùng
Đã ghi vào `docs/ai_usage_log.md` (2 dòng loại `D` và `B` cho T034). Huấn cần tự đọc lại toàn bộ bản Word bằng lời mình và kiểm số trước khi dán vào bản ghép chung.
