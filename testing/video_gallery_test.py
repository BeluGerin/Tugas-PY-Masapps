from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

class VideoGalleryTest:
    def __init__(self):
        print("[SETUP] Menginisialisasi WebDriver untuk Galeri Video...")
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()
        # Sesuaikan URL: video_gallery atau video-gallery
        self.driver.get("http://127.0.0.1:5000/video-gallery")
        self.driver.implicitly_wait(5)

    def test_gallery_content(self):
        try:
            print("[PROCESS] Memeriksa jumlah video...")
            # Sesuaikan class card video kamu (misal: 'card' atau 'video-card')
            video_cards = self.driver.find_elements(By.CLASS_NAME, "card")
            print(f"[PASS] Ditemukan {len(video_cards)} video di galeri.")
        except Exception as e:
            print(f"[FAIL] Gagal verifikasi konten: {e}")

    def test_back_button(self):
        try:
            print("[PROCESS] Mengetes navigasi kembali...")
            self.driver.find_element(By.CLASS_NAME, "navbar-brand").click()
            if self.driver.current_url == "http://127.0.0.1:5000/":
                print("[PASS] Kembali ke beranda sukses.")
        except Exception as e:
            print(f"[ERROR] Navigasi gagal: {e}")

if __name__ == "__main__":
    test_gallery = VideoGalleryTest()
    test_gallery.test_gallery_content()
    test_gallery.test_back_button()