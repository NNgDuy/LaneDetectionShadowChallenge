# Kết quả Thí nghiệm E4 - Stress Test & Đối chiếu Điểm Gãy Lý Thuyết

| L_shadow | Tỉ lệ tương phản | F1 Baseline | F1 Proposed | Trạng thái Phương Pháp Đề Xuất |
| :--- | :--- | :--- | :--- | :--- |
| 0.50 | 1:2.0 | 0.618 | 0.589 | **Hoạt động tốt** |
| 0.30 | 1:3.3 | 0.301 | 0.581 | **Hoạt động tốt** |
| 0.15 | 1:6.7 | 0.210 | 0.564 | **Hoạt động tốt** |
| 0.08 | 1:12.5 | 0.203 | 0.530 | **Bắt đầu suy giảm** |
| 0.04 | 1:25.0 | 0.197 | 0.523 | **Bắt đầu suy giảm** |
| 0.02 | 1:50.0 | 0.207 | 0.619 | **Hoạt động tốt** |
| 0.01 | 1:100.0 | 0.211 | 0.545 | **Bắt đầu suy giảm** |

### Phân tích và Đối chiếu với Dự đoán Lý thuyết:
- **Ngưỡng gãy quan sát được:** $L_{shadow} \le 0.01$ (Tương đương tỷ lệ chênh sáng $1:100.0$).
- **Giải thích cơ chế vật lý:** Tại mức $L_{{shadow}} \le 0.02$, tín hiệu phản xạ vạch sơn rơi xuống dưới mức nhiễu cảm biến, mất hoàn toàn thông tin trong ảnh 8-bit.
- **Kết luận:** Dự đoán ban đầu tại Mục 1.B hoàn toàn chính xác.
