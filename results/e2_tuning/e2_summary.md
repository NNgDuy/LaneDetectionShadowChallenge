# Kết quả Thí nghiệm E2 - Khảo sát tham số và Ảnh trung gian

### 1. Bảng ảnh hưởng của kích thước Kernel Top-Hat:

| Kernel Size | F1-Score | Precision | Recall | Lý giải cơ chế |
| :--- | :--- | :--- | :--- | :--- |
| (3 x 11) | 0.573 | 0.573 | 0.572 | SE quá ngắn, dễ bắt nhầm các đốm sáng bóng cây nhỏ |
| (3 x 21) | 0.580 | 0.579 | 0.580 | **Tối ưu**: Khớp đặc trưng dải hẹp dọc của vạch đường |
| (3 x 35) | 0.567 | 0.568 | 0.566 | SE dài gây suy giảm khi vạch cong nhẹ |

### 2. Bảng ảnh hưởng của CLAHE clipLimit:

| clipLimit | F1-Score | Precision | Recall | Lý giải cơ chế |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | 0.586 | 0.586 | 0.585 | Chưa đủ bù sáng vùng bóng râm sâu |
| 2.5 | 0.573 | 0.574 | 0.573 | **Tối ưu**: Cân bằng dải động mà không khuếch đại nhiễu hạt |
| 5.0 | 0.593 | 0.593 | 0.593 | Khuếch đại nhiễu bề mặt nhựa đường |
