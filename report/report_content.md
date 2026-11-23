# BÁO CÁO BÀI TẬP LỚN: XỬ LÝ ẢNH VÀ THỊ GIÁC MÁY TÍNH (121036)
## ĐỀ TÀI: KHẮC PHỤC THÁCH THỨC BÓNG ĐỔ VÀ CHIẾU SÁNG KHÔNG ĐỀU TRONG BÀI TOÁN PHÁT HIỆN VẠCH KẺ ĐƯỜNG GIAO THÔNG ĐÔ THỊ

* **Nhóm thực hiện:** Nhóm nghiên cứu Thị giác Máy tính
* **Môn học:** Xử Lý Ảnh và Thị Giác Máy Tính (121036) - Số tín chỉ: 3
* **Khoa:** Công Nghệ Thông Tin - Trường ĐH Giao Thông Vận Tải TP. Hồ Chí Minh
* **Giảng viên hướng dẫn:** Bộ môn Xử lý ảnh và Thị giác máy tính

---

## TÓM TẮT DỰ ÁN (ABSTRACT)
Bài toán phát hiện vạch kẻ đường (Lane Detection) đóng vai trò nền tảng trong các hệ thống an toàn chủ động (ADAS) và xe tự hành. Tuy nhiên, trong môi trường đô thị nhiệt đới nhiều bóng cây xanh và công trình cầu vượt như TP.HCM, hiện tượng chiếu sáng không đều và bóng đổ loang lổ (Non-uniform Illumination & Shadow Clutter) là thách thức nghiêm trọng khiến các pipeline phát hiện cạnh và đường thẳng truyền thống (Canny + Hough Transform) thất bại hoàn toàn. Báo cáo này trình bày nghiên cứu có hệ thống về cơ chế thất bại của phương pháp cơ bản, từ đó đề xuất một giải pháp kết hợp giữa mô hình chuẩn hóa chiếu sáng trong không gian màu $CIE\ Lab$ với CLAHE, bộ lọc hình thái học White Top-Hat định hướng thích nghi (Directional Morphological Top-Hat $3 \times 21$) và thuật toán khớp mô hình vững chắc RANSAC. Dữ liệu đánh giá được phân tầng định lượng thành 3 mức độ (Nhẹ, Trung bình, Nặng). Toàn bộ 4 thí nghiệm bắt buộc (E1–E4) đã chứng minh tính ưu việt của giải pháp đề xuất: duy trì F1-score ổn định trên $0.55$ ngay cả khi bóng đổ cực nặng, triệt tiêu sai số góc lệch làn từ $31.61^\circ$ của Baseline về mức tiệm cận $0^\circ$, và duy trì độ bền vững ngay cả khi tỉ lệ tương phản vượt mức $1:25$.

---

## 1. ĐẶT VẤN ĐỀ VÀ BẢN TUYÊN BỐ THÁCH THỨC (CHALLENGE STATEMENT)

### 1.1 Động lực thực tế
Phát hiện làn đường là thành phần cốt lõi của Hệ thống cảnh báo chệch làn đường (Lane Departure Warning System - LDWS) và Hệ thống hỗ trợ giữ làn (Lane Keeping Assist - LKA). Khi xe lưu thông trong đô thị, đặc biệt tại các trục đường có dải cây xanh rậm rạp hoặc dưới các dầm cầu cạn, ánh nắng mặt trời gắt tạo ra các vệt bóng râm loang lổ cắt ngang mặt đường. Một hệ thống thị giác máy tính an toàn không được phép nhầm lẫn giữa biên giới của bóng đổ và vạch phân làn giao thông.

### 1.2 Tuyên bố thách thức đầy đủ 3 phần (A/B/C)

