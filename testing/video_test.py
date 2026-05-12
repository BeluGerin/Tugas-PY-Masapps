from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class VideoTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Tambah Video...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def solve_captcha(self):
        """Membaca teks di layar dan menghitung hasil CAPTCHA otomatis."""
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            if match:
                hasil = int(match.group(1)) + int(match.group(2))
                print(f"[INFO] CAPTCHA Terdeteksi: {match.group(0)} = {hasil}")
                return str(hasil)
            return None
        except:
            return None

    def login_dulu(self):
        """Melakukan login otomatis sebelum masuk ke halaman tambah video."""
        print("[PROCESS] Melakukan Login Admin...")
        self.driver.get("http://127.0.0.1:5000/login")
        
        # Isi kredensial (Sesuaikan password kamu)
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        
        # Selesaikan Captcha
        captcha_ans = self.solve_captcha()
        if captcha_ans:
            self.driver.find_element(By.NAME, "captcha").send_keys(captcha_ans)
        
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2) # Tunggu login selesai

    def test_add_video_success(self, judul, yt_id, ket):
        """Menguji pengisian form tambah video."""
        try:
            # Pastikan route URL sesuai (add_video atau add-video)
            self.driver.get("http://127.0.0.1:5000/add-video")
            print(f"[PROCESS] Mengisi data video: {judul}")
            
            self.driver.find_element(By.NAME, "judul").send_keys(judul)
            self.driver.find_element(By.NAME, "youtube_id").send_keys(yt_id)
            self.driver.find_element(By.NAME, "keterangan").send_keys(ket)
            
            print("[WAIT] Jeda 3 detik untuk observasi...")
            time.sleep(3) # Saatnya ambil screenshot!
            
            # Klik Simpan
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            
            time.sleep(2)
            if "dashboard" in self.driver.current_url.lower() or "video" in self.driver.current_url.lower():
                print("[PASS] Video berhasil ditambahkan secara otomatis.")
            else:
                print("[WARNING] Cek apakah ada error validasi di browser.")

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan: {e}")

if __name__ == "__main__":
    test_vid = VideoTest()
    
    # 1. Login Dulu
    test_vid.login_dulu()
    
    # 2. Jalankan Test
    test_vid.test_add_video_success(
        "Tutorial Selenium Python", 
        "dQw4w9WgXcQ", 
        "Video panduan dasar otomasi web menggunakan Selenium."
    )