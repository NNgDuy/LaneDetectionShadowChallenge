"""
tools/label_tool.py
Công cụ gán nhãn Ground Truth tương tác nhanh bằng OpenCV:
Cách dùng:
    1. Click chuột 2 điểm mút cho vạch LÀN TRÁI (Bottom -> Top).
    2. Click chuột 2 điểm mút cho vạch LÀN PHẢI (Bottom -> Top).
    3. Nhấn phím 's' để LƯU Ground Truth và tự động chuyển sang ảnh tiếp theo.
    4. Nhấn phím 'r' để RESET và chấm lại nếu bấm nhầm.
    5. Nhấn phím 'q' để THOÁT.
"""

import os
import cv2
import numpy as np

clicks = []
current_img_display = None
clean_img = None

def mouse_callback(event, x, y, flags, param):
    global clicks, current_img_display, clean_img
    if event == cv2.EVENT_LBUTTONDOWN:
        if len(clicks) < 4:
            clicks.append((x, y))
            # Vẽ điểm đánh dấu
            color = (0, 255, 0) if len(clicks) <= 2 else (255, 0, 0)
            cv2.circle(current_img_display, (x, y), 5, color, -1)
            
            # Vẽ đường nối khi đủ 2 điểm mút của mỗi làn
            if len(clicks) == 2:
                cv2.line(current_img_display, clicks[0], clicks[1], (0, 255, 0), 2)
            elif len(clicks) == 4:
                cv2.line(current_img_display, clicks[2], clicks[3], (255, 0, 0), 2)
                
            cv2.imshow("Lane Labeling Tool", current_img_display)

def run_labeler(image_dir="data/real_eval", output_gt_dir="data/real_eval/ground_truth"):
    global clicks, current_img_display, clean_img
    
    tiers = ["tier1_mild", "tier2_moderate", "tier3_severe"]
    
    cv2.namedWindow("Lane Labeling Tool")
    cv2.setMouseCallback("Lane Labeling Tool", mouse_callback)
    
    for tier in tiers:
        t_dir = os.path.join(image_dir, tier)
        if not os.path.exists(t_dir):
            continue
            
        gt_t_dir = os.path.join(output_gt_dir, tier)
        os.makedirs(gt_t_dir, exist_ok=True)
        
        images = [f for f in os.listdir(t_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        for idx, img_name in enumerate(sorted(images)):
            img_path = os.path.join(t_dir, img_name)
            gt_path = os.path.join(gt_t_dir, os.path.splitext(img_name)[0] + ".png")
            
            # Bỏ qua ảnh đã gán nhãn
            if os.path.exists(gt_path):
                continue
                
            clean_img = cv2.imread(img_path)
            if clean_img is None:
                continue
                
            h, w = clean_img.shape[:2]
            current_img_display = clean_img.copy()
            clicks = []
            
            while True:
                # Hiển thị hướng dẫn trên ảnh
                overlay = current_img_display.copy()
                status_text = f"[{tier}] {img_name} ({idx+1}/{len(images)}) | Clicks: {len(clicks)}/4"
                cv2.putText(overlay, status_text, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                cv2.putText(overlay, "'s': Save | 'r': Reset | 'q': Quit", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
                cv2.imshow("Lane Labeling Tool", overlay)
                key = cv2.waitKey(20) & 0xFF
                
                if key == ord('s'):
                    if len(clicks) == 4:
                        # Tạo mặt nạ Ground Truth độ dày 6px
                        gt_mask = np.zeros((h, w), dtype=np.uint8)
                        cv2.line(gt_mask, clicks[0], clicks[1], 255, thickness=6)
                        cv2.line(gt_mask, clicks[2], clicks[3], 255, thickness=6)
                        cv2.imwrite(gt_path, gt_mask)
                        print(f"-> Đã lưu Ground Truth: {gt_path}")
                        break
                    else:
                        print("Cảnh báo: Cần click đủ 4 điểm (2 làn trái, 2 làn phải) trước khi nhấn 's'!")
                        
                elif key == ord('r'):
                    current_img_display = clean_img.copy()
                    clicks = []
                    print("-> Đã reset lại các điểm bấm.")
                    
                elif key == ord('q'):
                    print("Đã thoát công cụ gán nhãn.")
                    cv2.destroyAllWindows()
                    return
                    
    cv2.destroyAllWindows()
    print("-> Đã hoàn thành gán nhãn toàn bộ ảnh thực tế!")

if __name__ == "__main__":
    run_labeler()
