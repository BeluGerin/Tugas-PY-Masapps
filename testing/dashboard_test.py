from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re # Tambahkan ini untuk Regex

class DashboardTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Dashboard...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def solve_captcha(self):
        """Bot membaca angka CAPTCHA otomatis menggunakan Regex."""
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            if match:
                hasil = int(match.group(1)) + int(match.group(2))
                print(f"[INFO] Bot mendeteksi CAPTCHA: {match.group(0)} = {hasil}")
                return str(hasil)
            return None
        except:
            return None

    def login_dulu(self):
        """Melakukan login OTOMATIS sepenuhnya tanpa ketik manual."""
        print("[PROCESS] Membuka halaman Login...")
        self.driver.get("http://127.0.0.1:5000/login")
        
        # Isi username dan password (Pastikan password benar)
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        
        # PROSES AUTO-SOLVE CAPTCHA
        captcha_ans = self.solve_captcha()
        if captcha_ans:
            self.driver.find_element(By.NAME, "captcha").send_keys(captcha_ans)
        
        self.driver.find_element(By.TAG_NAME, "button").click()
        print("[INFO] Login diklik, menunggu redirect ke Dashboard...")
        time.sleep(2)

    def test_delete_function(self):
        """Menguji tombol hapus pada baris pertama berita."""
        try:
            # Pastikan robot benar-benar sudah di dashboard
            if "dashboard" not in self.driver.current_url.lower():
                self.driver.get("http://127.0.0.1:5000/dashboard")

            print("[PROCESS] Mencoba menghapus berita pertama di tabel...")
            
            # Cari tombol Hapus (menggunakan Link Text)
            btn_hapus = self.driver.find_element(By.LINK_TEXT, "Hapus")
            btn_hapus.click()
            
            time.sleep(1) # Tunggu Alert muncul
            
            # Berinteraksi dengan Alert Konfirmasi Browser
            alert = self.driver.switch_to.alert
            print(f"[INFO] Pesan Konfirmasi Muncul: {alert.text}")
            
            time.sleep(2) # Jeda agar kamu bisa lihat/screenshot
            alert.accept() # Klik OK
            
            print("[PASS] Berhasil menghapus berita (Alert diterima).")
        except Exception as e:
            print(f"[FAIL] Fitur hapus gagal/Elemen tidak ditemukan. Error: {e}")

if __name__ == "__main__":
    test_dash = DashboardTest()
    
    # 1. Jalankan Login Otomatis (Regex)
    test_dash.login_dulu() 
    
    # 2. Jalankan Fungsi Hapus
    test_dash.test_delete_function()