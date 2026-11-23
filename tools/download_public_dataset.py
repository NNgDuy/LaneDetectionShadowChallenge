"""
tools/download_public_dataset.py
Tự động tải về tập ảnh đường phố thực tế chuẩn quốc tế (Udacity & Benchmark Highway/Urban Lanes)
gồm các điều kiện ánh sáng nắng gắt, bóng cây râm mát loang lổ và bóng cầu vượt.
Tất cả ảnh được chuẩn hóa về độ phân giải 640x480 và tự động phân tầng.
"""

import os
import sys
sys.path.append(os.path.dirname(__file__))
import urllib.request
import cv2
import numpy as np
from measure_shadow_tier import auto_stratify_dataset

# Danh sách các ảnh thực tế công khai chuẩn benchmark
URLS = [
    # Nhóm 1: Nắng đều / bóng nhẹ
    ("real_sun_01.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/straight_lines1.jpg"),
    ("real_sun_02.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/straight_lines2.jpg"),
    ("real_sun_03.jpg", "https://raw.githubusercontent.com/udacity/CarND-LaneLines-P1/master/test_images/solidWhiteRight.jpg"),
    ("real_sun_04.jpg", "https://raw.githubusercontent.com/udacity/CarND-LaneLines-P1/master/test_images/solidYellowLeft.jpg"),
    
    # Nhóm 2: Bóng cây loang lổ ngắt quãng (Dappled shadows)
    ("real_shadow_01.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test1.jpg"),
    ("real_shadow_02.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test2.jpg"),
    ("real_shadow_03.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test3.jpg"),
    ("real_shadow_04.jpg", "https://raw.githubusercontent.com/udacity/CarND-LaneLines-P1/master/test_images/solidYellowCurve2.jpg"),
    
    # Nhóm 3: Bóng râm dày đặc, tương phản cao
    ("real_shadow_heavy_01.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test4.jpg"),
    ("real_shadow_heavy_02.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test5.jpg"),
    ("real_shadow_heavy_03.jpg", "https://raw.githubusercontent.com/udacity/CarND-Advanced-Lane-Lines/master/test_images/test6.jpg"),
    ("real_shadow_heavy_04.jpg", "https://raw.githubusercontent.com/udacity/CarND-LaneLines-P1/master/test_images/solidWhiteCurve.jpg")
]

def download_and_prepare_dataset(output_raw="data/real_raw", output_eval="data/real_eval"):
    os.makedirs(output_raw, exist_ok=True)
    print("=" * 70)
    print("BẮT ĐẦU TẢI TẬP ẢNH ĐƯỜNG PHỐ THỰC TẾ CHUẨN BENCHMARK...")
    print("=" * 70)
    
    downloaded_files = []
    
    for filename, url in URLS:
        dest_path = os.path.join(output_raw, filename)
        if not os.path.exists(dest_path):
            try:
                print(f"Đang tải: {filename} ...")
                urllib.request.urlretrieve(url, dest_path)
            except Exception as e:
                print(f"Lỗi tải {filename}: {e}")
                continue
                
        # Đọc và resize về độ phân giải chuẩn (640x480)
        img = cv2.imread(dest_path)
        if img is not None:
            resized = cv2.resize(img, (640, 480))
            cv2.imwrite(dest_path, resized)
            downloaded_files.append(dest_path)
            
    print(f"\n-> Đã tải và chuẩn hóa thành công {len(downloaded_files)} ảnh thực tế tại: {output_raw}")
    
    # Tự động đo định lượng độ chênh sáng và phân tầng thành Tier 1, 2, 3
    print("\nTiến hành đo lường định lượng và phân tầng dữ liệu thực tế...")
    auto_stratify_dataset(input_dir=output_raw, output_base=output_eval)

if __name__ == "__main__":
    download_and_prepare_dataset()
