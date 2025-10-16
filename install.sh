#!/bin/bash

echo "==================================="
echo "  โปรแกรมกรอกฟอร์มอัตโนมัติ"
echo "  การติดตั้งสำหรับ Mac/Linux"
echo "==================================="
echo

# ตรวจสอบ Python
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "❌ ไม่พบ Python กรุณาติดตั้ง Python ก่อน"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "สำหรับ Mac: brew install python"
    else
        echo "สำหรับ Ubuntu: sudo apt-get install python3"
    fi
    exit 1
fi

# ใช้ python3 ถ้ามี ไม่งั้นใช้ python
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    PIP_CMD="pip3"
else
    PYTHON_CMD="python"
    PIP_CMD="pip"
fi

echo "✅ พบ Python แล้ว"
echo

# สร้าง virtual environment
echo "📦 กำลังสร้าง virtual environment..."
$PYTHON_CMD -m venv .venv
if [ $? -ne 0 ]; then
    echo "❌ ไม่สามารถสร้าง virtual environment ได้"
    exit 1
fi

echo "✅ สร้าง virtual environment สำเร็จ"
echo

# เปิดใช้งาน virtual environment
echo "🔧 กำลังเปิดใช้งาน virtual environment..."
source .venv/bin/activate

# อัปเดต pip
echo "📥 กำลังอัปเดต pip..."
python -m pip install --upgrade pip

# ติดตั้ง dependencies
echo "📚 กำลังติดตั้งแพ็คเกจที่จำเป็น..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ ไม่สามารถติดตั้งแพ็คเกจได้"
    exit 1
fi

# ติดตั้ง clipboard support สำหรับ Linux
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "🔧 กำลังติดตั้ง clipboard support สำหรับ Linux..."
    if command -v apt-get &> /dev/null; then
        sudo apt-get install -y xclip
    elif command -v yum &> /dev/null; then
        sudo yum install -y xclip
    fi
fi

echo
echo "✅ ติดตั้งเสร็จสิ้น!"
echo
echo "🚀 สำหรับรันโปรแกรม ให้ใช้คำสั่ง:"
echo "   source .venv/bin/activate"
echo "   python fillform.py"
echo
echo "หรือรัน: ./run.sh"
echo