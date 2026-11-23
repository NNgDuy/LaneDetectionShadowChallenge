"""
run_all_experiments.py
Script chạy tự động toàn bộ 4 Thí nghiệm bắt buộc (E1, E2, E3, E4)
và xuất kết quả tổng hợp phục vụ chấm thi.
"""

import sys
import os
import time

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from experiments.run_e1_baseline_breakdown import run_experiment_e1
from experiments.run_e2_parameter_tuning import run_experiment_e2
from experiments.run_e3_ablation_study import run_experiment_e3
from experiments.run_e4_stress_test_failure import run_experiment_e4

def main():
    print("=" * 80)
    print("BẮT ĐẦU CHẠY TOÀN BỘ CHUỖI THÍ NGHIỆM BÀI TẬP LỚN XỬ LÝ ẢNH & THỊ GIÁC MÁY TÍNH")
    print("=" * 80)
    
    start_time = time.time()
    
    # 1. Thí nghiệm E1
    print("\n>>> [1/4] CHẠY THÍ NGHIỆM E1: CHỨNG CỨ THÁCH THỨC...")
    run_experiment_e1()
    
    # 2. Thí nghiệm E2
    print("\n>>> [2/4] CHẠY THÍ NGHIỆM E2: KHẢO SÁT THAM SỐ VÀ TRÍCH XUẤT ẢNH TRUNG GIAN...")
    run_experiment_e2()
    
    # 3. Thí nghiệm E3
    print("\n>>> [3/4] CHẠY THÍ NGHIỆM E3: ABLATION STUDY (LOẠI BỎ THÀNH PHẦN)...")
    run_experiment_e3()
    
    # 4. Thí nghiệm E4
    print("\n>>> [4/4] CHẠY THÍ NGHIỆM E4: STRESS TEST & ĐỐI CHIẾU ĐIỂM GÃY LÝ THUYẾT...")
    run_experiment_e4()
    
    elapsed = time.time() - start_time
    print("\n" + "=" * 80)
    print(f"HOÀN THÀNH TOÀN BỘ 4 THÍ NGHIỆM TRONG {elapsed:.1f} GIÂY!")
    print("Toàn bộ dữ liệu và hình ảnh đã được lưu trong thư mục: results/")
    print("=" * 80)

if __name__ == "__main__":
    main()