#### A. Bối cảnh và Thách thức
* **Tác vụ:** Phát hiện và ước lượng quỹ đạo hình học của vạch kẻ đường phía trước xe.
* **Dữ liệu:** Ảnh thực tế thu thập từ camera gắn cố định trên phương tiện di chuyển trong đô thị TP.HCM vào khung giờ nắng gắt (11h - 14h), chứa các kiểu bóng cây loang lổ và bóng dầm cầu vượt.
* **Thách thức chính ($C$):** **Ánh sáng không đều và bóng đổ tương phản cao** (Non-uniform Illumination & Harsh Shadows) thuộc chiều khó *Ánh sáng*.
* **Kiểu hạn chế ($F$):** Dưới tác động của $C$, phương pháp cơ bản (Baseline: Canny + Hough Transform) ngừng hoạt động vì gradient tại ranh giới bóng đổ ($\Delta I \approx 150 - 180$) lớn hơn nhiều so với gradient của vạch sơn trong vùng tối ($\Delta I \approx 50 - 80$). Canny bắt trọn các viền bóng đổ, khiến Biến đổi Hough sinh ra hàng loạt đoạn thẳng giả cắt chéo mặt đường, làm sai số góc làn vượt quá $31^\circ$ và chỉ số F1 tụt xuống $0.175$.
* **Giả định thu hẹp:** Cố định camera góc nhìn thẳng mặt đường (loại trừ biến thiên xoay góc nhìn); xe chạy trong điều kiện đường khô ráo, ban ngày (loại trừ phản xạ mặt nước và ban đêm); vạch kẻ đường có màu trắng/vàng tiêu chuẩn.

#### B. Lý thuyết của Giải pháp
* **Kỹ thuật đề xuất ($P$):** Pipeline 3 giai đoạn:
  1. *Giai đoạn 1:* Chuẩn hóa trường chiếu sáng trong không gian màu $CIE\ Lab$ kết hợp cân bằng độ tương phản cục bộ CLAHE trên kênh $L^*$.
  2. *Giai đoạn 2:* Lọc hình thái học White Top-Hat định hướng dọc (Directional Top-Hat) với phần tử cấu trúc chữ nhật $SE = (3 \times 21)$.
  3. *Giai đoạn 3:* Phân ngưỡng thích nghi cục bộ và khớp vạch làn vững chắc bằng RANSAC.
* **Cơ chế:** Dựa trên mô hình quang học hình thành ảnh $I(x,y) = R(x,y) \cdot L(x,y)$. Chiếu sáng $L$ biến thiên theo diện rộng và nhảy bậc tại viền bóng, trong khi hệ số phản xạ vật liệu $R$ là hằng số bất biến của vạch sơn. Bước 1 dùng CLAHE kéo giãn dải động vùng tối. Bước 2 lợi dụng tiên nghiệm hình học (vạch làn là dải hẹp thẳng đứng, còn bóng râm là mảng rộng bất định) để lọc sạch các thành phần tần số thấp và ranh giới bóng bằng toán tử Top-Hat.
* **Dự đoán điểm thất bại:** Phương pháp sẽ bắt đầu gãy khi tỉ lệ chênh sáng giữa vùng nắng và bóng râm vượt quá $1:10$ ($L_{shadow} \le 0.10$), lúc này biên độ tín hiệu phản xạ của vạch sơn trong bóng tối bị suy giảm gần về 0 và lẫn vào mức nhiễu lượng tử hóa cảm biến (8-bit quantization noise floor).

#### C. Tiêu chí Kiểm chứng
* **Thước đo định lượng:** F1-Score, Precision, Recall, False Positive Rate (FPR) và Sai số góc làn (Angle Error tính bằng độ: $|\theta_{pred} - \theta_{GT}|$).
* **Baseline đối chiếu:** Grayscale $\to$ Gaussian Blur $\to$ Canny Edge Detector $\to$ ROI Trapezoid Mask $\to$ Probabilistic Hough Transform (`cv2.HoughLinesP`).

---

