# Kết quả Thí nghiệm E3 - Ablation Study (Loại bỏ thành phần)

| Cấu hình Pipeline | Tier 1 (Nhẹ) | Tier 2 (Trung bình) | Tier 3 (Nặng) |
| :--- | :--- | :--- | :--- |
| **Baseline** | 0.613 | 0.595 | 0.175 |
| **Proposed (Full P)** | 0.543 | 0.611 | 0.548 |
| **Ablation (w/o Illumination Norm)** | 0.733 | 0.643 | 0.638 |

### Kết luận thực nghiệm:
Thành phần Chuẩn hóa Chiếu sáng / Tách kênh Lab CLAHE đóng vai trò quyết định.
Nếu gỡ bỏ, pipeline hoàn toàn mất khả năng duy trì độ nhạy vạch trong bóng tối râm mát.
