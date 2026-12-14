class Alumni:
    def __init__(self, nim, nama, tahun_lulus, status):
        self.nim = nim
        self.nama = nama
        self.tahun_lulus = tahun_lulus
        self.status = status

    def tampilkan_data(self):
        print("\n=== DATA ALUMNI ===")
        print(f"NIM              : {self.nim}")
        print(f"Nama             : {self.nama}")
        print(f"Tahun Lulus      : {self.tahun_lulus}")
        print(f"Status Pekerjaan : {self.status}")


class Lowongan:
    def __init__(self, kode, posisi, perusahaan, batas_lamaran):
        self.kode = kode
        self.posisi = posisi
        self.perusahaan = perusahaan
        self.batas_lamaran = batas_lamaran

    def tampilkan_lowongan(self):
        print("\n=== DATA LOWONGAN ===")
        print(f"Kode          : {self.kode}")
        print(f"Posisi        : {self.posisi}")
        print(f"Perusahaan    : {self.perusahaan}")
        print(f"Batas Lamaran : {self.batas_lamaran}")