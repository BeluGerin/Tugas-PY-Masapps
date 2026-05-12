from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time
import os
import re # Diperlukan untuk membaca pola angka

class AddDataTest:
    def __init__(self):
        """Inisialisasi browser dan alur Login otomatis."""
        print("[SETUP] Menginisialisasi WebDriver...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def solve_captcha(self):
        """Membaca teks di layar, mencari soal 'angka + angka', dan menghitungnya."""
        try:
            # Ambil seluruh teks dari halaman login
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            # Cari pola seperti "5 + 7"
            match = re.search(r"(\d+)\s*\+\s*(\d+)", page_text)
            
            if match:
                angka1 = int(match.group(1))
                angka2 = int(match.group(2))
                hasil = angka1 + angka2
                print(f"[INFO] Bot mendeteksi CAPTCHA: {angka1} + {angka2} = {hasil}")
                return str(hasil)
            else:
                print("[WARNING] Soal CAPTCHA tidak ditemukan, mencoba input manual...")
                return None
        except Exception as e:
            print(f"[ERROR] Gagal membaca CAPTCHA: {e}")
            return None

    def login_dulu(self):
        """Melakukan login otomatis sepenuhnya."""
        print("[PROCESS] Membuka halaman Login...")
        self.driver.get("http://127.0.0.1:5000/login")
        
        # Isi username dan password (Ganti sesuai password kamu)
        self.driver.find_element(By.NAME, "username").send_keys("admin")
        self.driver.find_element(By.NAME, "password").send_keys("password123")
        
        # PROSES AUTO-SOLVE CAPTCHA
        captcha_answer = self.solve_captcha()
        
        if captcha_answer:
            self.driver.find_element(By.NAME, "captcha").send_keys(captcha_answer)
            print(f"[PROCESS] Menginput hasil CAPTCHA otomatis: {captcha_answer}")
        else:
            # Jika bot gagal baca, dia akan minta bantuanmu di terminal
            ans = input("Bot gagal baca CAPTCHA. Tolong ketik angka CAPTCHA-nya di sini: ")
            self.driver.find_element(By.NAME, "captcha").send_keys(ans)
        
        # Klik Login
        self.driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2) 

    def fill_form(self, judul, penulis, konten, file_name, kategori_index=1):
        """Masuk ke halaman /add-data dan isi form secara otomatis."""
        try:
            print(f"[PROCESS] Mengakses halaman Tambah Berita...")
            self.driver.get("http://127.0.0.1:5000/add-data")
            
            print(f"[PROCESS] Mengisi berita: {judul}")
            self.driver.find_element(By.ID, "judul").send_keys(judul)
            self.driver.find_element(By.ID, "penulis").send_keys(penulis)
            self.driver.find_element(By.ID, "konten").send_keys(konten)

            # Upload File
            file_path = os.path.abspath(file_name)
            if os.path.exists(file_path):
                self.driver.find_element(By.NAME, "gambar").send_keys(file_path)
                print(f"[INFO] File diunggah: {file_name}")

            # Pilih Kategori
            dropdown = Select(self.driver.find_element(By.NAME, "id_kategori"))
            dropdown.select_by_index(kategori_index)

            # Pilih Hashtag
            hashtags = self.driver.find_elements(By.NAME, "hashtags")
            for i in range(min(2, len(hashtags))):
                hashtags[i].click()

            print("[WAIT] Jeda 3 detik untuk observasi...")
            time.sleep(3) 
            
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            print("[PASS] Form berhasil disubmit.")

        except Exception as e:
            print(f"[FAIL] Terjadi kesalahan: {e}")

    def verify_success(self):
        time.sleep(2)
        if "dashboard" in self.driver.current_url.lower():
            print("\n[SUCCESS] DATA BERHASIL DITAMBAHKAN OTOMATIS!")
        else:
            print("[WARNING] Gagal ke Dashboard. Cek apakah login/captcha salah.")

if __name__ == "__main__":
    test_add = AddDataTest()

    test_add.login_dulu() 
    
    test_add.fill_form(
        judul="Inovasi IT di Batam 2026",
        penulis="Elvan Li",
        konten="Otomatisasi pengujian integrasi menggunakan Selenium pada aplikasi BatamInfo.",
        file_name="test_image.jpg" 
    )
    
    test_add.verify_success()