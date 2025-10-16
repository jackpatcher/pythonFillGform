import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import pyperclip

class GoogleFormFiller:
    def __init__(self, headless=False):
        """
        สร้าง instance ของ GoogleFormFiller
        
        Args:
            headless (bool): รันเบราว์เซอร์แบบไม่แสดงหน้าต่าง
        """
        self.driver = None
        self.headless = headless
        self.setup_driver()
    
    def setup_driver(self):
        """ตั้งค่า Chrome WebDriver"""
        options = webdriver.ChromeOptions()
        if self.headless:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.maximize_window()
    
    def load_data_from_clipboard(self):
        """
        อ่านข้อมูลจาก clipboard (คัดลอกมาจาก Google Sheets)
        
        Returns:
            dict: ข้อมูลที่อ่านได้
        """
        try:
            # อ่านข้อมูลจาก clipboard
            clipboard_data = pyperclip.paste()
            print("ข้อมูลจาก clipboard:")
            print(clipboard_data)
            
            # แปลงข้อมูลเป็น list โดยแยกด้วย tab หรือ newline
            if '\t' in clipboard_data:
                # ถ้าเป็นข้อมูลจาก Google Sheets (แยกด้วย tab)
                data_list = clipboard_data.split('\t')
            else:
                # ถ้าเป็นข้อมูลแยกด้วย newline
                data_list = clipboard_data.split('\n')
            
            # กรองข้อมูลว่าง
            data_list = [item.strip() for item in data_list if item.strip()]
            
            return data_list
            
        except Exception as e:
            print(f"เกิดข้อผิดพลาดในการอ่านข้อมูลจาก clipboard: {e}")
            return []
    
    def fill_form(self, form_url, data_list):
        """
        กรอกฟอร์ม Google Form
        
        Args:
            form_url (str): URL ของ Google Form
            data_list (list): ข้อมูลที่จะกรอก
        """
        try:
            # เปิด Google Form
            print(f"🌐 กำลังเปิด Google Form...")
            self.driver.get(form_url)
            time.sleep(3)
            
            # รอให้ฟอร์มโหลดเสร็จ
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "form"))
            )
            
            print("✅ ฟอร์มโหลดเสร็จแล้ว")
            
            # หาช่องกรอกข้อมูลทั้งหมด
            input_fields = self.find_form_fields()
            
            print(f"📝 พบช่องกรอกข้อมูล {len(input_fields)} ช่อง")
            print(f"📋 ข้อมูลที่จะกรอก {len(data_list)} รายการ")
            print("\n🔄 เริ่มกรอกข้อมูล...")
            
            # กรอกข้อมูลลงในแต่ละช่อง
            self.fill_fields(input_fields, data_list)
            
            print("\n🎉 กรอกข้อมูลเสร็จสิ้น!")
            print("📋 กรุณาตรวจสอบข้อมูลในฟอร์ม")
            print("📤 กด Enter เพื่อส่งฟอร์ม หรือ 'q' เพื่อออกโดยไม่ส่ง")
            
            user_input = input("\nต้องการส่งฟอร์มหรือไม่? (Enter = ส่ง, q = ยกเลิก): ").strip().lower()
            if user_input != 'q':
                self.submit_form()
            else:
                print("ยกเลิกการส่งฟอร์ม")
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
    
    def find_form_fields(self):
        """หาช่องกรอกข้อมูลทั้งหมดในฟอร์ม"""
        fields = []
        
        # หา text input fields
        text_inputs = self.driver.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='email'], input[type='tel'], input[type='url'], textarea")
        fields.extend([{'type': 'text', 'element': elem} for elem in text_inputs])
        
        # หา radio buttons
        radio_groups = {}
        radio_buttons = self.driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
        for radio in radio_buttons:
            name = radio.get_attribute('name')
            if name not in radio_groups:
                radio_groups[name] = []
            radio_groups[name].append(radio)
        
        for name, radios in radio_groups.items():
            fields.append({'type': 'radio', 'name': name, 'elements': radios})
        
        # หา checkboxes
        checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
        fields.extend([{'type': 'checkbox', 'element': elem} for elem in checkboxes])
        
        # หา select dropdowns
        selects = self.driver.find_elements(By.TAG_NAME, "select")
        fields.extend([{'type': 'select', 'element': elem} for elem in selects])
        
        # หา Google Forms specific elements
        # Text fields in Google Forms
        gform_text = self.driver.find_elements(By.CSS_SELECTOR, "input[jsname], textarea[jsname]")
        fields.extend([{'type': 'gform_text', 'element': elem} for elem in gform_text if elem not in [f['element'] for f in fields if 'element' in f]])
        
        return fields
    
    def fill_fields(self, fields, data_list):
        """กรอกข้อมูลลงในช่องต่างๆ"""
        data_index = 0
        
        for i, field in enumerate(fields):
            if data_index >= len(data_list):
                print("📋 ข้อมูลหมดแล้ว")
                break
                
            try:
                if field['type'] in ['text', 'gform_text']:
                    self.fill_text_field(field['element'], data_list[data_index])
                    print(f"   ✅ ช่องที่ {i+1}: {data_list[data_index]}")
                    data_index += 1
                    
                elif field['type'] == 'radio':
                    if data_index < len(data_list):
                        self.fill_radio_field(field['elements'], data_list[data_index])
                        print(f"   🔘 เลือก radio ช่องที่ {i+1}: {data_list[data_index]}")
                        data_index += 1
                
                elif field['type'] == 'checkbox':
                    if data_index < len(data_list):
                        value = data_list[data_index].lower()
                        if value in ['true', 'yes', '1', 'ใช่', 'เลือก']:
                            field['element'].click()
                            print(f"   ☑️ เลือก checkbox ช่องที่ {i+1}")
                        data_index += 1
                
                elif field['type'] == 'select':
                    if data_index < len(data_list):
                        self.fill_select_field(field['element'], data_list[data_index])
                        print(f"   📋 เลือก dropdown ช่องที่ {i+1}: {data_list[data_index]}")
                        data_index += 1
                
                time.sleep(0.5)  # หน่วงเวลาเล็กน้อย
                
            except Exception as e:
                print(f"   ⚠️ ไม่สามารถกรอกช่องที่ {i+1}: {e}")
                continue
    
    def fill_text_field(self, element, value):
        """กรอกข้อมูลในช่อง text"""
        element.clear()
        element.send_keys(str(value))
    
    def fill_radio_field(self, radio_elements, value):
        """เลือก radio button"""
        value_lower = str(value).lower()
        
        for radio in radio_elements:
            # หา label ของ radio button
            try:
                # หาจาก attribute value
                radio_value = radio.get_attribute('value')
                if radio_value and value_lower in radio_value.lower():
                    radio.click()
                    return
                
                # หาจาก label ข้างๆ
                parent = radio.find_element(By.XPATH, "./..")
                label_text = parent.text.lower()
                if value_lower in label_text:
                    radio.click()
                    return
                    
            except:
                continue
        
        # ถ้าหาไม่เจอ ให้เลือกตัวแรก
        if radio_elements:
            radio_elements[0].click()
    
    def fill_select_field(self, element, value):
        """เลือกค่าใน dropdown"""
        select = Select(element)
        
        # ลองหาตาม text ก่อน
        try:
            select.select_by_visible_text(str(value))
            return
        except:
            pass
        
        # ลองหาตาม value
        try:
            select.select_by_value(str(value))
            return
        except:
            pass
        
        # ลองหาแบบ partial match
        try:
            options = select.options
            for option in options:
                if str(value).lower() in option.text.lower():
                    select.select_by_visible_text(option.text)
                    return
        except:
            pass
    
    def submit_form(self):
        """ส่งฟอร์ม"""
        try:
            print("📤 กำลังส่งฟอร์ม...")
            
            # หาปุ่ม submit
            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, "input[type='submit'], button[type='submit']")
            
            # หาปุ่มส่งแบบ Google Forms
            if not submit_buttons:
                submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, "[role='button'][jsname]")
            
            if submit_buttons:
                submit_buttons[0].click()
                print("✅ ส่งฟอร์มเรียบร้อยแล้ว!")
                time.sleep(2)
            else:
                print("⚠️ ไม่พบปุ่มส่งฟอร์ม กรุณาส่งด้วยตนเอง")
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการส่งฟอร์ม: {e}")
    
    def close(self):
        """ปิดเบราว์เซอร์"""
        if self.driver:
            self.driver.quit()

