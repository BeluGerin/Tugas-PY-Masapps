from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaVideoTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver Kelola Video...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def solve_captcha(self):
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            return str(int(match.group(1)) + int(match.group(2))) if match else None
        except: return None

    def login_dulu(self):
        print("[PROCESS] Login otomatis ke sistem...")
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        captcha = self.solve_captcha()
        if captcha: self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_cek_jumlah_dan_detail_video(self):
        try:
            print("[PROCESS] Membuka halaman Kelola Video...")
            self.driver.get("http://127.0.0.1:5000/kelola-video")
            
            # 1. Mencari semua baris di dalam tabel (tbody tr)
            rows = self.driver.find_elements(By.XPATH, "//table/tbody/tr")
            
            # Cek jika tabel kosong (biasanya ada pesan 'Belum ada video')
            if len(rows) == 1 and "Belum ada" in rows[0].text:
                print("[INFO] Saat ini tidak ada video yang terdaftar.")
                return

            jumlah_video = len(rows)
            print("-" * 50)
            print(f"[RESULT] TOTAL VIDEO TERDAFTAR: {jumlah_video}")
            print("-" * 50)

            # 2. Ambil detail setiap video (Looping melalui tabel)
            for i, row in enumerate(rows, start=1):
                # Kolom 2: Judul, Kolom 3: YouTube ID
                judul = row.find_element(By.XPATH, "./td[2]").text
                yt_id = row.find_element(By.XPATH, "./td[3]").text
                
                print(f"{i}. Judul: {judul}")
                print(f"   ID YouTube: {yt_id}")
                print("-" * 20)

            print("[PASS] Penarikan detail video selesai.")

        except Exception as e:
            print(f"[FAIL] Gagal mengecek tabel video: {e}")

if __name__ == "__main__":
    test_v = KelolaVideoTest()
    test_v.login_dulu()
    test_v.test_cek_jumlah_dan_detail_video()