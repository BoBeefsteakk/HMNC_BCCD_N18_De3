---
id: T008
title: Báo cáo tiến độ 2–3 trang
phase: P2
checklist: TĐ
owner: huan
status: review
due: 27/11/2026
files: docs/BAOCAO_DAN_Y.md,docs/trace_huan.md
depends: T003,T005,T006
---
# T008 — Báo cáo tiến độ 2–3 trang

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Soạn báo cáo tiến độ 2–3 trang (mã TĐ): kết quả EDA, cách chia dữ liệu, kết quả ban đầu của GD và perceptron, kế hoạch phần còn lại. Không nộp là bị trừ 0,5 điểm.

## Đầu vào cần đọc
- `TEAM.md`, `docs/HUAN.md`, `docs/CONVENTIONS.md`, `docs/CHECKLIST.md` (dòng TĐ)
- `docs/BAOCAO_DAN_Y.md` (mục "Báo cáo tiến độ")
- Kết quả của T001, T003, T005, T006 (xin từng người; đây là phần của họ viết)

## Không được làm
- **AI không sinh đoạn báo cáo** (đề mục 7: cấm vô điều kiện). AI chỉ được sửa chính tả, diễn đạt (loại B, chỉ sửa chữ), dàn ý và đối chiếu số liệu (loại D); ghi `docs/ai_usage_log.md`.
- Không tự viết phần của Phi hoặc Việt: mỗi người tự viết phần khối mình (vấn đáp hỏi từng người). Việc của bạn là ghép, định dạng, kiểm nhất quán.
- Số liệu chỉ lấy từ tệp trong `results/`; không có kết quả thì ghi "chưa có", không bịa số.
- Không sửa file ngoài `files:`; thiếu thông tin thì ghi vào task và báo Phi.

## Xong khi
- Bản nháp 2–3 trang gửi Phi duyệt trước **28/11/2026**; nộp trước **30/11/2026** (nơi nộp theo thông báo của giảng viên).
- Đủ 4 ý đề yêu cầu; mỗi người đã tự viết phần khối mình, bạn chỉ ghép và định dạng.
- Mọi con số đều có trong `results/` hoặc ghi rõ "chưa có".

## Tôi giải thích được
- [x] Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
- Đã ghép đầy đủ báo cáo tiến độ (tệp `.docx` lưu ngoài git, không commit vào repo theo quy ước) từ phần tự viết của cả 3 thành viên (giữ nguyên nội dung của Phi về chia dữ liệu/quy tắc 72 giờ và Việt về PLA/Pocket, ghép cùng phần EDA/GD-Momentum của Huấn và bảng kế hoạch các giai đoạn còn lại), đủ cả 4 ý bắt buộc của mốc tiến độ:
  1. Bài toán nghiệp vụ & kết quả EDA (`results/tables/1_2_eda_summary.csv`, `1_3_eda_breakdown.csv`, `results/figures/1_1_load_timeseries_anomalies.png`, `1_3_diurnal_weekly_profile.png`).
  2. Cách chia dữ liệu tuần tự 209/26/37/14 tuần và quy tắc 72 giờ (`results/tables/1_4_split_sizes.csv`, không mở nhãn `test_a`/`test_b`).
  3. Kết quả ban đầu hồi quy tuyến tính GD/SGD/Mini-batch/Momentum (`results/tables/4_2_gd_vs_closed_form.csv`, `results/figures/4_2_gd_momentum_loss.png`) và PLA/Pocket (`results/tables/4_1_pla_pocket_epoch_error.csv`, `results/figures/4_1_pla_pocket_epoch_error.png`).
  4. Kế hoạch thực hiện phần còn lại đến hạn nộp hồ sơ cuối (25/12/2026, bảo vệ 30/12/2026) và kiểm soát 3 rủi ro chính.
- Mọi con số đều trích trực tiếp từ tệp trong `results/`; đã gửi Phi rà soát để chốt trạng thái `done` (gỡ phụ thuộc cho T009).
- Tự kiểm hiểu (model hỏi): không có (task biên soạn/ghép báo cáo, không có hàm mã nguồn do AI viết).

## Ghi chú AI đã dùng
Đã ghi 2 dòng vào `docs/ai_usage_log.md` cho Huấn ở T008: loại `B` (hỗ trợ ghép, rà định dạng Word/bảng biểu và chính tả) và loại `D` (đối chiếu số liệu từ `results/`). Nội dung từng khối do từng thành viên tự viết.
