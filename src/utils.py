"""
src/utils.py
Module tiện ích phục vụ toàn bộ dự án:
1. Sinh tập dữ liệu mô phỏng quang học chuẩn xác (Optical Shadow Model) phân tầng 3 mức:
   - Tier 1: Nhẹ (Ánh sáng tương đối đều)
   - Tier 2: Trung bình (Bóng cây rậm rạp loang lổ ngắt quãng)
   - Tier 3: Nặng (Bóng dầm cầu vượt tương phản cực gắt)
2. Lưu và trực quan hóa ảnh trung gian cho Thí nghiệm E2.
3. Xuất kết quả so sánh dạng bảng và biểu đồ.
"""

import os
import cv2
import numpy as np

def create_synthetic_road_scene(width=640, height=480, 
                                tier="tier1_mild", 
                                lane_wear=0.05, 
                                custom_shadow_level=None,
                                seed=42):
    """
    Sinh 1 ảnh đường giao thông dựa trên mô hình hình thành ảnh:
    I(x, y) = R(x, y) * L(x, y) + Noise(x, y)
    
    tier: "tier1_mild", "tier2_moderate", "tier3_severe"
    custom_shadow_level: Dùng riêng cho Thí nghiệm E4 để kiểm soát tỉ lệ L_shadow
    """
    np.random.seed(seed)
    
    # 1. Bề mặt phản xạ R(x, y) của mặt đường nhựa (Asphalt)
    road_r = np.ones((height, width), dtype=np.float32) * 75.0
    texture_noise = np.random.normal(0, 4, (height, width)).astype(np.float32)
    road_r = np.clip(road_r + texture_noise, 45, 105)
    
    # 2. Vạch kẻ đường (Ground Truth)
    gt_mask = np.zeros((height, width), dtype=np.uint8)
    vanish_x, vanish_y = width // 2, int(height * 0.55)
    
    left_bottom = (int(width * 0.18), height)
    left_top = (int(vanish_x - 30), vanish_y)
    
    right_bottom = (int(width * 0.82), height)
    right_top = (int(vanish_x + 30), vanish_y)
    
    # Vẽ vạch đường lên GT (độ dày chuẩn 6px)
    cv2.line(gt_mask, left_bottom, left_top, 255, thickness=6)
    cv2.line(gt_mask, right_bottom, right_top, 255, thickness=6)
    
    # Đưa vạch sơn vào bản đồ phản xạ R(x,y):
    paint_reflectance = 235.0 * (1.0 - lane_wear * 0.4)
    paint_mask = (gt_mask > 0)
    road_r[paint_mask] = paint_reflectance
    
    # 3. Trường chiếu sáng L(x, y) theo từng Tầng Thách Thức C
    illumination = np.ones((height, width), dtype=np.float32)
    
    if custom_shadow_level is not None:
        # Chế độ E4: Áp dụng đa giác bóng cầu chéo với mức L_shadow chính xác
        shadow_pts = np.array([
            [0, int(height * 0.65)],
            [width, int(height * 0.55)],
            [width, int(height * 0.92)],
            [0, int(height * 0.85)]
        ], dtype=np.int32)
        cv2.fillPoly(illumination, [shadow_pts], custom_shadow_level)
        for _ in range(4):
            cx, cy = np.random.randint(50, width-50), np.random.randint(int(height*0.6), height)
            axes = (np.random.randint(40, 90), np.random.randint(20, 50))
            cv2.ellipse(illumination, (cx, cy), axes, 25, 0, 360, custom_shadow_level, -1)
            
    elif tier == "tier1_mild":
        gradient = np.linspace(0.92, 1.0, height)[:, None]
        illumination = illumination * gradient
        # Vài bóng nhẹ không ảnh hưởng
        for _ in range(2):
            cx, cy = np.random.randint(100, width-100), np.random.randint(int(height*0.6), height-50)
            cv2.circle(illumination, (cx, cy), np.random.randint(20, 35), 0.88, -1)
            
    elif tier == "tier2_moderate":
        # Bóng cây râm mát sắc nét cắt chéo qua vạch đường (Penumbra sắc)
        for _ in range(14):
            cx, cy = np.random.randint(50, width-50), np.random.randint(int(height*0.55), height)
            axes = (np.random.randint(25, 65), np.random.randint(15, 40))
            angle = np.random.randint(-50, 50)
            shadow_val = np.random.uniform(0.32, 0.42)
            cv2.ellipse(illumination, (cx, cy), axes, angle, 0, 360, shadow_val, -1)
            
    elif tier == "tier3_severe":
        # Bóng dầm cầu vượt lớn cực tối, cắt ngang cả 2 làn đường
        shadow_pts = np.array([
            [0, int(height * 0.62)],
            [width, int(height * 0.56)],
            [width, int(height * 0.90)],
            [0, int(height * 0.82)]
        ], dtype=np.int32)
        cv2.fillPoly(illumination, [shadow_pts], 0.16)
        
        # Thêm các cành cây rậm rạp
        for _ in range(8):
            cx, cy = np.random.randint(50, width-50), np.random.randint(int(height*0.6), height)
            axes = (np.random.randint(40, 100), np.random.randint(20, 50))
            cv2.ellipse(illumination, (cx, cy), axes, 20, 0, 360, 0.15, -1)

    # Làm mờ biên ranh giới bóng rất nhẹ (penumbra tự nhiên của ánh nắng nhiệt đới 3x3)
    illumination = cv2.GaussianBlur(illumination, (3, 3), 0)
    
    # 4. Mô hình ảnh thu nhận: I = R * L
    image_float = road_r * illumination
    image_uint8 = np.clip(image_float, 0, 255).astype(np.uint8)
    
    b = np.clip(image_uint8 * 1.04, 0, 255).astype(np.uint8)
    g = image_uint8
    r = np.clip(image_uint8 * 0.96, 0, 255).astype(np.uint8)
    img_bgr = cv2.merge([b, g, r])
    
    gt_lines = [
        [left_bottom[0], left_bottom[1], left_top[0], left_top[1]],
        [right_bottom[0], right_bottom[1], right_top[0], right_top[1]]
    ]
    
    return img_bgr, gt_mask, gt_lines

def generate_dataset(base_dir, num_per_tier=10):
    """Sinh tập dữ liệu phân tầng theo 3 mức độ của C."""
    tiers = ["tier1_mild", "tier2_moderate", "tier3_severe"]
    os.makedirs(base_dir, exist_ok=True)
    manifest = []
    
    for tier in tiers:
        tier_dir = os.path.join(base_dir, tier)
        os.makedirs(tier_dir, exist_ok=True)
        gt_dir = os.path.join(base_dir, "ground_truth", tier)
        os.makedirs(gt_dir, exist_ok=True)
        
        for i in range(num_per_tier):
            img_bgr, gt_mask, gt_lines = create_synthetic_road_scene(
                tier=tier, 
                lane_wear=0.03 * (i % 3), 
                seed=1000 + i * 19
            )
            img_name = f"{tier}_{i:03d}.png"
            img_path = os.path.join(tier_dir, img_name)
            gt_path = os.path.join(gt_dir, img_name)
            
            cv2.imwrite(img_path, img_bgr)
            cv2.imwrite(gt_path, gt_mask)
            
            manifest.append({
                "tier": tier,
                "image_name": img_name,
                "image_path": img_path,
                "gt_path": gt_path,
                "gt_lines": gt_lines
            })
            
    print(f"-> Đã tạo tập dữ liệu phân tầng gồm {len(manifest)} ảnh tại: {base_dir}")
    return manifest
