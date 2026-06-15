import os
import json
import time
import random
from faker import Faker

def generate_users_mock_data():
    os.makedirs('data', exist_ok=True)
    fake_th = Faker('th_TH')
    fake_en = Faker()
    
    print("🚀 [Users Generator] เริ่มต้นสร้างข้อมูลโปรไฟล์ผู้ใช้งานสำหรับทำ Data Relation...")
    time.sleep(1)

    users_list = []
    
    # จำลองการสร้างฐานข้อมูลลูกค้า 50 ราย
    for _ in range(50):
        # สุ่มระดับสมาชิก
        member_tier = random.choices(["Platinum", "Gold", "Silver", "Classic"], weights=[10, 20, 30, 40])[0]
        
        users_list.append({
            "user_id": fake_en.uuid4()[:8],
            "first_name": fake_th.first_name(),
            "last_name": fake_th.last_name(),
            "email": fake_en.free_email(),
            "phone_number": fake_th.phone_number(),
            "membership_tier": member_tier,
            "total_orders_past_year": random.randint(1, 45),
            "is_active_subscriber": random.choices([True, False], weights=[85, 15])[0] # สถานะลูกค้ายังใช้งานอยู่ไหม
        })

    # บันทึกเป็นไฟล์ JSON ของฝั่ง Users
    output_path = 'data/raw_users_data.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(users_list, f, ensure_ascii=False, indent=4)
        
    print(f"💾 [SUCCESS] บันทึกข้อมูลประวัติ Users 50 รายสำเร็จที่: {output_path}")

if __name__ == "__main__":
    generate_users_mock_data()