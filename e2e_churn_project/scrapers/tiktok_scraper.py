import os
import json
import time
import random
from faker import Faker

def generate_tiktok_mock_data():
    # ตรวจสอบและสร้างโฟลเดอร์ data ตัวนอกสุด (ถ้ายังไม่มี)
    os.makedirs('data', exist_ok=True)
    
    fake_th = Faker('th_TH')
    fake_en = Faker()
    
    print("🚀 [TikTok Generator] เริ่มต้นสร้างข้อมูลดิบ TikTok Shop สำหรับ Pipeline...")
    time.sleep(1)

    # คลังคอมเมนต์จำลองสไตล์ TikTok (มีความเป็นวัยรุ่น, รีวิวตามกระแส, ปัญหาการขนส่งจากระบบตระกร้า)
    tiktok_comments = [
        "แกรรร มันดีมากกกก ตู้มินิมอลสุดๆ ประกอบง่ายเว่อร์ แนะนำช้อปในไลฟ์ลดจุกๆ",
        "ส่งไวมากกก พิกัดตระกร้าเหลืองเลยจ้า ชิ้นส่วนครบถ้วน ไม่มีพัง ชอบๆ",
        "เห็นในคลิปฮิตเลยกดมาบ้าง พลาสติกแอบบางไปนิดนึงน้า แต่ดีไซน์สวยยอมให้",
        "ใจร้ายมากกก ส่งของมาแตกหักตรงมุม แชทหาแอดมินตอบช้ามาก จะร้องไห้",
        "รอของนานมากกกก ขนส่งในระบบ TikTok ช้าสุดๆ ตัวตู้โอเคแต่หักคะแนนขนส่งค่ะ",
        "สวยตรงปกไม่จกตา! ลิ้นชักลื่นดีมาก เอามาแต่งห้องสไตล์เกาหลีคือดีย์",
        "ของส่งมาไม่ครบขาดน็อตไป 2 ตัว! ทักไปร้านบอกจะส่งตามมาให้ รออยู่ข้ามอาทิตย์ละ",
        "รีวิวตามจริง: คุณภาพตามราคาค่ะ ไม่ได้หนามาก ขยับแรงมีโยกเยกนิดหน่อย"
    ]

    reviews = []
    # จำลองรีวิวจาก TikTok จำนวน 50 รายการ
    for _ in range(50):
        # สุ่มคะแนนสไตล์รีวิวสินค้ากระแส (มีทั้งชอบมากและเกลียดเลยถ้าร้านส่งของพัง)
        rating = random.choices([5, 4, 3, 2, 1], weights=[55, 20, 10, 8, 7])[0]
        
        if rating >= 4:
            comment = random.choice([c for c in tiktok_comments if "ช้ามาก" not in c and "ไม่ครบ" not in c and "แตกหัก" not in c])
        elif rating == 3:
            comment = random.choice([c for c in tiktok_comments if "บาง" in c or "ตามราคา" in c])
        else:
            comment = random.choice([c for c in tiktok_comments if "ตอบช้า" in c or "ไม่ครบ" in c or "แตกหัก" in c])

        reviews.append({
            "tiktok_review_id": f"tt_{fake_en.uuid4()[:8]}",
            "reviewer_handle": f"@{fake_en.user_name()}",
            "rating_stars": rating,
            "comment_text": comment,
            "posted_date": fake_en.date_between(start_date='-30d', end_date='today').strftime("%Y-%m-%d")
        })

    # โครงสร้าง Schema ของ TikTok (ตั้งใจให้ชื่อคีย์บางตัวไม่เหมือน Shopee เพื่อไปฝึกทำ Data Mapping ในสเต็ปแปลงข้อมูล)
    scraped_data = {
        "source_platform": "TikTok Shop",
        "product_url": "https://www.tiktok.com/view/product/738291048291",
        "extracted_timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "item_name": "ตู้ลิ้นชักมินิมอลอเนกประสงค์สไตล์เกาหลี 3-7 ชั้น",
        "customer_reviews": reviews
    }

    # บันทึกเป็นไฟล์ JSON ของฝั่ง TikTok ลงในโฟลเดอร์ data หลัก
    output_path = 'data/raw_tiktok_reviews.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(scraped_data, f, ensure_ascii=False, indent=4)
        
    print(f"💾 [SUCCESS] บันทึกข้อมูลดิบ TikTok Shop 20 รายการสำเร็จที่: {output_path}")

if __name__ == "__main__":
    generate_tiktok_mock_data()