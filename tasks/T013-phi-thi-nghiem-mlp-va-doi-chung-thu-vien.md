---
id: T013
title: Thí nghiệm MLP và đối chứng thư viện
phase: P3
checklist: B5.3,B5.4,B5.5
owner: phi
status: todo
due: 12/12/2026
files: src/mlp.py,src/config.py,tests/test_mlp_phi.py,docs/decisions/,run_all.py,results/tables,results/figures,docs/trace_phi.md
depends: T012
---
# T013 — Thí nghiệm MLP và đối chứng thư viện

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Thí nghiệm kiến trúc, khởi tạo, bộ tối ưu, chính quy hóa của MLP trên train/val và đối chứng `MLPRegressor`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/PHI.md`, `docs/CONVENTIONS.md`, `src/config.py`, `docs/CHECKLIST.md` (dòng B5.3,B5.4,B5.5)
- Kết quả T012.

## Không được làm
- AI được viết mã, nhưng bạn phải giải thích được từng dòng, qua "Tự kiểm hiểu" (TEAM.md mục 8) và ghi `docs/ai_usage_log.md`.
- AI không viết đoạn báo cáo (đề mục 7).
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thêm vào `config.py` thì ghi quyết định vào `docs/decisions/`.
- Không đọc nhãn tập kiểm tra; chọn siêu tham số chỉ trên train/val.

## Xong khi
- Bảng trên val: ≥ 3 cấu hình rộng/sâu, khởi tạo 0 so với Xavier/He, ≥ 2 hàm kích hoạt.
- Hình đường cong train–val cho SGD mini-batch và momentum; có L2 và dừng sớm.
- Bảng đối chứng `MLPRegressor` cùng kiến trúc và siêu tham số.
- `python run_all.py --only mlp` chạy được.
- Mỗi hình/bảng có một dòng trong `docs/trace_phi.md`.
- `python -m pytest` không có test đỏ.

## Tôi giải thích được
- ☐ Tôi tự giải thích được từng dòng mã và từng con số trong task này (người làm tự tick).

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
Tự kiểm hiểu (model hỏi): (mỗi hàm AI viết một dòng: `<hàm> | qua | <ngày>`; không có hàm AI viết thì ghi "không có")

## Ghi chú AI đã dùng
Nếu dùng AI: ghi vào `docs/ai_usage_log.md` mỗi loại việc một dòng, gộp mọi phiên của task (loại T/G/M/B/D/R, xem đầu file; việc M ghi tên hàm). Không dùng AI thì ghi "không".
