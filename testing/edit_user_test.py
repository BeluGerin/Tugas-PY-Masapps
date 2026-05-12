from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time
import re

class EditUserTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver...")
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
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        captcha = self.solve_captcha()
        if captcha:
            self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_edit_by_role(self):
        try:
            self.driver.get("http://127.0.0.1:5000/kelola-user")
            
            rows = self.driver.find_elements(By.XPATH, "//table/tbody/tr")
            
            for row in rows:
                role_text = row.find_element(By.XPATH, "./td[4]").text
                
                if "Mahasiswa" in role_text or "Dosen" in role_text:
                    nama_lama = row.find_element(By.XPATH, "./td[3]").text
                    print(f"[INFO] Menemukan target: {nama_lama} ({role_text})")
                    
                    row.find_element(By.XPATH, ".//a[contains(@class, 'btn-warning')]").click()
                    time.sleep(2)

                    field_nama = self.driver.find_element(By.NAME, "nama_lengkap")
                    field_nama.clear()
                    field_nama.send_keys(f"[Admin] {nama_lama}")

                    dropdown = Select(self.driver.find_element(By.NAME, "role"))
                    dropdown.select_by_value("admin")
                    
                    time.sleep(2)
                    self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
                    print(f"[PASS] {nama_lama} berhasil diubah menjadi Admin.")
                    return 

            print("[WARNING] Tidak ada user dengan role Mahasiswa atau Dosen.")

        except Exception as e:
            print(f"[FAIL] Error: {e}")

if __name__ == "__main__":
    test_user = EditUserTest()
    test_user.login_dulu()
    test_user.test_edit_by_role()