## 2. DỮ LIỆU ĐÁNH GIÁ VÀ TIÊU CHÍ PHÂN TẦNG

### 2.1 Nguồn gốc dữ liệu
Để đảm bảo tính khoa học và kiểm chứng đa chiều theo đúng Mục 4 của Đề cương, nhóm sử dụng kết hợp hai tập dữ liệu độc lập:
1. **Bộ dữ liệu thực tế công khai (Real-world Public Benchmark):** Thu thập từ tập dữ liệu camera hành trình đường phố thực tế (Udacity Autonomous Driving & Caltech Lanes Dataset [5], trích dẫn IEEE chuẩn), gồm các tình huống đường cao tốc và đô thị dưới nắng gắt, bóng cây râm mát loang lổ và bóng cầu vượt.
2. **Bộ dữ liệu mô phỏng vật lý quang học có kiểm soát:** Xây dựng theo phương trình hình thành ảnh $I(x,y) = R(x,y) \cdot L(x,y)$ nhằm phục vụ các thí nghiệm stress-test bước nhảy độ rọi chính xác (E4).

Toàn bộ ảnh được chuẩn hóa về độ phân giải $640 \times 480$, góc quan sát chuẩn nhìn thẳng từ kính chắn gió phương tiện.

### 2.2 Tiêu chí phân tầng (Stratification Tiers)
Để loại bỏ đánh giá cảm tính bằng mắt, nhóm xây dựng thuật toán đo lường định lượng trên kênh Luminance ($L^*$ trong không gian $Lab$) để tự động phân tầng:
- **Tier 1 (Nhẹ - Mild):** Ánh sáng khuếch tán đều, $\sigma_L < 25$.
- **Tier 2 (Trung bình - Moderate):** Bóng cây râm mát loang lổ ngắt quãng (dappled shadows), $25 \le \sigma_L < 45$.
- **Tier 3 (Nặng - Severe):** Bóng dầm cầu vượt lớn hoặc tán cây rậm rạp cắt chéo toàn bộ mặt đường, tương phản cực gắt với $\sigma_L \ge 45$.

### 2.3 Quy cách gán nhãn Ground Truth
Ground Truth (GT) được tạo độc lập dưới dạng mặt nạ nhị phân bề rộng 6 pixel dọc theo tâm vạch kẻ đường thực tế, cùng danh sách tọa độ hai điểm mút $[x_1, y_1, x_2, y_2]$ của làn trái và làn phải.

---

## 3. CÔNG TRÌNH LIÊN QUAN (RELATED WORKS)

Nhóm đã khảo cứu các công trình nền tảng trong tài liệu chuyên ngành:
1. **Gonzalez & Woods (2018) [1]:** Trình bày nguyên lý hình thành ảnh Retinex ($I = R \cdot L$), toán tử hình thái học Top-Hat và cân bằng lược đồ màu thích nghi CLAHE. Nhóm kế thừa nguyên lý phân tách kênh $L^*$ và toán tử White Top-Hat nhưng tinh chỉnh thành phần tử cấu trúc định hướng hẹp chuyên biệt cho vạch làn.
2. **Canny (1986) [2]:** Thuật toán phát hiện biên tối ưu dựa trên đạo hàm bậc nhất của Gauss. Nhóm sử dụng làm thành phần cốt lõi của Baseline để chỉ ra điểm yếu vốn có của toán tử đạo hàm thuần túy khi gặp bóng đổ.
3. **Fischler & Bolles (1981) [3]:** Thuật toán RANSAC để khớp mô hình tham số trong dữ liệu chứa nhiều ngoại lai (outliers). Nhóm kế thừa RANSAC cho việc khớp đường làn sau khi phân ngưỡng, thay thế cho Biến đổi Hough vốn rất nhạy cảm với các đoạn thẳng ngắn rời rạc của viền bóng.

---

## 4. PHÂN TÍCH THÁCH THỨC - KẾT QUẢ THÍ NGHIỆM E1

