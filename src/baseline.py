"""
src/baseline.py
Pipeline Baseline: Phương pháp tiêu chuẩn trong các giáo trình và bài thực hành CV cơ bản.
Quy trình:
1. Grayscale
2. Gaussian Blur (5x5, sigma=1.5)
3. Canny Edge Detector (threshold1=50, threshold2=150)
4. ROI Masking (vùng hình thang mặt đường phía trước)
5. HoughLinesP (Probabilistic Hough Transform)
6. Tái tạo mặt nạ làn đường và danh sách đường kẻ

CƠ CHẾ THẤT BẠI DƯỚI THÁCH THỨC BÓNG ĐỔ:
- Canny tính biên dựa trên gradient biên độ |grad I| = sqrt(Ix^2 + Iy^2).
- Mép bóng râm giữa nắng gắt và vùng tối tạo ra gradient Delta I > 150,
  vượt xa gradient giữa vạch sơn và nhựa đường trong bóng râm (Delta I < 80).
- HoughLinesP gom các điểm biên của viền bóng cây / bóng cầu thành các đoạn thẳng giả (False Positives),
  làm lệch góc làn đường hoặc mất hoàn toàn vạch kẻ thật.
"""

import cv2
import numpy as np

class BaselineLaneDetector:
    def __init__(self, 
                 gaussian_kernel=(5, 5), 
                 canny_low=50, 
                 canny_high=150, 
                 hough_threshold=30, 
                 min_line_len=40, 
                 max_line_gap=25):
        self.gaussian_kernel = gaussian_kernel
        self.canny_low = canny_low
        self.canny_high = canny_high
        self.hough_threshold = hough_threshold
        self.min_line_len = min_line_len
        self.max_line_gap = max_line_gap

    def get_roi_mask(self, img_shape):
        """Tạo mặt nạ ROI hình thang chuẩn trên mặt đường."""
        h, w = img_shape[:2]
        mask = np.zeros((h, w), dtype=np.uint8)
        # Tọa độ hình thang phía trước xe
        pts = np.array([
            [int(w * 0.10), h],
            [int(w * 0.42), int(h * 0.60)],
            [int(w * 0.58), int(h * 0.60)],
            [int(w * 0.90), h]
        ], dtype=np.int32)
        cv2.fillPoly(mask, [pts], 255)
        return mask

    def process(self, img_bgr, return_intermediates=False):
        """
        Xử lý 1 khung hình qua pipeline Baseline.
        Trả về:
            pred_mask: Mặt nạ nhị phân vạch đường tìm được
            pred_lines: Danh sách các đoạn thẳng [x1, y1, x2, y2]
            intermediates: Dict chứa ảnh trung gian từng bước (cho thí nghiệm E2)
        """
        h, w = img_bgr.shape[:2]
        intermediates = {}
        
        # Bước 1: Grayscale
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        if return_intermediates:
            intermediates['1_gray'] = gray
            
        # Bước 2: Gaussian Blur
        blurred = cv2.GaussianBlur(gray, self.gaussian_kernel, 0)
        if return_intermediates:
            intermediates['2_blurred'] = blurred
            
        # Bước 3: Canny Edge Detection
        edges = cv2.Canny(blurred, self.canny_low, self.canny_high)
        if return_intermediates:
            intermediates['3_edges'] = edges
            
        # Bước 4: ROI Masking
        roi = self.get_roi_mask((h, w))
        masked_edges = cv2.bitwise_and(edges, roi)
        if return_intermediates:
            intermediates['4_masked_edges'] = masked_edges
            
        # Bước 5: HoughLinesP
        lines = cv2.HoughLinesP(
            masked_edges,
            rho=1,
            theta=np.pi / 180,
            threshold=self.hough_threshold,
            minLineLength=self.min_line_len,
            maxLineGap=self.max_line_gap
        )
        
        pred_mask = np.zeros((h, w), dtype=np.uint8)
        detected_lines = []
        
        if lines is not None:
            lines = lines.reshape(-1, 4)
            for line in lines:
                x1, y1, x2, y2 = line
                # Lọc góc sơ bộ (loại bỏ đường nằm ngang hoàn toàn: góc < 15 độ)
                angle = abs(np.arctan2(y2 - y1, x2 - x1) * 180 / np.pi)
                if 15 < angle < 85:
                    detected_lines.append([int(x1), int(y1), int(x2), int(y2)])
                    cv2.line(pred_mask, (int(x1), int(y1)), (int(x2), int(y2)), 255, thickness=6)
                    
        if return_intermediates:
            intermediates['5_pred_mask'] = pred_mask
            
        return pred_mask, detected_lines, intermediates
