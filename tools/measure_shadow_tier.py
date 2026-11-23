"""
tools/measure_shadow_tier.py
Đo lường cường độ thách thức C (Độ chênh sáng và tỷ lệ bóng đổ) trên ảnh thực tế,
tự động phân loại ảnh vào 3 Tầng đánh giá:
- Tier 1 (Nhẹ): sigma_L < 25 (Ánh sáng đồng đều)
- Tier 2 (Trung bình): 25 <= sigma_L < 45 (Bóng cây rải rác loang lổ)
- Tier 3 (Nặng): sigma_L >= 45 (Bóng dầm cầu vượt tương phản cực gắt)
"""

import os
import shutil
import cv2
import numpy as np

def measure_image_shadow(img_bgr):
    """
    Tính toán các chỉ số định lượng của thách thức C trên vùng mặt đường:
    - mean_L: Độ sáng trung bình
    - std_L (sigma_L): Độ lệch chuẩn độ sáng (đại diện cho mức độ loang lổ của bóng)
    - contrast_ratio: Tỷ lệ giữa phân vị 90% (nắng) và 10% (râm)
    """
    h, w = img_bgr.shape[:2]
    # Lấy vùng ROI mặt đường
    roi_pts = np.array([
        [int(w * 0.15), h],
        [int(w * 0.40), int(h * 0.58)],
        [int(w * 0.60), int(h * 0.58)],
        [int(w * 0.85), h]
    ], dtype=np.int32)
    
    mask = np.zeros((h, w), dtype=np.uint8)
    cv2.fillPoly(mask, [roi_pts], 255)
    
    # Chuyển sang không gian màu Lab lấy kênh L
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    l_channel = lab[:, :, 0]
    
    roi_pixels = l_channel[mask > 0]
    
    mean_l = float(np.mean(roi_pixels))
    std_l = float(np.std(roi_pixels))
    
    p10 = np.percentile(roi_pixels, 10)
    p90 = np.percentile(roi_pixels, 90)
    contrast_ratio = float(p90 / (p10 + 1.0))
    
    return {
        "mean_l": mean_l,
        "std_l": std_l,
        "p10_shadow": float(p10),
        "p90_sun": float(p90),
        "contrast_ratio": contrast_ratio
    }

def auto_stratify_dataset(input_dir="data/raw_frames", output_base="data/real_eval"):
    """Phân tầng tập ảnh thực tế thành 3 mức độ của C."""
    if not os.path.exists(input_dir):
        print(f"Không tìm thấy thư mục ảnh đầu vào: {input_dir}")
        return
        
    tiers = {
        "tier1_mild": os.path.join(output_base, "tier1_mild"),
        "tier2_moderate": os.path.join(output_base, "tier2_moderate"),
        "tier3_severe": os.path.join(output_base, "tier3_severe")
    }
    
    for t_dir in tiers.values():
        os.makedirs(t_dir, exist_ok=True)
        
    image_files = [f for f in os.listdir(input_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    print(f"Tìm thấy {len(image_files)} ảnh thực tế. Đang tiến hành đo lường định lượng và phân tầng...")
    
    counts = {"tier1_mild": 0, "tier2_moderate": 0, "tier3_severe": 0}
    
    for img_name in image_files:
        img_path = os.path.join(input_dir, img_name)
        img = cv2.imread(img_path)
        if img is None:
            continue
            
        m = measure_image_shadow(img)
        std_val = m["std_l"]
        
        # Tiêu chí phân tầng định lượng theo Mục 4 của Đề cương
        if std_val < 25.0:
            target_tier = "tier1_mild"
        elif std_val < 45.0:
            target_tier = "tier2_moderate"
        else:
            target_tier = "tier3_severe"
            
        dest_path = os.path.join(tiers[target_tier], img_name)
        shutil.copy(img_path, dest_path)
        counts[target_tier] += 1
        
    print("\n" + "="*60)
    print("KẾT QUẢ PHÂN TẦNG ẢNH THỰC TẾ (STRATIFICATION RESULT):")
    print("="*60)
    print(f"1. Tier 1 (Nhẹ - Nắng đều / sigma_L < 25):           {counts['tier1_mild']} ảnh")
    print(f"2. Tier 2 (Trung bình - Bóng cây / 25 <= sigma < 45): {counts['tier2_moderate']} ảnh")
    print(f"3. Tier 3 (Nặng - Cầu vượt / sigma_L >= 45):         {counts['tier3_severe']} ảnh")
    print(f"-> Toàn bộ ảnh đã được phân loại vào thư mục: {output_base}")
    print("="*60)

if __name__ == "__main__":
    auto_stratify_dataset()
