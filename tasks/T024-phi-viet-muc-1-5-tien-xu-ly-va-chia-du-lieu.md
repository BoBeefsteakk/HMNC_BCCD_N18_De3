---
id: T024
title: Viết mục 1.5 Tiền xử lý và chia dữ liệu
phase: P3
checklist: B1.4
owner: phi
status: done
due: 10/12/2026
files: docs/trace_phi.md,docs/ai_usage_log.md
depends: -
---
# T024 — Viết mục 1.5 Tiền xử lý và chia dữ liệu

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Phi tự viết mục 1.5 (~1 trang) của báo cáo, bằng lời của mình: tiền xử lý, chia tuần, bảng kích thước các tập và tỉ lệ cao điểm, quy tắc 72 giờ, nguyên tắc chạm tập kiểm tra một lần. Dàn ý: `docs/BAOCAO_DAN_Y.md` mục 1.5.

## Đầu vào cần đọc
- `docs/BAOCAO_DAN_Y.md` (mục 1.5, dòng 55), `docs/CONVENTIONS.md` (mục 1, 2, 5), `docs/CHECKLIST.md` (B1.4)
- `src/config.py` (`SPLITS`, `PEAK_QUANTILE`, `WARMUP_WEEKS`, `FEATURE_LAGS_HOURS`), `src/data_prep.py` (`split_weeks`, `peak_threshold`, `drop_warmup`, `low_load_hours`, `split_size_table`)
- `results/tables/1_4_split_sizes.csv`, `docs/trace_phi.md` (Bảng 1.4), `docs/decisions/README.md`
- Chương 1 của Huấn (thống nhất ký hiệu, đánh số bảng, giọng văn)

## Không được làm
- AI không viết đoạn văn của báo cáo; AI chỉ rà số liệu, định dạng, trích dẫn.
- Không điền tỉ lệ cao điểm test_a/test_b khi chưa chạy `--final`; viết rõ là chưa dùng.
- Không sửa file ngoài `files:`.

## Xong khi
- Mục 1.5 có đủ 6 ý theo dàn ý; số liệu khớp `1_4_split_sizes.csv` và `config.py`.
- Có chú thích nguồn bảng/hình và một dòng trong `docs/trace_phi.md`.
- Đánh số bảng khớp Chương 1 của Huấn (dàn ý ghi Bảng 1.3, tệp là `1_4_split_sizes.csv`: chốt một số duy nhất).
- Ghi `docs/ai_usage_log.md` nếu có dùng AI để rà.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
Mục 1.5 do Phi viết (bản `Muc_1_5_Tien_xu_ly_va_chia_du_lieu_khop_Huan-v2.docx`, ngoài git), khớp Chương 1 của Huấn (tham chiếu mục 1.1, 1.3, 1.4; Bảng 1.3 sau Bảng 1.2). Số liệu đã đối chiếu với `results/tables/1_4_split_sizes.csv` và dữ liệu thật: 209/26/37/14 tuần, 34.440 giờ học, ngưỡng 1.450,7472 MWh, tỷ lệ cao điểm train 10,0023% và val 17,5366%, 8 giờ tải thấp, hộp quy tắc 72 giờ (240 giờ). Hai ô test để "chưa dùng". Số trang chưa đo chính xác (khoảng 1,2k từ gồm bảng và hộp), Phi chấp nhận du di. Dòng truy vết Bảng 1.3 ở `docs/trace_phi.md`.
Tự kiểm hiểu (model hỏi): không có (task chỉ viết báo cáo, không có hàm)

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Claude Code rà số liệu và định dạng mục 1.5 (loại D), một dòng trong `docs/ai_usage_log.md`.
