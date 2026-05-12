from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class ProfilTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Profil...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()

    def solve_captcha(self):
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            return str(int(match.group(1)) + int(match.group(2))) if match else None
        except: return None

    def login_dulu(self):
        print("[PROCESS] Login agar bisa akses profil...")
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        captcha = self.solve_captcha()
        if captcha: self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_verify_user_info(self, expected_name):
        try:
            self.driver.get("http://127.0.0.1:5000/profil")
            print("[PROCESS] Memverifikasi data profil...")
            
            nama_elemen = self.driver.find_element(By.TAG_NAME, "h3").text
            print(f"[INFO] Nama terdeteksi: {nama_elemen}")
            
            if expected_name.lower() in nama_elemen.lower():
                print(f"[PASS] Profil valid: {nama_elemen}")
            else:
                print(f"[FAIL] Nama tidak sesuai. Diharapkan: {expected_name}")
        except Exception as e:
            print(f"[ERROR] Gagal: {e}")

if __name__ == "__main__":
    test_p = ProfilTest()
    test_p.login_dulu()
    # Ganti "Admin" dengan nama asli yang muncul di profil akun kamu
    test_p.test_verify_user_info("Admin")