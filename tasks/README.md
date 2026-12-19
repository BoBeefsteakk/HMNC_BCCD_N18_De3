# Task của nhóm

1. Task do Phi tạo (`python scripts\tasks.py new ...`); người làm không tự tạo hay đổi nội dung giao việc.
2. Tìm task có `owner` là bạn và `status: todo`, ưu tiên theo hạn (`due`).
3. Chỉ sửa các file ghi ở dòng `files:` của task; thông số lấy từ `src/config.py`.
4. Người làm chỉ đổi `status` (todo → doing → review) và điền mục "Kết quả"; Phi đặt `done` sau khi merge.
5. Commit theo mẫu `T003 feat(b3): ...`; dùng AI thì thêm một dòng vào `docs/ai_usage_log.md`.
6. Kiểm tra: `python scripts\tasks.py check`. Bảng dưới do `python scripts\tasks.py readme` sinh, không sửa tay.


## P1

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T001 | phi | done | 20/11/2026 | B1.4 | [Nạp dữ liệu phụ tải và chia tuần](T001-phi-nap-du-lieu-phu-tai-va-chia-tuan.md) |
| T004 | huan | done | 21/11/2026 | B1.2 | [Từ điển dữ liệu](T004-huan-tu-dien-du-lieu.md) |
| T002 | phi | done | 22/11/2026 | B1.4,R2 | [Căn dự báo CND với phụ tải thực](T002-phi-can-du-bao-cnd-voi-phu-tai-thuc.md) |

## P2

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T003 | huan | done | 25/11/2026 | B3.1,B3.2 | [Tự cài đặt GD, SGD, mini-batch, momentum và nghiệm đóng ridge](T003-huan-tu-cai-dat-gd-sgd-mini-batch-va-nghiem-d.md) |
| T006 | viet | done | 25/11/2026 | B4.1 | [Tự cài đặt PLA và Pocket](T006-viet-tu-cai-dat-pla-va-pocket.md) |
| T005 | huan | done | 26/11/2026 | B1.1,B1.3 | [Bài toán nghiệp vụ và EDA](T005-huan-bai-toan-nghiep-vu-va-eda.md) |
| T011 | viet | done | 26/11/2026 | B4.3 | [Hình lỗi theo epoch của PLA và Pocket](T011-viet-hinh-loi-theo-epoch-cua-pla-va-pocket.md) |
| T007 | viet | done | 27/11/2026 | B6.1,B6.3 | [Tự cài đặt Fisher score và PCA](T007-viet-tu-cai-dat-fisher-score-va-pca.md) |
| T008 | huan | done | 16/12/2026 | TĐ | [Báo cáo tiến độ 2–3 trang](T008-huan-bao-cao-tien-do-2-3-trang.md) |

## P3

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T018 | viet | done | 05/12/2026 | B6.1,B6.2 | [Xếp hạng Fisher và đặc trưng mới](T018-viet-xep-hang-fisher-va-dac-trung-moi.md) |
| T012 | phi | done | 07/12/2026 | B5.1,B5.2 | [Tự cài đặt MLP và kiểm tra gradient](T012-phi-tu-cai-dat-mlp-va-kiem-tra-gradient.md) |
| T014 | phi | done | 09/12/2026 | B7.2 | [Tính tay mạng 2-2-1](T014-phi-tinh-tay-mang-2-2-1.md) |
| T019 | viet | done | 09/12/2026 | B4.2,B4.3 | [Kiểm khả tách và bất biến theo eta](T019-viet-kiem-kha-tach-va-bat-bien-theo-eta.md) |
| T016 | huan | done | 10/12/2026 | B3.3,B2.1 | [Thí nghiệm tốc độ học và z-score](T016-huan-thi-nghiem-toc-do-hoc-va-z-score.md) |
| T017 | huan | done | 10/12/2026 | B7.1 | [Tính tay một bước GD logistic](T017-huan-tinh-tay-mot-buoc-gd-logistic.md) |
| T024 | phi | done | 10/12/2026 | B1.4 | [Viết mục 1.5 Tiền xử lý và chia dữ liệu](T024-phi-viet-muc-1-5-tien-xu-ly-va-chia-du-lieu.md) |
| T013 | phi | done | 12/12/2026 | B5.3,B5.4,B5.5 | [Thí nghiệm MLP và đối chứng thư viện](T013-phi-thi-nghiem-mlp-va-doi-chung-thu-vien.md) |
| T015 | phi | done | 12/12/2026 | R1 | [Giao thức dự báo không rò rỉ](T015-phi-giao-thuc-du-bao-khong-ro-ri.md) |
| T020 | viet | done | 16/12/2026 | B6.3,B6.4 | [PCA, LDA và chọn đặc trưng](T020-viet-pca-lda-va-chon-dac-trung.md) |
| T021 | viet | done | 16/12/2026 | R4 | [PCA đường ngày và LDA loại ngày](T021-viet-pca-duong-ngay-va-lda-loai-ngay.md) |
| T022 | viet | done | 16/12/2026 | B7.1,B7.3 | [Tính tay PLA, PCA và LDA](T022-viet-tinh-tay-pla-pca-va-lda.md) |
| T023 | viet | done | 16/12/2026 | B2.1,B2.2 | [Lý thuyết và suy dẫn LDA](T023-viet-ly-thuyet-va-suy-dan-lda.md) |
| T025 | phi | done | 16/12/2026 | B2.1 | [Viết mục 2.3 MLP, hàm kích hoạt và lan truyền ngược](T025-phi-viet-muc-2-3-mlp-ham-kich-hoat-va-lan-tr.md) |
| T026 | phi | done | 17/12/2026 | B2.1 | [Viết mục 2.5 Các chỉ số đánh giá](T026-phi-viet-muc-2-5-cac-chi-so-danh-gia.md) |

