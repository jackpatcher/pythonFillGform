#!/bin/bash

echo "==================================="
echo "  โปรแกรมกรอกฟอร์มอัตโนมัติ"
echo "==================================="
echo

# ตรวจสอบ virtual environment
if [ ! -f ".venv/bin/activate" ]; then
    echo "❌ ไม่พบ virtual environment"
    echo "กรุณารัน ./install.sh ก่อน"
    exit 1
fi

# เปิดใช้งาน virtual environment
source .venv/bin/activate

# รันโปรแกรม
echo "🚀 กำลังเริ่มโปรแกรม..."
echo
python fillform.py

echo
echo "โปรแกรมจบการทำงานแล้ว"