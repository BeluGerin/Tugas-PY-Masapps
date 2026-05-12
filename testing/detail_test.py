from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

class DetailBeritaTest:
    def __init__(self, berita_id):
        print(f"[SETUP] Membuka Halaman Detail Berita ID: {berita_id}...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        
        # URL SESUAI PERMINTAAN: http://127.0.0.1:5000/berita/{nomor}
        self.driver.get(f"http://127.0.0.1:5000/berita/{berita_id}")
        self.driver.implicitly_wait(5)

    def test_submit_comment(self, nama, komentar):
        """Mengisi form komentar dan mengirimnya."""
        try:
            # Cek apakah form komentar ada di halaman tersebut
            print(f"[PROCESS] Mencari form komentar di berita...")
            
            # Mengisi field nama dan isi komentar
            self.driver.find_element(By.NAME, "nama").send_keys(nama)
            self.driver.find_element(By.NAME, "isi").send_keys(komentar)
            
            print(f"[ACTION] Mengirim komentar sebagai: '{nama}'")
            time.sleep(2) # Jeda visual untuk observasi
            
            # Klik tombol submit
            # Gunakan XPath jika tombol tidak punya ID/Class unik
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            
            time.sleep(2)
            print("[PASS] Komentar berhasil dikirim!")
            
        except Exception as e:
            print(f"[FAIL] Gagal mengirim komentar. Pastikan elemen 'nama' dan 'isi' benar. Error: {e}")

    def close(self):
        self.driver.quit()

if __name__ == "__main__":
    # Pilih salah satu nomor berita yang ada di sistem
    test_detail = DetailBeritaTest(berita_id=5) 
    
    test_detail.test_submit_comment(
        nama="Elvan Tester", 
        komentar="Tes komentar otomatis pada route /berita/1 berhasil!"
    )
    
    print("[INFO] Pengujian Detail Berita Selesai.")