## P4

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T027 | phi | doing | 17/12/2026 | B4.4 | [So sánh perceptron với tuyến tính và MLP](T027-phi-so-sanh-perceptron-voi-tuyen-tinh-va-mlp.md) |
| T029 | huan | review | 17/12/2026 | R2 | [So sánh với CND và mô hình cơ sở, viết mục 6.3](T029-huan-so-sanh-voi-cnd-va-mo-hinh-co-so-viet-mu.md) |
| T033 | huan | review | 17/12/2026 | B6.4 | [Viết Chương 3 Đặc trưng và giảm chiều](T033-huan-viet-chuong-3-dac-trung-va-giam-chieu.md) |
| T034 | huan | review | 17/12/2026 | B3.4 | [Viết mục 4.1–4.4 Hồi quy tuyến tính và GD](T034-huan-viet-muc-4-1-4-4-hoi-quy-tuyen-tinh-va-g.md) |
| T028 | phi | doing | 18/12/2026 | B6.5 | [Bảng so sánh các bộ đặc trưng](T028-phi-bang-so-sanh-cac-bo-dac-trung.md) |
| T030 | phi | doing | 18/12/2026 | R3 | [Phân tích sai số theo bối cảnh và thử thích nghi](T030-phi-phan-tich-sai-so-theo-boi-canh-va-thu-th.md) |
| T036 | phi | done | 18/12/2026 | B5.3 | [Viết Chương 5 Mạng neural nhiều lớp](T036-phi-viet-chuong-5-mang-neural-nhieu-lop.md) |
| T031 | phi | doing | 19/12/2026 | B9.1 | [Chạy tập kiểm tra một lần và bootstrap](T031-phi-chay-tap-kiem-tra-mot-lan-va-bootstrap.md) |
| T035 | viet | done | 19/12/2026 | B4.3 | [Viết mục 4.5–4.8 Perceptron](T035-viet-viet-muc-4-5-4-8-perceptron.md) |
| T032 | phi | doing | 20/12/2026 | B9.2 | [Phân tích lỗi, mục 6.6 và Kết luận](T032-phi-phan-tich-loi-muc-6-6-va-ket-luan.md) |
| T037 | phi | todo | 20/12/2026 | R1 | [Viết mục 6.1, 6.2, 6.4 của Chương 6](T037-phi-viet-muc-6-1-6-2-6-4-cua-chuong-6.md) |

## P5

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T009 | huan | review | 19/12/2026 | B10.1 | [Bảng truy vết (Phụ lục D) và kiểm cấu trúc báo cáo](T009-huan-bang-truy-vet-phu-luc-d-va-kiem-cau-truc.md) |
| T010 | huan | todo | 20/12/2026 | HS | [Ghép hồ sơ cuối](T010-huan-ghep-ho-so-cuoi.md) |
| T038 | phi | todo | 24/12/2026 | HS | [Slide vấn đáp tối đa 15 trang](T038-phi-slide-van-dap-toi-da-15-trang.md) |
