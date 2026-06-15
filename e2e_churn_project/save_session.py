import time
from playwright.sync_api import sync_playwright

def save_shopee_session():
    with sync_playwright() as p:
        # เปิด Browser แบบแสดงหน้าจอปกติ
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={'width': 1280, 'height': 800}
        )
        page = context.new_page()

        # วิ่งไปที่หน้าล็อกอินหลักของ Shopee
        print("🚀 กำลังเปิดหน้าล็อกอิน Shopee...")
        page.goto("https://shopee.co.th/buyer/login")

        print("⚠️ [ACTION REQUIRED]: กรุณาทำการล็อกอินในหน้าต่างเบราว์เซอร์ที่เด้งขึ้นมาให้สำเร็จ!")
        print("💡 แนะนำให้สแกน QR Code ผ่านแอป Shopee ในมือถือจะเร็วที่สุดครับ")
        
        # บอทจะเปิดหน้าต่างค้างไว้ 60 วินาที เพื่อให้คุณล็อกอินให้เสร็จ
        # เมื่อล็อกอินเสร็จแล้ว ยืนยันตัวตนเรียบร้อย สามารถปล่อยเบราว์เซอร์ทิ้งไว้เฉยๆ ได้เลย
        for seconds_left in range(60, 0, -10):
            print(f"⏳ บอทกำลังรอคุณล็อกอิน... เหลือเวลาถอยหลังอีก {seconds_left} วินาที")
            time.sleep(10)

        # 🎯 ด่านสำคัญ: สั่งให้ Playwright เจาะระบบบันทึกคุกกี้เป็นฟอร์แมตของมันเองลงไฟล์
        context.storage_state(path="shopee_cookies.json")
        print("✨ [SUCCESS] บันทึกคุกกี้ฟอร์แมต Playwright สำเร็จแล้วที่ไฟล์ shopee_cookies.json!")
        
        browser.close()

if __name__ == "__main__":
    save_shopee_session()