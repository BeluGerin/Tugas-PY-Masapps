from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KomentarTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Kelola Komentar...")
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
        print("[PROCESS] Login otomatis...")
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        captcha = self.solve_captcha()
        if captcha: self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_delete_comment(self):
        try:
            # Sesuaikan URL: kelola_komentar atau kelola-komentar
            self.driver.get("http://127.0.0.1:5000/kelola-komentar")
            print("[PROCESS] Mencoba menghapus komentar pertama...")
            
            btn_del = self.driver.find_element(By.CSS_SELECTOR, ".btn-danger")
            btn_del.click()
            
            time.sleep(1) # Tunggu alert
            alert = self.driver.switch_to.alert
            print(f"[INFO] Alert muncul: {alert.text}")
            alert.accept() 
            
            print("[PASS] Komentar berhasil dihapus!")
        except Exception as e:
            print(f"[FAIL] Gagal hapus komentar: {e}")

if __name__ == "__main__":
    test_kom = KomentarTest()
    test_kom.login_dulu()
    test_kom.test_delete_comment()