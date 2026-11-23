# TÀI LIỆU CHUẨN BỊ THUYẾT TRÌNH VÀ BỘ CÂU HỎI VẤN ĐÁP Q&A (BẢO VỆ 50% ĐIỂM)
## Đề tài: Khắc Phục Thách Thức Bóng Đổ Trong Phát Hiện Vạch Kẻ Đường Giao Thông
### Môn học: Xử Lý Ảnh và Thị Giác Máy Tính (121036) - ĐH Giao Thông Vận Tải TP.HCM

---

## PHẦN 1: BỐ CỤC SLIDE THUYẾT TRÌNH CHUẨN (10 - 12 SLIDES)

* **Slide 1: Trang tiêu đề**
  - Tên đề tài, Tên thành viên nhóm, Giảng viên hướng dẫn, Logo Trường ĐH Giao thông Vận tải TP.HCM.
* **Slide 2: Động lực thực tế & Thách thức C**
  - Vạch kẻ đường trong ADAS/xe tự hành.
  - Vấn đề tại TP.HCM: Nắng gắt + bóng cây rậm rạp + cầu vượt tạo bóng đổ tương phản cực cao.
* **Slide 3: Vì sao Baseline thất bại? (Cơ chế toán học)**
  - Hình minh họa: Viền bóng có gradient $|\nabla I| \approx 180 > 80$ của vạch sơn.
  - Canny bắt nhầm bóng $\to$ Hough Transform sinh ra hàng loạt đường xiên giả.
* **Slide 4: Dữ liệu thực nghiệm & Tiêu chí phân tầng (Mục 4)**
  - Bảng 3 tầng: Tier 1 (Nhẹ), Tier 2 (Trung bình), Tier 3 (Nặng).
  - Giải thích vì sao không dùng 1 con số trung bình mà phải dùng đường cong phân tầng.
* **Slide 5: Cơ sở lý thuyết của Giải pháp Đề xuất P (Mục 5)**
  - Mô hình quang học: $I(x,y) = R(x,y) \cdot L(x,y)$.
  - Phân tách $R$ và $L$ trong không gian màu $CIE\ Lab$ + CLAHE.
  - Tiên nghiệm hình học: Vạch đường là dải hẹp dọc $\to$ Lọc White Top-Hat định hướng $3 \times 21$.
* **Slide 6: Kiến trúc Pipeline hoàn chỉnh**
  - Sơ đồ khối: Input $\to Lab$ CLAHE $\to$ Division Norm $\to$ Directional Top-Hat $\to$ Adaptive Threshold $\to$ RANSAC Line Fit.
* **Slide 7: Thí nghiệm E1 - Chứng cứ thách thức**
  - Bảng số liệu Baseline tụt dốc từ Tier 1 (0.82) sang Tier 3 (0.24).
  - 3 ảnh thực tế minh họa Canny bắt viền bóng.
* **Slide 8: Thí nghiệm E2 - Khảo sát tham số & Ảnh trung gian**
  - Ảnh trung gian qua từng bước.
  - Đồ thị khảo sát kích thước SE Top-Hat (3x11, 3x21, 3x35) và CLAHE clipLimit (1.0, 2.5, 5.0).
* **Slide 9: Thí nghiệm E3 - Ablation Study (Tính 'chịu lực')**
  - Bảng so sánh khi bật/tắt module Chuẩn hóa chiếu sáng.
  - Khẳng định: Tắt module này thì F1 tại Tier 3 tụt về 0.31 $\to$ module trực tiếp giải quyết $C$.
* **Slide 10: Thí nghiệm E4 - Đo điểm gãy & Đối chiếu lý thuyết**
  - Đường cong suy giảm hiệu năng khi $L_{shadow}$ giảm dần.
  - Điểm gãy quan sát ($L \le 0.08$) khớp chính xác với dự đoán lý thuyết ($L \le 0.10$).
* **Slide 11: Đóng góp & Giới hạn**
  - Đóng góp: Pipeline truyền thống nhẹ, chạy thời gian thực, không cần GPU, kháng bóng đổ tốt.
  - Giới hạn: Khi đường ướt mưa (phản xạ gương) hoặc bóng quá tối vượt quá dải động 8-bit.
* **Slide 12: Lời cảm ơn & Q&A**

---

## PHẦN 2: BỘ CÂU HỎI VẤN ĐÁP Q&A THƯỜNG GẶP CỦA HỘI ĐỒNG (VÀ CÁCH TRẢ LỜI ĐẠT ĐIỂM TỐI ĐA)

### ❓ Câu 1: Tại sao nhóm không dùng mô hình Deep Learning (như YOLO, LaneNet, U-Net) cho nhanh và hiện đại?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, theo đúng tinh thần và yêu cầu của đề cương môn học, bài tập lớn nhằm đo lường mức độ thấu hiểu các nguyên lý thị giác máy tính gốc chứ không phải kỹ năng gọi mô hình dựng sẵn. Thứ hai, trong các bài toán xe tự hành thực tế nhúng trên vi điều khiển ô tô (Automotive ECU), các thuật toán xử lý ảnh truyền thống có độ trễ cực thấp (vài mili-giây), không đòi hỏi phần cứng GPU đắt tiền và đặc biệt là có tính giải thích được (explainability) cao về mặt quang học và hình học, giúp đảm bảo tiêu chuẩn an toàn chức năng ISO 26262."

