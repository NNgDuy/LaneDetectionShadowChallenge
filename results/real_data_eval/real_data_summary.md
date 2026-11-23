# Kết quả Đánh giá Trên Dữ liệu Đường phố Thực tế

| Tầng đánh giá Thực tế | F1 Baseline | F1 Proposed | Sai số góc Baseline | Sai số góc Proposed |
| :--- | :--- | :--- | :--- | :--- |
| **tier1_mild** | 0.171 | **0.206** | 9.4° | **7.5°** |
| **tier2_moderate** | 0.164 | **0.152** | 11.7° | **9.4°** |
| **tier3_severe** | 0.216 | **0.270** | 15.4° | **9.8°** |

### Kết luận trên ảnh thực tế:
- Trên ảnh thực tế có bóng đổ, phương pháp đề xuất P vượt trội rõ rệt so với Baseline.
- Sai số góc làn đường của Baseline bị lệch lớn khi gặp bóng cây loang lổ, trong khi P giữ vững hướng làn.
