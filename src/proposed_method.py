"""
src/proposed_method.py
Pipeline Phương Pháp Đề Xuất P:
Khắc phục thách thức C (Bóng đổ & Ánh sáng không đều) bằng cơ chế 3 giai đoạn:

1. Giai đoạn 1: Chuẩn hóa chiếu sáng & Tăng cường tương phản cục bộ trong không gian CIE Lab (Chương 2)
   - Kênh L* (Luminance) chứa toàn bộ năng lượng chiếu sáng và bóng tối.
   - CLAHE (Contrast Limited Adaptive Histogram Equalization) phân bố lại lược đồ màu
     cục bộ trên từng ô lưới (8x8), kéo giãn dải động (dynamic range) trong vùng bóng tối sâu
     mà không làm bão hòa vùng nắng gắt (nhờ tham số clipLimit=2.5).

2. Giai đoạn 2: Lọc hình thái học White Top-Hat định hướng dọc (Directional Top-Hat) (Chương 2)
   - Vạch kẻ đường là các dải sáng hẹp theo phương dọc/hướng tâm.
   - Bóng đổ là các mảng rộng hoặc các đường ranh giới tự do.
   - White Top-Hat với Structuring Element hình chữ nhật dọc (SE_v: 3x21):
     TopHat(L) = L - (L o SE).
     Triệt tiêu hoàn toàn mọi biến thiên nền tần số thấp và ranh giới bóng lớn.

3. Giai đoạn 3: Phân ngưỡng thích nghi & Khớp đường vững chắc bằng RANSAC (Chương 3)
   - Lọc các điểm ảnh vạch làn.
   - RANSAC Line Fitting loại bỏ các ngoại lai (outliers) còn sót lại.
"""

import cv2
import numpy as np

class ProposedLaneDetector:
    def __init__(self,
                 clahe_clip_limit=2.5,
                 clahe_grid_size=(8, 8),
                 tophat_kernel_size=(3, 21),
                 tophat_thresh=15,
                 ransac_iterations=120,
                 ransac_thresh=12.0):
        self.clahe_clip_limit = clahe_clip_limit
        self.clahe_grid_size = clahe_grid_size
        self.tophat_kernel_size = tophat_kernel_size
        self.tophat_thresh = tophat_thresh
        self.ransac_iterations = ransac_iterations
        self.ransac_thresh = ransac_thresh
        
        self.clahe = cv2.createCLAHE(
            clipLimit=self.clahe_clip_limit, 
            tileGridSize=self.clahe_grid_size
        )

    def get_roi_mask(self, img_shape):
        """Tạo mặt nạ ROI hình thang chuẩn mặt đường."""
        h, w = img_shape[:2]
        mask = np.zeros((h, w), dtype=np.uint8)
        pts = np.array([
            [int(w * 0.10), h],
            [int(w * 0.42), int(h * 0.55)],
            [int(w * 0.58), int(h * 0.55)],
            [int(w * 0.90), h]
        ], dtype=np.int32)
        cv2.fillPoly(mask, [pts], 255)
        return mask

    def directional_tophat(self, gray_img):
        """Lọc hình thái học White Top-Hat định hướng dọc."""
        se = cv2.getStructuringElement(cv2.MORPH_RECT, self.tophat_kernel_size)
        tophat = cv2.morphologyEx(gray_img, cv2.MORPH_TOPHAT, se)
        return tophat

    def fit_lane_ransac(self, binary_mask):
        """Khớp đường làn bằng RANSAC."""
        h, w = binary_mask.shape
        midpoint = w // 2
        
        y_indices, x_indices = np.nonzero(binary_mask)
        if len(x_indices) < 20:
            return np.zeros((h, w), dtype=np.uint8), []
            
        left_mask = x_indices < midpoint
        right_mask = x_indices >= midpoint
        
        left_pts = np.column_stack((x_indices[left_mask], y_indices[left_mask]))
        right_pts = np.column_stack((x_indices[right_mask], y_indices[right_mask]))
        
        detected_lines = []
        pred_mask = np.zeros((h, w), dtype=np.uint8)
        
        for pts, is_left in [(left_pts, True), (right_pts, False)]:
            if len(pts) < 20:
                continue
            
            best_inliers = 0
            best_model = None
            
            x = pts[:, 0]
            y = pts[:, 1]
            
            for _ in range(self.ransac_iterations):
                sample_idx = np.random.choice(len(pts), 2, replace=False)
                y_sample = y[sample_idx]
                x_sample = x[sample_idx]
                
                if y_sample[1] == y_sample[0]:
                    continue
                
                m = (x_sample[1] - x_sample[0]) / (y_sample[1] - y_sample[0])
                c = x_sample[0] - m * y_sample[0]
                
                # Ràng buộc hướng dốc của làn xe
                if is_left and m > -0.05:
                    continue
                if (not is_left) and m < 0.05:
                    continue
                if abs(m) > 2.5 or abs(m) < 0.2:
                    continue
                    
                x_pred = m * y + c
                dist = np.abs(x - x_pred)
                inliers = np.sum(dist < self.ransac_thresh)
                
                if inliers > best_inliers:
                    best_inliers = inliers
                    best_model = (m, c)
            
            if best_model is not None and best_inliers > 15:
                m, c = best_model
                y1 = h
                y2 = int(h * 0.55)
                x1 = int(m * y1 + c)
                x2 = int(m * y2 + c)
                
                x1 = np.clip(x1, 0, w - 1)
                x2 = np.clip(x2, 0, w - 1)
                
                detected_lines.append([x1, y1, x2, y2])
                cv2.line(pred_mask, (x1, y1), (x2, y2), 255, thickness=6)
                
        return pred_mask, detected_lines

    def process(self, img_bgr, return_intermediates=False, disable_illumination_norm=False):
        """
        Chạy toàn bộ pipeline P.
        disable_illumination_norm: Dùng cho thí nghiệm E3 (Ablation Study).
        """
        h, w = img_bgr.shape[:2]
        intermediates = {}
        
        # Bước 1: Chuẩn hóa chiếu sáng / CLAHE Lab
        if not disable_illumination_norm:
            lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
            l_channel, _, _ = cv2.split(lab)
            processed_channel = self.clahe.apply(l_channel)
        else:
            # Ablation: Chạy trực tiếp trên Grayscale thô không có CLAHE
            processed_channel = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
            
        if return_intermediates:
            intermediates['1_processed_channel'] = processed_channel
            
        # Bước 2: Lọc hình thái học White Top-Hat định hướng
        tophat = self.directional_tophat(processed_channel)
        if return_intermediates:
            intermediates['2_directional_tophat'] = tophat
            
        # Bước 3: ROI Masking
        roi = self.get_roi_mask((h, w))
        masked_tophat = cv2.bitwise_and(tophat, roi)
        if return_intermediates:
            intermediates['3_masked_tophat'] = masked_tophat
            
        # Bước 4: Phân ngưỡng thích nghi cục bộ (Adaptive Thresholding)
        # Sử dụng Adaptive Thresholding thích nghi trên Top-Hat
        binary = cv2.adaptiveThreshold(
            masked_tophat, 
            255, 
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
            cv2.THRESH_BINARY, 
            25, 
            -self.tophat_thresh
        )
        if return_intermediates:
            intermediates['4_binary_adaptive'] = binary
            
        # Bước 5: RANSAC Line Fitting
        pred_mask, detected_lines = self.fit_lane_ransac(binary)
        if return_intermediates:
            intermediates['5_pred_mask'] = pred_mask
            
        return pred_mask, detected_lines, intermediates
