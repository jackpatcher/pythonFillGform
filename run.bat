@echo off
echo ===================================
echo   โปรแกรมกรอกฟอร์มอัตโนมัติ
echo ===================================
echo.

REM ตรวจสอบ virtual environment
if not exist ".venv\Scripts\activate.bat" (
    echo ❌ ไม่พบ virtual environment
    echo กรุณารัน install.bat ก่อน
    pause
    exit /b 1
)

REM เปิดใช้งาน virtual environment
call .venv\Scripts\activate.bat

REM รันโปรแกรม
echo 🚀 กำลังเริ่มโปรแกรม...
echo.
python fillform.py

echo.
echo โปรแกรมจบการทำงานแล้ว
pause