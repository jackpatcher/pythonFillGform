# 📖 คู่มือการติดตั้งโปรแกรมกรอกฟอร์มอัตโนมัติ

## 🎯 สำหรับผู้ใช้ที่ไม่คุ้นเคยกับการเขียนโปรแกรม

### 📱 ขั้นตอนการติดตั้งแบบง่าย

## สำหรับ Windows 🪟

### ขั้นตอนที่ 1: ติดตั้ง Python
1. ไปที่ https://www.python.org/downloads/
2. คลิก "Download Python" (เวอร์ชันล่าสุด)
3. เปิดไฟล์ที่ดาวน์โหลดมา
4. ✅ **สำคัญ**: ติ๊กช่อง "Add Python to PATH"
5. คลิก "Install Now"

### ขั้นตอนที่ 2: ติดตั้ง Google Chrome
1. ไปที่ https://www.google.com/chrome/
2. ดาวน์โหลดและติดตั้งตามปกติ

### ขั้นตอนที่ 3: ดาวน์โหลดโปรแกรม
1. ดาวน์โหลดโปรแกรมจาก GitHub หรือคัดลอกไฟล์ทั้งหมด
2. แตกไฟล์ใส่โฟลเดอร์ที่ต้องการ

### ขั้นตอนที่ 4: ติดตั้งโปรแกรม
1. เปิดโฟลเดอร์ที่มีไฟล์โปรแกรม
2. **ดับเบิลคลิก** ที่ไฟล์ `install.bat`
3. รอให้ติดตั้งเสร็จ (อาจใช้เวลา 2-3 นาที)

### ขั้นตอนที่ 5: รันโปรแกรม
1. **ดับเบิลคลิก** ที่ไฟล์ `run.bat`
2. ทำตามขั้นตอนในโปรแกรม

---

## สำหรับ Mac 🍎

### ขั้นตอนที่ 1: ติดตั้ง Python
```bash
# วิธีที่ 1: ใช้ Homebrew (แนะนำ)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python

# วิธีที่ 2: ดาวน์โหลดจากเว็บ
# ไปที่ https://www.python.org/downloads/
```

### ขั้นตอนที่ 2: ติดตั้ง Google Chrome
1. ไปที่ https://www.google.com/chrome/
2. ดาวน์โหลดและติดตั้งตามปกติ

### ขั้นตอนที่ 3: ดาวน์โหลดโปรแกรม
```bash
git clone https://github.com/jackpatcher/pythonFillGform.git
cd pythonFillGform
```

### ขั้นตอนที่ 4: ติดตั้งโปรแกรม
```bash
./install.sh
```

### ขั้นตอนที่ 5: รันโปรแกรม
```bash
./run.sh
```

---

## สำหรับ Ubuntu/Linux 🐧

### ขั้นตอนที่ 1: ติดตั้ง Python และ dependencies
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git xclip
```

### ขั้นตอนที่ 2: ติดตั้ง Google Chrome
```bash
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" | sudo tee /etc/apt/sources.list.d/google-chrome.list
sudo apt update
sudo apt install google-chrome-stable
```

### ขั้นตอนที่ 3-5: เหมือน Mac

---

## 🔧 วิธีแก้ปัญหาที่พบบ่อย

### ปัญหา: "python is not recognized" (Windows)
**แก้ไข:**
1. เปิด Settings → Apps → App execution aliases
2. ปิด "App Installer" สำหรับ python.exe
3. หรือติดตั้ง Python ใหม่และติ๊ก "Add to PATH"

### ปัญหา: "Permission denied" (Mac/Linux)
**แก้ไข:**
```bash
chmod +x install.sh run.sh
```

### ปัญหา: ChromeDriver ไม่ทำงาน
**แก้ไข:**
1. ตรวจสอบว่าติดตั้ง Chrome แล้ว
2. อัปเดต Chrome เป็นเวอร์ชันล่าสุด
3. รีสตาร์ทเครื่อง

### ปัญหา: Clipboard ไม่ทำงานใน Linux
**แก้ไข:**
```bash
sudo apt-get install xclip
# หรือ
sudo yum install xclip
```

---

## 🎮 การใช้งานแบบละเอียด

### ขั้นตอนที่ 1: เตรียมข้อมูล
1. เปิด Google Sheets
2. เลือกข้อมูลที่ต้องการ (1 แถว หรือ 1 คอลัมน์)
3. คัดลอก (Ctrl+C หรือ Cmd+C)

### ขั้นตอนที่ 2: รันโปรแกรม
1. ดับเบิลคลิก `run.bat` (Windows) หรือรัน `./run.sh` (Mac/Linux)
2. ใส่ URL ของ Google Form
3. กด Enter หลังคัดลอกข้อมูลแล้ว

### ขั้นตอนที่ 3: ตรวจสอบและส่ง
1. โปรแกรมจะเปิด Chrome และกรอกข้อมูลอัตโนมัติ
2. ตรวจสอบข้อมูลในฟอร์ม
3. กด Enter เพื่อส่ง หรือ 'q' เพื่อยกเลิก

---

## 📞 การขอความช่วยเหลือ

หากมีปัญหาในการติดตั้งหรือใช้งาน:

1. **ตรวจสอบข้อผิดพลาด**: อ่านข้อความที่แสดงในหน้าจอ
2. **ลองใหม่**: รีสตาร์ทเครื่องและลองอีกครั้ง
3. **ตรวจสอบเวอร์ชัน**: 
   ```bash
   python --version  # ควรเป็น 3.8+
   ```
4. **ติดต่อผู้พัฒนา**: แจ้งปัญหาพร้อมข้อความ error

---

## 🎉 เสร็จสิ้น!

เมื่อติดตั้งสำเร็จแล้ว โปรแกรมจะช่วยให้การกรอก Google Forms เป็นเรื่องง่าย ๆ ได้!