@echo off
echo ===================================
echo   โปรแกรมกรอกฟอร์มอัตโนมัติ
echo   การติดตั้งสำหรับ Windows
echo ===================================
echo.

REM ตรวจสอบ Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ไม่พบ Python กรุณาติดตั้ง Python ก่อน
    echo ดาวน์โหลดได้ที่: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ พบ Python แล้ว
echo.

REM สร้าง virtual environment
echo 📦 กำลังสร้าง virtual environment...
python -m venv .venv
if %errorlevel% neq 0 (
    echo ❌ ไม่สามารถสร้าง virtual environment ได้
    pause
    exit /b 1
)

echo ✅ สร้าง virtual environment สำเร็จ
echo.

REM เปิดใช้งาน virtual environment
echo 🔧 กำลังเปิดใช้งาน virtual environment...
call .venv\Scripts\activate.bat

REM อัปเดต pip
echo 📥 กำลังอัปเดต pip...
python -m pip install --upgrade pip

REM ติดตั้ง dependencies
echo 📚 กำลังติดตั้งแพ็คเกจที่จำเป็น...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ ไม่สามารถติดตั้งแพ็คเกจได้
    pause
    exit /b 1
)

echo.
echo ✅ ติดตั้งเสร็จสิ้น!
echo.
echo 🚀 สำหรับรันโปรแกรม ให้ใช้คำสั่ง:
echo    .venv\Scripts\activate
echo    python fillform.py
echo.
echo หรือดับเบิลคลิกที่ run.bat
echo.
pause