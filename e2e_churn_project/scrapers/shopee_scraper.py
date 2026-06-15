import os
import json
import time
import random
from faker import Faker

def generate_shopee_mock_data():
    # 1. ตรวจสอบและสร้างโฟลเดอร์ data ถ้ายังไม่มี
    os.makedirs('data', exist_ok=True)
    
    # ตั้งค่า Faker สำหรับสร้างข้อมูลสุ่มที่มีความสมจริง (รองรับทั้งไทยและอังกฤษ)
    fake_th = Faker('th_TH')
    fake_en = Faker()
    
    print("🚀 [Data Generator] เริ่มต้นสร้างข้อมูลดิบ Shopee จำลองสำหรับ Pipeline...")
    time.sleep(1)

    # รายการข้อความจำลองรีวิวสินค้ากลุ่มเฟอร์นิเจอร์/ลิ้นชัก (ทั้งเชิงบวกและเชิงลบสำหรับนำไปทำ Churn/Sentiment)
    comments_pool = [
        "สินค้าคุณภาพดีมากครับ ประกอบง่าย แข็งแรงทนทานดีมาก",
        "จัดส่งรวดเร็วทันใจ แพ็คสินค้ามาดีไม่มีรอยบุบเลย",
        "พลาสติกบางไปหน่อย ลิ้นชักฝืดนิดๆ แต่ตามราคาครับพอรับได้",
        "แย่มาก ส่งของมาผิดสี แถมชิ้นส่วนสลักหักเคลมยากมาก ไม่แนะนำ",
        "คุ้มค่าคุ้มราคามากค่ะ ลิ้นชักลื่นดี สีสันสวยงามตรงปก",
        "ขนส่งบริการแย่มาก กล่องพังยับเยิน ตัวตู้มีรอยแตกนิดหน่อยแต่ขี้เกียจส่งคืน",
        "ส่งไวดี ตู้ใหญ่จุของได้เยอะดีมากค่ะ แนะนำร้านนี้เลย",
        "ใช้งานได้ดี ไม่มีปัญหาอะไร โดยรวมชอบค่ะ"
    ]

    reviews = []
    # จำลองการสร้างรีวิวจำนวน 50 รีวิว
    for _ in range(50):
        # สุ่มคะแนน 1 ถึง 5 ดาว
        rating = random.choices([5, 4, 3, 2, 1], weights=[50, 25, 15, 7, 3])[0]
        
        # คัดสรรคอมเมนต์ให้สัมพันธ์กับคะแนนดาว
        if rating >= 4:
            comment = random.choice([c for c in comments_pool if "แย่" not in c and "บาง" not in c])
        elif rating == 3:
            comment = random.choice([c for c in comments_pool if "บาง" in c or "พอรับได้" in c])
        else:
            comment = random.choice([c for c in comments_pool if "แย่" in c or "พัง" in c])

        reviews.append({
            "review_id": fake_en.uuid4()[:8],
            "username": fake_en.user_name(),
            "rating": rating,
            "comment": comment,
            "review_date": fake_en.date_between(start_date='-30d', end_date='today').strftime("%Y-%m-%d")
        })

    # 2. จัดเตรียมโครงสร้างข้อมูล Schema หลัก
    scraped_data = {
        "platform": "Shopee",
        "url": "https://shopee.co.th/Living-Cabinet-Drawer-Furniture-i.1336353767.29709128386",
        "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "product_name": "Living ตู้ลิ้นชักใส่เสื้อผ้า 3-7 ชั้น ตู้เก็บของอเนกประสงค์แบบมีล้อ",
        "reviews": reviews
    }

    # 3. บันทึกผลลัพธ์เป็นไฟล์ JSON สำหรับส่งต่อเข้าระบบลำเลียงข้อมูลต่อไป
    output_path = 'data/raw_shopee_reviews.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(scraped_data, f, ensure_ascii=False, indent=4)
        
    print(f"💾 [SUCCESS] บันทึกข้อมูลดิบ 50 รายการสำเร็จที่: {output_path}")

if __name__ == "__main__":
    generate_shopee_mock_data()