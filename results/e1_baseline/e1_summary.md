# Kết quả Thí nghiệm E1 - Chứng minh Baseline ngừng hoạt động

| Tầng đánh giá (Tier) | F1-Score | Precision | Recall | FPR (Báo giả) | Sai số góc (độ) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **tier1_mild** | 0.613 | 0.472 | 0.875 | 0.0125 | 0.03° |
| **tier2_moderate** | 0.595 | 0.451 | 0.875 | 0.0137 | 0.03° |
| **tier3_severe** | 0.175 | 0.334 | 0.124 | 0.0028 | 31.61° |

### Nhận xét cơ chế thất bại:
- Tại Tier 1 (Ánh sáng đều), Baseline đạt kết quả chấp nhận được.
- Tại Tier 2 và Tier 3, Canny bắt mạnh các cạnh bóng đổ rậm rạp làm FPR tăng vọt và sai số góc vượt 30-50 độ.
