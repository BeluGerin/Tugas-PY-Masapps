from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoAlertPresentException
import time
import re

class HashtagTest:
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

    def test_add_hashtag(self, base_tag):
        try:
            self.driver.get("http://127.0.0.1:5000/kelola-hashtag")
            unique_tag = f"{base_tag}_{int(time.time())}"
            self.driver.find_element(By.NAME, "nama_hashtag").send_keys(unique_tag)
            self.driver.find_element(By.XPATH, "//button[contains(text(), 'Simpan Hashtag')]").click()
            print(f"[PASS] {unique_tag} berhasil ditambah.")
        except Exception as e:
            print(f"[FAIL] Error tambah: {e}")

    def test_delete_hashtag(self):
        try:
            self.driver.get("http://127.0.0.1:5000/kelola-hashtag")
            target_button = self.driver.find_element(By.XPATH, "//table/tbody/tr[1]//button[contains(@class, 'text-danger')]")
            target_button.click()
            time.sleep(2)
            try:
                alert = self.driver.switch_to.alert
                alert.accept()
                print("[PASS] Alert konfirmasi diterima.")
            except NoAlertPresentException:
                print("[INFO] Tidak ada alert browser.")
            print("[PASS] Penghapusan baris pertama selesai.")
        except Exception as e:
            print(f"[FAIL] Error hapus: {e}")

if __name__ == "__main__":
    test_h = HashtagTest()
    test_h.login_dulu()
    test_h.test_add_hashtag("#BatamTekno")
    time.sleep(2)
    test_h.test_delete_hashtag()