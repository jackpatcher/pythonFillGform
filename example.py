#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ตัวอย่างการใช้งานโปรแกรมกรอกฟอร์มอัตโนมัติ
"""

from fillform import GoogleFormFiller
import pyperclip

def example_usage():
    """ตัวอย่างการใช้งาน"""
    
    # ตัวอย่างข้อมูลที่จะกรอก (จำลองจาก Google Sheets)
    sample_data = [
        "สมชาย ใจดี",           # ชื่อ-นามสกุล
        "somchai@email.com",    # อีเมล
        "081-234-5678",         # เบอร์โทร
        "ชาย",                  # เพศ
        "25",                   # อายุ
        "กรุงเทพฯ",             # จังหวัด
        "ใช่"                   # ยินยอมเงื่อนไข
    ]
    
    print("=== ตัวอย่างการใช้งาน ===")
    print("ข้อมูลตัวอย่าง:")
    for i, data in enumerate(sample_data, 1):
        print(f"{i}. {data}")
    
    # คัดลอกข้อมูลไปยัง clipboard
    clipboard_text = "\t".join(sample_data)  # แยกด้วย tab เหมือน Google Sheets
    pyperclip.copy(clipboard_text)
    print("\n✅ คัดลอกข้อมูลไปยัง clipboard แล้ว")
    
    # URL ของฟอร์มตัวอย่าง
    form_url = input("\nใส่ URL ของ Google Form: ").strip()
    
    if not form_url:
        print("ไม่ได้ใส่ URL, ยกเลิกการทำงาน")
        return
    
    # สร้างและใช้งาน form filler
    filler = GoogleFormFiller(headless=False)
    
    try:
        print("\nกำลังเริ่มกรอกฟอร์ม...")
        filler.fill_form(form_url, sample_data)
    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {e}")
    finally:
        filler.close()

def manual_usage():
    """การใช้งานแบบกรอกข้อมูลเอง"""
    
    print("=== การใช้งานแบบกรอกข้อมูลเอง ===")
    print("1. คัดลอกข้อมูลจาก Google Sheets")
    print("2. รันโปรแกรมนี้")
    print("3. ข้อมูลจะถูกอ่านจาก clipboard อัตโนมัติ")
    
    from fillform import main
    main()

if __name__ == "__main__":
    print("เลือกโหมดการใช้งาน:")
    print("1. ใช้ข้อมูลตัวอย่าง")
    print("2. ใช้ข้อมูลจาก clipboard")
    
    choice = input("เลือก (1 หรือ 2): ").strip()
    
    if choice == "1":
        example_usage()
    elif choice == "2":
        manual_usage()
    else:
        print("กรุณาเลือก 1 หรือ 2")