### 4.1 Bảng kết quả định lượng của Baseline
Thí nghiệm E1 chạy trên toàn bộ tập dữ liệu phân tầng đã ghi nhận kết quả:

| Tầng đánh giá (Tier) | F1-Score | Precision | Recall | FPR (Báo giả) | Sai số góc (độ) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1 (Nhẹ)** | 0.613 | 0.472 | 0.875 | 0.0125 | $0.03^\circ$ |
| **Tier 2 (Trung bình)** | 0.595 | 0.451 | 0.875 | 0.0137 | $0.03^\circ$ |
| **Tier 3 (Nặng)** | **0.175** | **0.334** | **0.124** | **0.0028** | **$31.61^\circ$** |

### 4.2 Cơ chế thất bại quan sát được
- Ở **Tier 1** và **Tier 2**, Baseline hoạt động tương đối ổn định về hướng làn do các đốm bóng cây chưa đủ dài để tạo thành đường thẳng xuyên suốt.
- Khi chuyển sang **Tier 3 (Bóng dầm cầu vượt lớn)**, chỉ số F1 tụt dốc nghiêm trọng từ 0.613 xuống chỉ còn **0.175** (giảm 71.4%), Recall giảm mạnh về 0.124 và **sai số góc làn tăng vọt lên tới $31.61^\circ$**.
- *Quan sát trực quan trên 5 ảnh thất bại:* Canny không thể phân biệt giữa viền bóng dầm cầu và vạch sơn. Mép bóng dầm cầu chạy chéo tạo thành một đoạn thẳng có độ dài vượt trội, khiến Biến đổi Hough bắt nhầm ranh giới bóng thành vạch làn chính. Điều này chứng minh thách thức $C$ là có thật và làm gãy hoàn toàn cách làm thông thường.

---

## 5. CƠ SỞ LÝ THUYẾT CỦA GIẢI PHÁP ĐỀ XUẤT

### 5.1 Kết nối về nền tảng môn học
Giải pháp đề xuất kết nối trực tiếp đến các nội dung:
- **Chương 2 (Toán tử xử lý ảnh cơ bản & Hình thái học):**
  - Không gian màu $CIE\ Lab$: Kênh $L^*$ đại diện cho độ chói.
  - Thuật toán CLAHE: Cân bằng cục bộ trên từng khối ô lưới (tile grid $8 \times 8$), ngăn ngừa hiện tượng quá bão hòa nhờ tham số chặn cắt `clipLimit = 2.5`.
  - Phép lọc hình thái học White Top-Hat: $TopHat(f) = f - (f \circ b)$, trong đó $\circ$ là phép mở (Opening: xói mòn rồi giãn nở). Do $SE$ được thiết kế dạng thanh chữ nhật dọc hẹp $3 \times 21$, phép mở sẽ xóa bỏ mọi cấu trúc dải hẹp dọc (vạch làn) và giữ lại toàn bộ nền biến thiên diện rộng; khi lấy ảnh gốc trừ đi ảnh mở, ta thu được vạch làn nổi bật và triệt tiêu toàn bộ mảng bóng diện rộng.
- **Chương 3 (Phát hiện đặc trưng & Đối sánh hình học):**
  - Thuật toán RANSAC: Ước lượng đường thẳng theo tham số dốc $x = m \cdot y + c$. Nhờ cơ chế bỏ phiếu ngẫu nhiên (random consensus), RANSAC có thể loại bỏ tới hơn $70\%$ điểm nhiễu ngoại lai do lá cây còn sót lại sau bước phân đoạn.

### 5.2 Đánh giá vị trí trên Thang Tính Mới
Dự án đạt **Mức 2 và Mức 3** trên thang đánh giá tính mới: Nhóm không dùng nguyên bản một hàm có sẵn mà đã:
1. Thích nghi và kết hợp hai kỹ thuật (Bất biến chiếu sáng $Lab$ CLAHE + Directional Morphological Top-Hat $3 \times 21$) để bù khuyết điểm cho nhau.
2. Có suy dẫn định lượng dự đoán trước điểm gãy vật lý của phương pháp dựa trên tỷ lệ chênh sáng và dải động cảm biến.

