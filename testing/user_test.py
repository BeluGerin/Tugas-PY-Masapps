from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time
import re

class UserTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Tambah Pengguna...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(5)

    def solve_captcha(self):
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            return str(int(match.group(1)) + int(match.group(2))) if match else None
        except: return None

    def login_dulu(self):
        print("[PROCESS] Login otomatis sebagai Admin...")
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123") # Ganti passwordmu
        captcha = self.solve_captcha()
        if captcha: self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_add_user_success(self, username, nama, role, password):
        try:
            # Sesuaikan URL: add_user atau add-user
            self.driver.get("http://127.0.0.1:5000/add-user")
            print(f"[PROCESS] Mencoba menambah user: {username}")
            
            self.driver.find_element(By.ID, "username").send_keys(username)
            self.driver.find_element(By.ID, "nama_lengkap").send_keys(nama)
            
            role_dropdown = Select(self.driver.find_element(By.ID, "role"))
            role_dropdown.select_by_value(role)
            
            self.driver.find_element(By.ID, "password").send_keys(password)
            
            time.sleep(2) # Waktu untuk screenshot
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            print("[PASS] Form pengguna berhasil disubmit.")

        except Exception as e:
            print(f"[FAIL] Gagal menambah pengguna: {e}")

if __name__ == "__main__":
    test = UserTest()
    test.login_dulu()
    test.test_add_user_success("elvan_admin", "Elvan Li", "admin", "PasswordAman123!")