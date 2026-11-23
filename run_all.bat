@echo off
echo ========================================================
echo CHAY TOAN BO 4 THI NGHIEM BAI TAP LON XU LY ANH (121036)
echo ========================================================
set PY_EXE=C:\Users\admin\.gemini\antigravity\scratch\python311\python.exe

if exist "%PY_EXE%" (
    "%PY_EXE%" run_all_experiments.py
    echo.
    echo --------------------------------------------------------
    echo CHAY DANH GIA TREN BO ANH DUONG PHO THUC TE (REAL DATA)
    echo --------------------------------------------------------
    "%PY_EXE%" run_real_evaluation.py
) else (
    python run_all_experiments.py
    python run_real_evaluation.py
)

echo.
echo ========================================================
echo DA HOAN THANH TOAN BO THI NGHIEM!
echo Kiem tra ket qua tai thu muc: results/
echo ========================================================
pause
