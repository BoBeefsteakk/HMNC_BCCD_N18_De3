"""Cấu hình trung tâm (Đề 3 – dự báo phụ tải điện Panama theo giờ cho tuần tới).

Mọi hằng số lấy từ đề bài đặt ở đây, kèm mục trích dẫn trong đề. Không rải số "ma thuật" ở nơi khác.
Đổi một hằng số ở đây = đổi quyết định của nhóm → ghi vào docs/decisions/.
"""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
RESULTS_DIR = ROOT / "results"
FIG_DIR = RESULTS_DIR / "figures"
TABLE_DIR = RESULTS_DIR / "tables"

# --- Mã nhóm và hạt giống (đề mục 2.1) ------------------------------------------------------------
# Mã nhóm G = 18 (cột "Nhóm" trên sheet đăng ký đề của lớp, xem ngày 17/11/2026) -> SEED = 2044.
# Biến môi trường BCCD_G chỉ để thử nghiệm; KHÔNG dùng cho kết quả báo cáo.
GROUP_ID: int | None = int(os.environ["BCCD_G"]) if os.environ.get("BCCD_G") else 18


def seed_for(group_id: int) -> int:
    """SEED = 2026 + G (đề mục 2.1; ví dụ nhóm 07 -> 2033)."""
    return 2026 + group_id


def get_seed() -> int:
    if GROUP_ID is None:
        raise RuntimeError("Chưa điền mã nhóm G: đặt biến môi trường BCCD_G hoặc sửa src/config.py (GROUP_ID).")
    return seed_for(GROUP_ID)


# --- Dữ liệu (đề mục 4.4b; dataset [8], CC BY 4.0) ------------------------------------------------
MENDELEY_URL = "https://data.mendeley.com/public-files/datasets/byx7sztj59/files/{file_id}/file_downloaded"
DATA_FILES = {
    "continuous": {
        "remote_name": "continuous dataset.csv",
        "local_name": "continuous.csv",
        "file_id": "94ef3285-7ce4-43e2-9fd3-9cb3f592b89c",
        "size": 10524179,
        "sha256": "ef52f68fc8989d02ff2f2565134014eaf9707318a8389d4022cd38d44656fbce",
    },
    "forecast": {
        "remote_name": "weekly pre-dispatch forecast.csv",
        "local_name": "forecast_cnd.csv",
        "file_id": "1339c5ea-adbc-4c6e-8e64-c64c1ba20d54",
        "size": 929119,
        "sha256": "002a40a01b7d7209ae791bb85d7ad2f9c9b5a49754e30e09258e56805b805dac",
    },
    "metadata_pdf": {  # tùy chọn: mô tả cột và 14 cặp tuần huấn luyện/kiểm tra của tác giả
        "remote_name": "Columns' metadata and train-test splits details.pdf",
        "local_name": "columns_metadata.pdf",
        "file_id": "6952a984-f474-437f-8640-67d773caea93",
        "size": 2493045,
        "sha256": "72ff24ce15096b51b86985f1abd9b78e6bacbf4211d1638de308c2c4a66281ae",
    },
}

TARGET_COL = "nat_demand"  # phụ tải toàn quốc theo giờ (MWh)
TIME_COL = "datetime"
WEATHER_COLS = [  # 4 biến x 3 thành phố = 12 biến thời tiết (đề mục 4.4d, B6)
    f"{v}_{c}" for c in ("toc", "san", "dav") for v in ("T2M", "QV2M", "TQL", "W2M")
]
CALENDAR_COLS = ["Holiday_ID", "holiday", "school"]

# --- Chia dữ liệu theo tuần Thứ Bảy -> Thứ Sáu (đề mục 4.4d, B1.4) -------------------------------
SPLITS = {
    "train": ("2015-01-03", "2019-01-04"),
    "val": ("2019-01-05", "2019-07-05"),
    "test_a": ("2019-07-06", "2020-03-20"),  # trước phong tỏa
    "test_b": ("2020-03-21", "2020-06-26"),  # trong phong tỏa (bắt đầu 25/03/2020 theo [7])
}
EXPECTED_WEEKS = {"train": 209, "val": 26, "test_a": 37, "test_b": 14}

HOURS_PER_WEEK = 168
PEAK_QUANTILE = 0.90  # bài toán phụ "giờ cao điểm cần cảnh báo": y=+1 nếu tải > phân vị 90% của TẬP HUẤN LUYỆN
BASELINE_LAG_HOURS = 336  # mô hình cơ sở: phụ tải cùng giờ cách đây 2 tuần

