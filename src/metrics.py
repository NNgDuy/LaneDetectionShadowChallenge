"""
src/metrics.py
Định nghĩa các hàm đo lường định lượng theo yêu cầu Mục 1.C và Mục 7 của Đề cương:
- IoU (Intersection over Union) giữa mặt nạ vạch dự đoán và Ground Truth.
- Precision, Recall, F1-score ở cấp độ pixel và cấp độ vạch.
- False Positive Rate (FPR): Tỉ lệ phát hiện biên giả (đặc biệt do viền bóng đổ).
- Angle Error (Sai số góc nghiêng của đường làn tính bằng độ: |theta_pred - theta_gt|).
"""

import numpy as np

def compute_mask_iou(pred_mask: np.ndarray, gt_mask: np.ndarray) -> float:
    """Tính IoU giữa 2 mặt nạ nhị phân."""
    intersection = np.logical_and(pred_mask > 0, gt_mask > 0).sum()
    union = np.logical_or(pred_mask > 0, gt_mask > 0).sum()
    if union == 0:
        return 1.0 if intersection == 0 else 0.0
    return float(intersection) / float(union)

def compute_pixel_metrics(pred_mask: np.ndarray, gt_mask: np.ndarray):
    """Tính TP, FP, FN, Precision, Recall, F1 trên mức pixel."""
    pred_bin = (pred_mask > 0)
    gt_bin = (gt_mask > 0)
    
    tp = np.logical_and(pred_bin, gt_bin).sum()
    fp = np.logical_and(pred_bin, ~gt_bin).sum()
    fn = np.logical_and(~pred_bin, gt_bin).sum()
    tn = np.logical_and(~pred_bin, ~gt_bin).sum()
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    
    # False Positive Rate (FPR) = FP / (FP + TN)
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    
    return {
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "fpr": float(fpr),
        "tp": int(tp),
        "fp": int(fp),
        "fn": int(fn)
    }

def compute_line_angle(line):
    """Tính góc nghiêng của đoạn thẳng (x1, y1, x2, y2) theo độ so với phương ngang."""
    x1, y1, x2, y2 = line
    angle_rad = np.arctan2(y2 - y1, x2 - x1)
    angle_deg = np.rad2deg(angle_rad)
    # Chuẩn hóa về [0, 180)
    if angle_deg < 0:
        angle_deg += 180.0
    return angle_deg

def compute_angle_error(pred_lines, gt_lines):
    """
    Tính sai số góc trung bình giữa các đường thẳng dự đoán và ground truth lines.
    Nếu không tìm thấy đường nào hoặc sai khác hoàn toàn -> phạt góc tối đa (90 độ).
    """
    if pred_lines is None or len(pred_lines) == 0:
        return 90.0
    if gt_lines is None or len(gt_lines) == 0:
        return 0.0
    
    pred_angles = [compute_line_angle(l) for l in pred_lines]
    gt_angles = [compute_line_angle(l) for l in gt_lines]
    
    # Đối với mỗi đường GT, tìm đường dự đoán có góc gần nhất
    errors = []
    for gta in gt_angles:
        min_err = min(abs(gta - pa) for pa in pred_angles)
        errors.append(min_err)
    
    return float(np.mean(errors))
