from locust import HttpUser, task, between

class BatamInfoUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def akses_beranda(self):
        self.client.get("/")

    @task(1)
    def akses_video(self):
        self.client.get("/video-gallery")

    @task(2)
    def detail_berita(self):
        berita_id = [1, 2, 3]
        for id in berita_id:
            self.client.get(f"/berita/{id}", name="/berita/[id]")

    @task(1)
    def halaman_login(self):
        self.client.get("/login")

    @task(1)
    def kirim_komentar(self):
        payload = {
            "berita_id": "1",
            "nama": "User Pengetes",
            "isi": "Wah, info yang sangat menarik untuk warga Batam!"
        }
        self.client.post("/tambah-komentar", data=payload)