# --- Quyết định của nhóm (docs/decisions/, 17/11/2026) ---------------------------------------------
N_RUN_SEEDS = 5  # B4.3 (>= 5 hạt giống): SEED, SEED+1, ..., SEED+4 (xem get_run_seeds)
PERCEPTRON_MAX_EPOCHS = 50  # B4.3: số epoch tối đa của PLA/Pocket trong thí nghiệm (như slide Chương 2, hình 50 epoch)
PLA_ETAS: tuple[float, ...] = (0.01, 0.3, 1.0, 7.0)  # B4.3: các tốc độ học η để kiểm bất biến theo η khi w̃(0) = 0 (bảng 4_3); có η = 1 làm mốc
B5_MOMENTUM_BETA = 0.9  # B5.4: hệ số quán tính của MLP.fit(optimizer="momentum") (tạm; chốt khi làm T013, ghi docs/decisions)
GRAD_CHECK_TOL = 1e-6  # B5.2: ngưỡng sai số tương đối của kiểm gradient (đề)
GRAD_CHECK_N, GRAD_CHECK_D = 8, 3  # B5.2: số mẫu và số đặc trưng của dữ liệu ngẫu nhiên dùng kiểm gradient
GRAD_CHECK_CONFIGS = (  # B5.2: (các tầng ẩn, hàm kích hoạt, khởi tạo, l2); có cấu hình >= 2 tầng ẩn và có l2 > 0
    ((5,), "tanh", "xavier", 0.0),
    ((5, 4), "tanh", "xavier", 0.0),
    ((6, 4), "relu", "he", 0.0),
    ((4,), "sigmoid", "xavier", 0.0),
    ((5, 4), "tanh", "xavier", 0.3),
)
BOOTSTRAP_ITERS = 2000  # B9.1 (>= 1.000 lần); lấy lại mẫu THEO TUẦN vì các giờ liền nhau tương quan
BOOTSTRAP_CI = 0.95  # khoảng tin cậy kiểu phân vị (2,5% và 97,5%)
TREF_QUANTILES = (0.10, 0.25, 0.50, 0.75, 0.90)  # lưới Tref cho CDH: phân vị của T trung bình 3 thành phố trên TRAIN
FEATURE_LAGS_HOURS = (336, 504, 672)  # trễ phụ tải và cửa sổ trượt: cùng giờ của tuần 2, 3, 4 trước (đều >= 240 giờ)
# Khởi động (18/11/2026): trễ xa nhất cần ngần ấy tuần lịch sử, nên các tuần đầu của train chỉ làm lịch sử, không huấn luyện.
WARMUP_WEEKS = -(-max(FEATURE_LAGS_HOURS) // HOURS_PER_WEEK)  # = 4, làm tròn lên


def get_run_seeds() -> list[int]:
    """N_RUN_SEEDS hạt giống liên tiếp bắt đầu từ SEED (nhóm 18: 2044..2048), cho thí nghiệm lặp (B4.3)."""
    base = get_seed()
    return [base + i for i in range(N_RUN_SEEDS)]

# --- Phát hiện khi làm T001 (18/11/2026) ----------------------------------------------------------
# continuous.csv có 48.048 dòng = 286 tuần x 168 giờ đúng từng giờ, nhưng dòng đầu là 2015-01-03 01:00 và dòng
# cuối là 2020-06-27 00:00 -> nhãn thời gian là GIỜ KẾT THÚC. Lùi 1 giờ để về giờ bắt đầu thì mọi tuần tròn
# Thứ Bảy 00:00 -> Thứ Sáu 23:00 và khớp 209/26/37/14. T002 vẫn phải đối chiếu với tệp dự báo CND.
TIMESTAMP_SHIFT_HOURS = -1
LOW_LOAD_FRACTION = 0.5  # giờ phụ tải thấp bất thường: < 50% trung vị (CONVENTIONS mục 4)

# --- T002 (18/11/2026): căn dự báo CND với phụ tải thực -------------------------------------------------
# Tệp CND dùng định dạng ngày M/D/YYYY (vd "1/2/2016 0:00" = Thứ Bảy 02/01/2016). Dịch nhãn CND để khớp nhãn giờ bắt đầu
# của phụ tải (đã lùi TIMESTAMP_SHIFT_HOURS): thử CND_SHIFT_CANDIDATES trên tập KIỂM ĐỊNH, chọn theo MAPE nhỏ nhất.
# Kết quả (T002): -1 giờ, tức nhãn CND trùng nhãn gốc (giờ kết thúc) của tệp phụ tải.
CND_TIME_FORMAT = "%m/%d/%Y %H:%M"
CND_SHIFT_CANDIDATES = (-1, 0, 1)
CND_SHIFT_HOURS = -1

# --- B3: Hồi quy tuyến tính và tối ưu hóa (B3.1–B3.4) --------------------------------------------
B3_LAMBDA: float = 0.1          # Hệ số chính quy hóa L2 (Ridge)
B3_ETA: float = 0.05            # Tốc độ học (learning rate) chung cho GD, SGD, mini-batch và Momentum GD
B3_N_ITER: int = 500            # Số lần cập nhật (bước lặp) so sánh trên cùng trục
B3_MOMENTUM_BETA: float = 0.85  # Hệ số quán tính Polyak momentum
B3_LR_SWEEP_ETAS_ZSCORE: tuple[float, ...] = (1e-3, 1e-2, 1e-1, 0.42, 1.0)  # B3.3: lưới η có z-score; 0,42 gần 2/λmax = 0,4277 (vùng dao động), 1,0 phân kỳ
B3_LR_SWEEP_ETAS_RAW: tuple[float, ...] = (1e-6, 1e-5, 1e-4, 8.5e-4, 1e-3)  # B3.3: lưới η không z-score; 8,5e-4 gần 2/λmax = 8,61e-4, 1e-3 phân kỳ
B3_BATCH_SIZE: int = 256        # Kích thước lô cho Mini-batch GD (B3.1)
B3_LOSS_TOL: float = 10.0       # Ngưỡng sai lệch mất mát huấn luyện so với nghiệm đóng J(w*) + tol (B3.2)

# --- R1 (T015): thí nghiệm rò rỉ -------------------------------------------------------------------------
LEAK_LAGS_HOURS: tuple[int, ...] = (24, 168)  # trễ VI PHẠM quy tắc 72 giờ (đề nêu L(h−24), L(h−168)); chỉ dùng để minh họa
MODEL_BASE_COLS: tuple[str, ...] = (*WEATHER_COLS, "holiday", "school")  # cột gốc đưa vào mô hình, thêm đặc trưng mới của B6.2 (bỏ Holiday_ID vì là mã loại)

# --- B5.3–B5.5 (T013): thí nghiệm MLP, mọi lựa chọn dựa trên tập kiểm định --------------------------------
B5_LR: float = 0.01            # tốc độ học chung của mọi thí nghiệm MLP (đích đã chuẩn hóa z-score)
B5_EPOCHS: int = 60            # số epoch tối đa
B5_BATCH_SIZE: int = 256       # kích thước lô
B5_PATIENCE: int = 10          # dừng sớm: số epoch liên tiếp MSE val không giảm thì dừng
B5_L2_GRID: tuple[float, ...] = (0.0, 1e-4, 1e-3, 1e-2)  # các hệ số L2 so sánh
B5_ARCH_CONFIGS = (            # B5.3: (các tầng ẩn, hàm kích hoạt, khởi tạo)
    ((32,), "tanh", "xavier"),
    ((64,), "tanh", "xavier"),
    ((64, 32), "tanh", "xavier"),
    ((64, 64, 32), "tanh", "xavier"),
    ((64, 32), "relu", "he"),
    ((64, 32), "sigmoid", "xavier"),
    ((64, 64, 32), "sigmoid", "xavier"),
    ((64, 32), "tanh", "zeros"),
)
B5_GRAD_FLOW_LAYERS: tuple[int, ...] = (64, 64, 64, 64)  # B5.3: mạng sâu để đo gradient theo tầng lúc khởi tạo

# --- B7.2 (đề cho sẵn): mạng 2-2-1, sigmoid, BCE ----------------------------------------------------------
B72_W1 = ((0.2, -0.3), (0.4, 0.1))
B72_B1 = (0.0, 0.0)
B72_W2 = (0.5, -0.6)
B72_B2: float = 0.0
B72_ETA: float = 0.5

# --- B6.3, B6.4 (T020): PCA, LDA, chọn đặc trưng (tạm chốt 14/12/2026) --------------------------------------
PCA_VAR_THRESHOLD: float = 0.90       # giữ số thành phần nhỏ nhất có phương sai tích lũy đạt ngưỡng này
LDA_SW_RIDGE: float = 1e-3            # đề B7.3: cộng LDA_SW_RIDGE·I vào S_W khi S_W suy biến
SELECT_CORR_MAX: float = 0.95         # lọc: trong cặp |r| lớn hơn mức này chỉ giữ một đặc trưng
SELECT_FILTER_K: int = 10             # lọc: số đặc trưng giữ lại
SELECT_LASSO_ALPHAS: tuple[float, ...] = (1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0)  # nhúng: lưới α của Lasso, chọn theo MAPE val (mở rộng thêm 10, 100 theo review của Phi)

# --- B6.5 (T028): so sánh bộ đặc trưng, cùng mô hình, cùng train/val (16/12/2026) --------------------------------
B65_MLP_CONFIG = ((64, 64, 32), "sigmoid", "xavier")  # cấu hình MLP có MAPE val nhỏ nhất ở bảng 5.4 (momentum, L2 = 0)
B65_LC_FRACTIONS: tuple[float, ...] = (0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0)  # đường cong học: phần tuần train gần val nhất

# --- B4.4 (T027): perceptron so với tuyến tính (B3) và MLP (B5), cùng val (17/12/2026) ---------------------------
B44_PLANE_FEATURES: tuple[str, str] = ("tai_tb_3_tre", "tai_tre_336")  # 2 đặc trưng Fisher lớn nhất (quyết định 11/12)
B44_GRID_POINTS: int = 200            # số điểm lưới mỗi trục khi vẽ vùng quyết định
B44_PLOT_POINTS: int = 1500           # số giờ val vẽ lên hình (chọn ngẫu nhiên theo hạt giống) cho đỡ rối

# --- R3 (T030): sai số theo bối cảnh, điểm đổi cấu trúc, thích nghi (17/12/2026) ----------------------------------
R3_WINDOW_WEEKS: tuple[int, ...] = (26, 52, 104, 156)  # cửa sổ trượt: học lại chỉ trên N tuần train gần val nhất
R3_HALF_LIFE_WEEKS: tuple[int, ...] = (13, 26, 52, 104)  # trọng số mẫu gần: trọng số giảm một nửa sau mỗi N tuần
R3_MIN_SEGMENT_WEEKS: int = 26        # điểm đổi cấu trúc: mỗi đoạn hai bên có ít nhất ngần này tuần

# --- B9.1 (T031): tập kiểm tra, chốt mô hình TRƯỚC khi mở (18/12/2026) ------------------------------------------
# Mọi mô hình học trên train (bỏ tuần khởi động), không học lại theo val/test. Hai biến thể thích nghi của R3
# chọn theo MAPE val ở bảng 6_6 (17/12/2026), trước khi mở tập kiểm tra.
B91_WINDOW_WEEKS: int = 52     # ridge cửa sổ trượt: 52 tuần train cuối (MAPE val 4,28 %)
B91_HALF_LIFE_WEEKS: int = 13  # ridge trọng số mẫu gần: chu kỳ bán rã 13 tuần (MAPE val 4,33 %)
B91_TEST_SPLITS: tuple[str, ...] = ("test_a", "test_b")  # hai giai đoạn của tập kiểm tra (37 và 14 tuần)
B91_MAIN_MODEL: str = "mlp_momentum"  # mô hình chính để phân tích lỗi (6.6): MAPE val nhỏ nhất ở bảng 9_1 val, chọn trước khi mở test
B92_PAIRS = (("mlp_momentum", "du_bao_cnd"), ("mlp_momentum", "ridge_29_dac_trung"))  # kiểm định ghép cặp (điểm khuyến khích B9.1)
B66_PLOT_MODELS = {"du_bao_cnd": "CND", "ridge_29_dac_trung": "Ridge (29 ĐT)", "mlp_momentum": "MLP momentum"}  # Hình 6.1
B66_TOP_HOURS: int = 20                # 6.6: số giờ sai lớn nhất liệt kê (đề yêu cầu >= 10)
B66_TOP_WEEKS: int = 10                # 6.6: số tuần MAPE lớn nhất liệt kê
B66_MIDDAY_HOURS: tuple[int, int] = (11, 14)  # khung giờ trưa có MAPE val cao ở R3 (bảng 6_4), dùng làm một đặc điểm cần kiểm