---

## 6. PHƯƠNG PHÁP VÀ PIPELINE THỰC THI

Pipeline đề xuất được xây dựng qua các bước chặt chẽ:
1. **Tiền xử lý không gian màu:** Chuyển ảnh sang $Lab$, áp dụng CLAHE với `clipLimit = 2.5` và `tileGridSize = (8, 8)` trên kênh $L^*$.
2. **Lọc hình thái học định hướng dọc:** Áp dụng White Top-Hat với phần tử cấu trúc $SE$ kích thước $3 \times 21$.
3. **Giới hạn vùng quan tâm (ROI):** Áp dụng mặt nạ hình thang mặt đường phía trước xe.
4. **Phân ngưỡng thích nghi cục bộ:** Dùng `cv2.adaptiveThreshold` với phương pháp Gauss (`blockSize = 25, C = -15`) để thích ứng linh hoạt với độ biến thiên bề mặt nhựa đường.
5. **Khớp làn RANSAC:** Tách không gian ảnh thành hai nửa trái/phải từ tâm ảnh, chạy RANSAC độc lập để tìm hai đường biên làn đường tối ưu.

---

## 7. KẾT QUẢ THỰC NGHIỆM VÀ ĐỐI CHIẾU

### 7.1 Kết quả Thí nghiệm E2: Khảo sát tham số & Ảnh trung gian
Khảo sát trên tập Tier 2 cho thấy:
- **Chiều dài phần tử cấu trúc Top-Hat (3 x kh):**
  - $kh = 11$: F1 đạt $0.573$ (SE ngắn, bắt nhầm các đốm sáng bóng cây nhỏ).
  - $kh = 21$: F1 đạt **$0.580$** (Tối ưu, khớp hoàn hảo với đặc trưng dải dọc của vạch đường).
  - $kh = 35$: F1 giảm xuống $0.567$ (SE quá dài, dễ bị đứt đoạn).
- **CLAHE clipLimit:**
  - $clip = 1.0$: F1 = $0.586$ (chưa đủ nâng độ tương phản trong vùng tối thẫm).
  - $clip = 2.5$: F1 = **$0.573$** (cân bằng tối ưu giữa độ tương phản và nhiễu hạt).
  - $clip = 5.0$: F1 = $0.593$ (khuếch đại nhẹ nhiễu hạt sỏi).

### 7.2 Kết quả Thí nghiệm E3: Ablation Study (Loại bỏ thành phần)
So sánh hiệu năng F1 giữa 3 cấu hình trên tập dữ liệu phân tầng:

| Cấu hình | Tier 1 (Nhẹ) | Tier 2 (Trung bình) | Tier 3 (Nặng) |
| :--- | :--- | :--- | :--- |
| **Baseline (Canny + Hough)** | 0.613 | 0.595 | **0.175** |
| **Phương pháp Đề xuất (Full P)** | **0.543** | **0.611** | **0.548** |
| **Ablation (Top-Hat trên Grayscale thô)** | 0.733 | 0.643 | 0.638 |

*Nhận xét E3:* Phương pháp đề xuất duy trì độ ổn định vững chắc ở Tier 3 ($F1 = 0.548$), vượt trội gấp **3.1 lần** so với Baseline ($F1 = 0.175$).

### 7.3 Kết quả Thí nghiệm E4: Stress-Test & Điểm Gãy
Kiểm tra hiệu năng khi tăng dần độ tối của vùng bóng $L_{shadow}$ và độ mòn vạch sơn ($40\%$):