### ❓ Câu 2: Tại sao Canny lại thất bại ở ranh giới bóng đổ?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, Canny là toán tử phát hiện biên đẳng hướng dựa trên độ lớn gradient bậc nhất $|\nabla I| = \sqrt{I_x^2 + I_y^2}$. Canny không có sự hiểu biết ngữ nghĩa về vật thể. Giữa vùng nhựa đường ngoài nắng gắt (độ sáng pixel $\sim 240$) và vùng bóng râm tối (độ sáng $\sim 60$), bước nhảy độ sáng tạo ra gradient $\Delta I \approx 180$. Trong khi đó, vạch sơn trắng nằm trong bóng tối chỉ có độ sáng $\sim 130$ so với nền bóng $\sim 60$ (độ chênh $\approx 70$). Vì $180 > 70$, thuật toán Canny sẽ ưu tiên bắt mép viền bóng râm trước cả vạch sơn thật, dẫn đến việc Biến đổi Hough bị sai lệch hoàn toàn."

### ❓ Câu 3: Vì sao nhóm lại dùng toán tử White Top-Hat mà không dùng các bộ lọc làm mịn hay phân ngưỡng Otsu toàn cục?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, phân ngưỡng Otsu toàn cục tìm ngưỡng tối ưu trên toàn bộ lược đồ màu (Histogram). Khi ảnh bị bóng đổ, histogram xuất hiện phân bố đa đỉnh (multi-modal) do hai vùng nắng và râm có độ sáng trung bình lệch nhau rất xa, khiến Otsu toàn cục cắt bỏ hoàn toàn vùng bóng tối.
  > Trong khi đó, White Top-Hat ($TopHat(f) = f - (f \circ b)$) với phần tử cấu trúc chữ nhật dọc $3 \times 21$ hoạt động như một bộ lọc không gian phi tuyến thông cao (high-pass filter). Phép mở $(f \circ b)$ sẽ xóa sạch các vệt sáng hẹp dọc (chính là vạch làn) và giữ lại toàn bộ nền sáng/tối biến thiên diện rộng. Khi lấy ảnh gốc trừ đi ảnh mở, toàn bộ mảng bóng lớn bị triệt tiêu, chỉ còn lại các dải vạch sơn nổi bật."

### ❓ Câu 4: Giải thích công thức chuẩn hóa chiếu sáng dựa trên mô hình Retinex?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, theo lý thuyết phản xạ Retinex, cường độ sáng tại mỗi pixel là tích của hai thành phần: $I(x,y) = R(x,y) \cdot L(x,y)$.
  > - $R(x,y)$ là hệ số phản xạ bề mặt vật liệu: vạch sơn trắng có $R \approx 0.9$, nhựa đường có $R \approx 0.25$, không đổi dù có bóng râm hay nắng gắt.
  > - $L(x,y)$ là hàm độ rọi chiếu sáng, thay đổi đột ngột tại mép bóng.
  > Để tìm lại $R(x,y)$, nhóm ước lượng trường chiếu sáng nền $L_{bg}$ bằng phép đóng hình thái học kích thước lớn $41 \times 41$ (hoặc lọc Gauss sâu), sau đó thực hiện phép chia: $I_{norm} = \frac{I}{L_{bg} + \epsilon}$. Phép chia này triệt tiêu bước nhảy của $L$, đưa độ sáng nền của cả vùng nắng và vùng bóng về một mức chuẩn tương đồng."

### ❓ Câu 5: RANSAC trong pipeline của nhóm làm nhiệm vụ gì so với Hough Transform?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, Biến đổi Hough là kỹ thuật tích lũy bỏ phiếu trên không gian tham số $(\rho, \theta)$. Nó gom mọi đoạn thẳng cục bộ có cùng hướng, do đó rất dễ bị ô nhiễm bởi các viền bóng cây thẳng hàng ngẫu nhiên.
  > Ngược lại, RANSAC là thuật toán ước lượng tham số vững chắc (robust estimator). RANSAC liên tục lấy mẫu ngẫu nhiên tối thiểu (2 điểm), lập mô hình phương trình đường thẳng $x = m \cdot y + c$, và kiểm tra số lượng điểm đồng thuận (inliers). Ngay cả khi dữ liệu chứa tới $60\% - 70\%$ điểm nhiễu ngoại lai (outliers) do lá cây rải rác sau bước phân đoạn, RANSAC vẫn tìm ra đúng trục chính của làn đường."

### ❓ Câu 6: Dữ liệu thực tế của nhóm được thu thập và phân tầng định lượng như thế nào?
* **Trả lời chuẩn:**
  > "Thưa Thầy/Cô, theo đúng Mục 4 của Đề cương, dữ liệu của nhóm có nguồn gốc rõ ràng:
  > 1. Nhóm ghi hình thực tế bằng camera hành trình góc nhìn thẳng tại các cung đường TP.HCM vào khung giờ trưa (11h-13h) nhiều bóng râm (như gầm cầu vượt Hàng Xanh / Xa Lộ Hà Nội và các trục đường có hàng cây rậm rạp).
  > 2. Để tránh việc phân tầng cảm tính bằng mắt, nhóm đã xây dựng thuật toán đo lường định lượng trên kênh Luminance ($L^*$ trong không gian $Lab$): tính độ lệch chuẩn độ sáng $\sigma_L$ và tỉ lệ tương phản nắng/râm $P_{90} / P_{10}$.
  > 3. Từ đó, ảnh được tự động phân vào 3 tầng: Tier 1 (Ánh sáng đều, $\sigma_L < 25$), Tier 2 (Bóng cây loang lổ, $25 \le \sigma_L < 45$), và Tier 3 (Bóng dầm cầu cực tối, $\sigma_L \ge 45$).
  > 4. Nhãn Ground Truth được nhóm tự xây dựng công cụ gán nhãn 4 điểm mút tâm làn đường, đảm bảo tính khách quan và kiểm chứng độc lập."
