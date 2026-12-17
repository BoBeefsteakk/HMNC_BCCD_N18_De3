---
id: T009
title: Bảng truy vết (Phụ lục D) và kiểm cấu trúc báo cáo
phase: P5
checklist: B10.1
owner: huan
status: review
due: 19/12/2026
files: docs/BAOCAO_DAN_Y.md,docs/trace_huan.md
depends: T008
---
# T009 — Bảng truy vết (Phụ lục D) và kiểm cấu trúc báo cáo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Ghép bảng truy vết (Phụ lục D) từ `docs/trace_phi.md`, `docs/trace_huan.md`, `docs/trace_viet.md`; kiểm báo cáo đúng cấu trúc mục 5 của đề và quy định 2.3 (mã B10.1; phần "chạy lại một lệnh" của B10.1 do Phi).

## Đầu vào cần đọc
- `docs/CHECKLIST.md` (dòng B10.1), `docs/CONVENTIONS.md` mục 5, `docs/BAOCAO_DAN_Y.md`
- Ba file truy vết `docs/trace_*.md`

## Không được làm
- **AI không sinh đoạn báo cáo** (đề mục 7: cấm vô điều kiện). AI chỉ được sửa chính tả, diễn đạt (loại B, chỉ sửa chữ), dàn ý và đối chiếu số liệu (loại D); ghi `docs/ai_usage_log.md`.
- Không tự viết phần của Phi hoặc Việt: mỗi người tự viết phần khối mình (vấn đáp hỏi từng người). Việc của bạn là ghép, định dạng, kiểm nhất quán.
- Số liệu chỉ lấy từ tệp trong `results/`; không có kết quả thì ghi "chưa có", không bịa số.
- Không sửa file ngoài `files:`; thiếu thông tin thì ghi vào task và báo Phi.

## Xong khi
- Bảng Phụ lục D: mỗi hình, bảng trong báo cáo có một dòng (số | tệp | hàm hoặc ô | mã task) và tệp đó tồn tại trong `results/`.
- Báo cáo đúng cấu trúc mục 5 của đề; danh sách chỗ lệch (nếu có) gửi Phi.

## Tôi giải thích được
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
- **Tổng hợp & kiểm tra Phụ lục D (bảng truy vết 3 thành viên — đã ghép vào bản Word `HMNC_BCCD_N18_De3_BAN_GOP_HOAN_CHINH.docx`, trang 59–62):**
  - Hợp nhất đủ **50 dòng truy vết** từ `docs/trace_huan.md` (16 dòng), `docs/trace_viet.md` (21 dòng) và `docs/trace_phi.md` (13 dòng).
  - Kiểm tra đối chiếu trực tiếp với thư mục `results/figures/` và `results/tables/`: **52/52 tệp kết quả đều tồn tại thật**, **0 tệp thiếu**, **0 tệp mồ côi chưa ghi truy vết**.
  - Đã xử lý cảnh báo trùng nhãn `Bảng 1.3` trong `docs/trace_huan.md` (ghi rõ `1_3_eda_breakdown.csv` là tệp phụ trợ trích dẫn trong văn xuôi mục 1.4 để không đụng `Bảng 1.3` của Phi ở mục 1.5 cho `1_4_split_sizes.csv`).
- **Kiểm tra cấu trúc báo cáo ghép theo mục 2.3 và mục 5 của `docs/DE3.md`:**
  - Bản ghép tổng thể (`HMNC_BCCD_N18_De3_BAN_GOP_HOAN_CHINH.docx` & `.pdf`): chuẩn A4 (`21 × 29,7 cm`), Times New Roman `13 pt`, giãn dòng `1,3`, lề `2/2/3/2 cm`, `0` trang trống, `103` công thức OMML, `13` hình, `73` bảng, Mục lục tự động chuẩn `Heading 1/2/3`; trích dẫn `[1]`, `[2]`, `[3]`, `[7]`, `[8]` khớp 2 chiều 100% giữa thân bài và Tài liệu tham khảo.
- **Danh sách chỗ lệch / việc cần chốt với Phi trước T010:**
  1. **Ngân sách số trang phần thân (ưu tiên cao):** Phần thân hiện tại (Chương 1 → Kết luận) khoảng **50 trang** (vượt khung **25–35 trang** của mục 6.4 đề) và còn 6 mục chờ ghép (`1.5`, `6.1`, `6.4`, `6.5`, `6.6`, `Kết luận`). Khi chốt T010 cần cả nhóm thống nhất rút gọn văn xuôi và chiều cao hình/bảng ở Chương 2–5 để đưa phần thân về đúng **≤ 35 trang**. (Phần Phụ lục A–D hiện 6 trang, dự kiến sau khi ghép đủ A.1(b)/A.2/A.3 là ~9–10 trang ≤ 15 trang — đạt.)
  2. **Đánh số lại Bảng/Hình tuần tự theo từng chương ở T010:** Hiện Chương 3 xuất hiện `Bảng 3.1 → 3.4 → 3.5 → 3.6 → 3.9 → 3.7` (`3.9` đứng trước `3.7`) và Chương 4 xuất hiện `4.2, 4.4, 4.5` (mục 4.1–4.4) trước `4.6, 4.1, 4.3, 4.7` (mục 4.5–4.8). Khi ghép chốt sẽ đánh số tuần tự 1, 2, 3… trong văn bản và giữ tên tệp gốc `results/...` trong cột tệp của Phụ lục D.
  3. **Rà bỏ 6 chỗ còn mã chấm nội bộ ở phần Việt/Phi khi chốt cuối:** mục 2.4 (`R4`, `B7.3`, `B6.4`), mục 4.8 (`Ridge (B3)`, `MLP (B5)`), tiêu đề mục `6.2 (R1)` (toàn bộ phần Huấn viết đã `0` mã nội bộ).
  4. **9 phần chờ ghép ở T010 & mở đầu:** `1.5`, `6.1`, `6.4`, `6.6`, `Kết luận`, `A.2` (Phi); `6.5`, `A.1(b)`, `A.3` (Việt); số `test_a`/`test_b` chốt mục `6.3` sau `--final`; thêm Danh mục hình/bảng, 3 MSSV & chữ ký Phụ lục B.
  5. **Quyền truy cập GitHub (mục 2.2 đề):** Nhắc Phi chuyển repo từ **public → private** và mời giảng viên nếu nộp mã qua GitHub.
- Tự kiểm hiểu (model hỏi): không có (task tổng hợp bảng truy vết Phụ lục D và kiểm cấu trúc báo cáo, không viết mã sản phẩm).

## Ghi chú AI đã dùng
Đã ghi vào `docs/ai_usage_log.md` (1 dòng loại `D` cho đối chiếu tự động 52 tệp `results/` và kiểm cấu trúc báo cáo, 1 dòng loại `B` cho dựng ghép bản Word tổng hợp kèm Phụ lục D ngoài git).