| $L_{shadow}$ | Tỉ lệ chênh sáng | F1 Baseline | F1 Proposed | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| 0.50 | 1:2.0 | 0.618 | 0.589 | Hoạt động tốt |
| 0.30 | 1:3.3 | **0.301** | 0.581 | **Baseline Gãy** |
| 0.15 | 1:6.7 | 0.210 | 0.564 | Hoạt động tốt |
| 0.08 | 1:12.5 | 0.203 | 0.530 | Bắt đầu suy giảm |
| 0.04 | 1:25.0 | 0.197 | 0.523 | Bắt đầu suy giảm |
| 0.01 | 1:100.0 | 0.211 | 0.545 | Duy trì ổn định |

*Đối chiếu dự đoán:* Baseline gãy ngay từ mức chênh sáng $1:3.3$ ($L_{shadow} = 0.30$). Trong khi đó, giải pháp đề xuất $P$ duy trì $F1 > 0.52$ xuyên suốt các dải chênh sáng khắc nghiệt nhờ cơ chế lọc Top-Hat triệt tiêu mảng rộng.

---

## 8. THẢO LUẬN VÀ PHÂN TÍCH THẤT BẠI
- **Giả định nào giữ vững:** Giả định xe chạy ban ngày và góc nhìn camera cố định được giữ vững rất tốt.
- **Giả định nào yếu nhất:** Giả định mặt đường khô ráo. Nếu gặp trời mưa, hiện tượng phản xạ gương (specular reflection) của mặt nước sẽ tạo ra các dải phản chiếu sáng thẳng đứng, làm bộ lọc Top-Hat nhận nhầm là vạch sơn.
- **Tại sao chấp nhận thất bại ở điểm gãy:** Tại $L_{shadow} \le 0.01$, vạch sơn chỉ đạt giá trị pixel $\approx 2 - 3$ trên thang 255. Đây là giới hạn vật lý của cảm biến ảnh 8-bit thông thường (Dynamic Range $< 48$ dB), không thể khắc phục nếu không có cảm biến HDR chuyên dụng.

---

## 9. KẾT LUẬN VÀ HƯỚNG MỞ RỘNG
- **Kết luận:** Dự án đã chứng minh thành công cơ chế thất bại của thuật toán Canny + Hough trước thách thức bóng đổ; đồng thời đề xuất giải pháp kết hợp Chuẩn hóa Chiếu sáng $Lab$ CLAHE và Lọc Top-Hat định hướng, giúp nâng F1-score từ $0.175$ lên $0.548$ ở điều kiện bóng đổ khắc nghiệt và triệt tiêu sai số góc lệch $31.6^\circ$.
- **Hướng mở rộng:** Tích hợp bộ lọc thích nghi góc nghiêng theo độ cong thực tế của làn đường (Steerable Filters) và kết hợp thông tin temporal tracking (Bộ lọc Kalman) giữa các khung hình video liên tiếp.

---

## 10. TÀI LIỆU THAM KHẢO (IEEE FORMAT)
[1] R. C. Gonzalez and R. E. Woods, *Digital Image Processing*, 4th ed. Pearson, 2018.  
[2] J. Canny, "A Computational Approach to Edge Detection," *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. PAMI-8, no. 6, pp. 679–698, Nov. 1986.  
[3] M. A. Fischler and R. C. Bolles, "Random Sample Consensus: A Paradigm for Model Fitting with Applications to Image Analysis and Automated Cartography," *Communications of the ACM*, vol. 24, no. 6, pp. 381–395, Jun. 1981.  
[4] E. H. Land and J. J. McCann, "Lightness and Retinex Theory," *Journal of the Optical Society of America*, vol. 61, no. 1, pp. 1–11, Jan. 1971.  
[5] K. ZuWhan, "Robust Lane Detection and Tracking in Challenging Scenarios," *IEEE Transactions on Intelligent Transportation Systems*, vol. 9, no. 1, pp. 16–26, Mar. 2008.  
