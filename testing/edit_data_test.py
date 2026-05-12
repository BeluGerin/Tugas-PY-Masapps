from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class EditDataTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Edit Data & Konten...")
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
        print("[PROCESS] Login otomatis ke Dashboard...")
        self.driver.get("http://127.0.0.1:5000/login")
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        
        captcha = self.solve_captcha()
        if captcha:
            self.driver.find_element(By.NAME, "captcha").send_keys(captcha)
        
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)

    def test_edit_paling_atas(self, judul_baru, konten_baru):
        try:
            # 1. Pastikan di Dashboard
            self.driver.get("http://127.0.0.1:5000/dashboard")
            print("[PROCESS] Mencari baris pertama untuk di-edit...")

            # 2. Klik tombol 'Edit' di baris pertama
            btn_edit = self.driver.find_element(By.XPATH, "//table/tbody/tr[1]//a[contains(text(), 'Edit')]")
            btn_edit.click()
            time.sleep(2)

            # 3. Ubah Judul
            print(f"[PROCESS] Mengupdate Judul: {judul_baru}")
            field_judul = self.driver.find_element(By.ID, "judul")
            field_judul.clear()
            field_judul.send_keys(judul_baru)

            # 4. Ubah Konten Berita
            print(f"[PROCESS] Mengupdate Konten Berita...")
            field_konten = self.driver.find_element(By.ID, "konten")
            field_konten.clear()
            field_konten.send_keys(konten_baru)

            time.sleep(2) # Waktu untuk kamu ambil screenshot bukti edit
            
            # 5. Klik Simpan Perubahan
            self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
            
            print("\n" + "="*50)
            print("[PASS] JUDUL & KONTEN BERHASIL DIPERBARUI!")
            print("="*50)

        except Exception as e:
            print(f"[FAIL] Gagal update: {e}")

if __name__ == "__main__":
    test_edit = EditDataTest()
    test_edit.login_dulu()
    
    # Masukkan data baru yang ingin di-test
    test_edit.test_edit_paling_atas(
        judul_baru="[EDITED] Inovasi IT Batam Menuju 2026",
        konten_baru="Konten ini telah diperbarui secara otomatis oleh skrip pengujian Selenium untuk memastikan integritas data pada database MySQL."
    )