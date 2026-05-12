from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KelolaUserTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver Kelola User...")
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

    def test_cek_jumlah_dan_detail_user(self):
        try:
            print("[PROCESS] Membuka halaman Kelola User...")
            self.driver.get("http://127.0.0.1:5000/kelola-user")
            
            rows = self.driver.find_elements(By.XPATH, "//table/tbody/tr")
            
            if len(rows) == 1 and "Belum ada" in rows[0].text:
                print("[INFO] Saat ini tidak ada user yang terdaftar.")
                return

            jumlah_user = len(rows)
            print("-" * 60)
            print(f"[RESULT] TOTAL PENGGUNA TERDAFTAR: {jumlah_user}")
            print("-" * 60)

            for i, row in enumerate(rows, start=1):
                # Kolom 2: Username, Kolom 3: Nama Lengkap, Kolom 4: Role
                username = row.find_element(By.XPATH, "./td[2]").text
                nama = row.find_element(By.XPATH, "./td[3]").text
                role = row.find_element(By.XPATH, "./td[4]").text
                
                print(f"{i}. Nama     : {nama}")
                print(f"   Username : {username}")
                print(f"   Role     : {role}")
                print("-" * 30)

            print("[PASS] Penarikan detail user selesai.")

        except Exception as e:
            print(f"[FAIL] Gagal mengecek tabel user: {e}")

if __name__ == "__main__":
    test_u = KelolaUserTest()
    test_u.login_dulu()
    test_u.test_cek_jumlah_dan_detail_user()