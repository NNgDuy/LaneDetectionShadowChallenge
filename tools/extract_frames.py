"""
tools/extract_frames.py
Công cụ trích xuất khung hình từ video thực tế (.mp4, .mov, .avi)
Sử dụng:
    python tools/extract_frames.py --video path/to/video.mp4 --output data/raw_frames --fps 1
"""

import os
import argparse
import cv2

def extract_frames(video_path, output_dir, sample_rate_sec=1.0):
    if not os.path.exists(video_path):
        print(f"Lỗi: Không tìm thấy file video tại: {video_path}")
        return 0
        
    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0
    frame_interval = int(fps * sample_rate_sec)
    
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Đang xử lý video: {video_path}")
    print(f"FPS: {fps:.1f} | Tổng số frames: {total_frames} | Lấy 1 frame mỗi {sample_rate_sec}s ({frame_interval} frames)")
    
    count = 0
    saved = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if count % frame_interval == 0:
            # Resize về độ phân giải chuẩn của pipeline (640x480)
            resized = cv2.resize(frame, (640, 480))
            frame_name = f"real_frame_{saved:04d}.png"
            cv2.imwrite(os.path.join(output_dir, frame_name), resized)
            saved += 1
            
        count += 1
        
    cap.release()
    print(f"-> Đã trích xuất thành công {saved} ảnh thực tế vào thư mục: {output_dir}")
    return saved

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Trích xuất frames từ video thực tế")
    parser.add_argument("--video", type=str, default="sample_traffic.mp4", help="Đường dẫn file video")
    parser.add_argument("--output", type=str, default="data/raw_frames", help="Thư mục lưu ảnh trích xuất")
    parser.add_argument("--fps", type=float, default=1.0, help="Chu kỳ lấy mẫu (giây)")
    args = parser.parse_args()
    
    extract_frames(args.video, args.output, args.fps)
