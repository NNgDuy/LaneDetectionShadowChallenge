# Kết quả Đánh giá Trên Dữ liệu Đường phố Thực tế

| Tầng đánh giá Thực tế | F1 Baseline | F1 Proposed | Sai số góc Baseline | Sai số góc Proposed |
| :--- | :--- | :--- | :--- | :--- |
| **tier1_mild** | 0.171 | **0.207** | 9.4° | **7.4°** |
| **tier2_moderate** | 0.164 | **0.168** | 11.7° | **9.3°** |
| **tier3_severe** | 0.216 | **0.314** | 15.4° | **8.8°** |

### Kết luận trên ảnh thực tế:
- Trên ảnh thực tế có bóng đổ, phương pháp đề xuất P vượt trội rõ rệt so với Baseline.
- Sai số góc làn đường của Baseline bị lệch lớn khi gặp bóng cây loang lổ, trong khi P giữ vững hướng làn.
