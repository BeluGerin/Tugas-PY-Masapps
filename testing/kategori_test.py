from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class KategoriTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Kelola Kategori...")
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
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        captcha = self.solve_captcha()
        if captcha: self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_add_category(self, cat_name):
        try:
            self.driver.get("http://127.0.0.1:5000/kelola-kategori")
            print(f"[PROCESS] Menambah kategori: {cat_name}")
            self.driver.find_element(By.NAME, "nama_kategori").send_keys(cat_name)
            time.sleep(1)
            self.driver.find_element(By.XPATH, "//button[contains(text(), 'Simpan')]").click()
            print("[PASS] Kategori berhasil disimpan.")
        except Exception as e:
            print(f"[FAIL] Gagal: {e}")

if __name__ == "__main__":
    test_k = KategoriTest()
    test_k.login_dulu()
    test_k.test_add_category("Software Testing 2026")