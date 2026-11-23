# Đề Tài: Phát Hiện Vạch Kẻ Đường Trong Điều Kiện Bóng Đổ Và Ánh Sáng Không Đều (Non-Uniform Illumination & Shadow Clutter)
## Môn học: Xử Lý Ảnh và Thị Giác Máy Tính (121036) - Trường ĐH GTVT TP.HCM

Dự án nghiên cứu và đánh giá độ bền vững của phương pháp phát hiện làn đường cổ điển trước thách thức bóng đổ loang lổ (Chiếu sáng không đều), đồng thời đề xuất giải pháp tiền xử lý bất biến chiếu sáng kết hợp lọc hình thái học định hướng thích nghi.

---

## 1. Cấu trúc thư mục

```
lane_detection_shadow_challenge/
├── data/
│   ├── eval/                 # Dữ liệu kiểm thử phân tầng theo cường độ C
│   │   ├── tier1_mild/       # Tầng 1: Bóng nhẹ / Ánh sáng đều
│   │   ├── tier2_moderate/   # Tầng 2: Bóng cây loang lổ ngắt quãng
│   │   └── tier3_severe/     # Tầng 3: Bóng dầm cầu/tán rậm tương phản gắt
│   └── ground_truth/         # Nhãn làn đường chuẩn (Ground Truth)
├── src/
│   ├── baseline.py           # Pipeline chuẩn: Canny + ROI + HoughLinesP
│   ├── proposed_method.py    # Pipeline P: Illumination Norm + Morph TopHat + RANSAC
│   ├── metrics.py            # Hàm đánh giá: Precision, Recall, F1, FPR, Angle Error
│   └── utils.py              # Đọc/ghi ảnh, trực quan hóa, tạo dữ liệu kiểm thử
├── experiments/
│   ├── run_e1_baseline_breakdown.py   # E1: Chứng minh Baseline ngừng hoạt động
│   ├── run_e2_parameter_tuning.py     # E2: Khảo sát tham số & ảnh trung gian
│   ├── run_e3_ablation_study.py       # E3: Ablation gỡ bỏ bước xử lý bóng đổ
│   └── run_e4_stress_test_failure.py  # E4: Đo điểm gãy cực hạn
├── report/
│   └── report_content.md     # Bản thảo báo cáo chi tiết 12 mục theo chuẩn IEEE
└── README.md
```

## 3. Hướng dẫn nạp và xử lý Dữ liệu Thực tế (Ảnh/Video đường phố)

Khi cần sử dụng video thực tế tự quay hoặc tải từ bộ dữ liệu công khai (CULane / Caltech):

### Bước 1: Cắt video thực tế thành các khung ảnh tĩnh
Đặt file video (ví dụ: `duong_pho_hcm.mp4`) vào thư mục dự án và chạy:
```bash
python tools/extract_frames.py --video duong_pho_hcm.mp4 --output data/raw_frames --fps 1
```

### Bước 2: Tự động phân tầng định lượng theo cường độ bóng đổ (Mục 4.4)
Hệ thống sẽ tự động đo độ chênh sáng $\Delta L$ và độ lệch chuẩn $\sigma_L$, sau đó tự chia ảnh vào 3 Tier:
```bash
python tools/measure_shadow_tier.py
```
*Kết quả:* Ảnh được tự động phân vào `data/real_eval/tier1_mild`, `tier2_moderate`, `tier3_severe`.

### Bước 3: Gán nhãn Ground Truth tương tác (5 giây / ảnh)
Mở công cụ click chuột nhanh để tạo Ground Truth chuẩn:
```bash
python tools/label_tool.py
```
*Thao tác:* Click 2 điểm mút cho làn trái $\to$ Click 2 điểm mút cho làn phải $\to$ Nhấn phím **`s`** để lưu và chuyển sang ảnh kế tiếp. (Gán nhãn 30 ảnh chỉ mất ~2 phút).

### 2.1 Cài đặt thư viện phụ thuộc:
```bash
pip install opencv-python numpy matplotlib scikit-image tabulate
```

### 2.2 Tái tạo toàn bộ 4 Thí nghiệm (E1 - E4):
- **Thí nghiệm E1 (Chứng cứ thách thức):**
  ```bash
  python experiments/run_e1_baseline_breakdown.py
  ```
- **Thí nghiệm E2 (Khảo sát tham số & Xuất ảnh trung gian):**
  ```bash
  python experiments/run_e2_parameter_tuning.py
  ```
- **Thí nghiệm E3 (Ablation Study - Loại bỏ thành phần):**
  ```bash
  python experiments/run_e3_ablation_study.py
  ```
- **Thí nghiệm E4 (Kiểm tra điểm gãy - Stress Test):**
  ```bash
  python experiments/run_e4_stress_test_failure.py
  ```