def main():
    """ฟังก์ชันหลัก"""
    print("=== โปรแกรมกรอกฟอร์มอัตโนมัติ ===")
    print("ขั้นตอนการใช้งาน:")
    print("1. ใส่ URL ของ Google Form")
    print("2. คัดลอกข้อมูลจาก Google Sheets") 
    print("3. โปรแกรมจะเปิด Browser และกรอกอัตโนมัติ")
    print()
    
    # รับ URL ของฟอร์ม
    form_url = input("ใส่ URL ของ Google Form: ").strip()
    
    if not form_url:
        print("กรุณาใส่ URL ของฟอร์ม")
        return
    
    print(f"\n✅ URL: {form_url}")
    print("\n📋 ตอนนี้ให้คัดลอกข้อมูลจาก Google Sheets:")
    print("   - เลือกข้อมูลที่ต้องการในแถวหรือคอลัมน์")
    print("   - กด Cmd+C (Mac) หรือ Ctrl+C (Windows)")
    print("   - แล้วกด Enter เพื่อดำเนินการต่อ")
    
    input("\nกด Enter เมื่อคัดลอกข้อมูลเรียบร้อยแล้ว...")
    
    # สร้าง instance ของ form filler
    filler = GoogleFormFiller(headless=False)
    
    try:
        # อ่านข้อมูลจาก clipboard
        print("\n🔍 กำลังอ่านข้อมูลจาก clipboard...")
        data_list = filler.load_data_from_clipboard()
        
        if not data_list:
            print("❌ ไม่พบข้อมูลใน clipboard กรุณาคัดลอกข้อมูลก่อน")
            return
        
        print(f"\n✅ พบข้อมูล {len(data_list)} รายการ:")
        for i, data in enumerate(data_list, 1):
            print(f"   {i}. {data}")
        
        print(f"\n🌐 กำลังเปิด Browser และกรอกฟอร์ม...")
        print("    โปรดรอสักครู่...")
        
        # กรอกฟอร์ม
        filler.fill_form(form_url, data_list)
        
    except KeyboardInterrupt:
        print("\n⚠️ โปรแกรมถูกยกเลิก")
    except Exception as e:
        print(f"\n❌ เกิดข้อผิดพลาด: {e}")
    finally:
        print("\n🔚 กำลังปิดเบราว์เซอร์...")
        filler.close()

if __name__ == "__main__":
    main()
