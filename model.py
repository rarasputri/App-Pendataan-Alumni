class Alumni:
    def __init__(self, nim, nama, tahun_lulus, bidang_pekerjaan):
        self.data = {
            "nim": nim,
            "nama": nama,
            "tahun_lulus": tahun_lulus,
            "bidang_pekerjaan": bidang_pekerjaan
        }
    def tampilkan_data(self):
        print("===DATA ALUMNI===")
        print(f"NIM                 : {self.data['nim']}")
        print(f"Nama                : {self.data['nama']}")
        print(f"Tahun Lulus         : {self.data['tahun_lulus']}")
        print(f"Bidang Pekerjaan    : {self.data['bidang_pekerjaan']}")

class Lowongan:
    def __init__(self, kode, posisi, perusahaan, batas_lamaran):
        self.data = {
            "kode": kode,
            "posisi": posisi,
            "perusahaan": perusahaan,
            "batas_lamaran": batas_lamaran
        }

    def tampilkan_lowongan(self):
        print("===DATA LOWONGAN===")
        print(f"Kode                : {self.data['kode']}")
        print(f"Posisi              : {self.data['posisi']}")
        print(f"Perusahaan          : {self.data['perusahaan']}")
        print(f"Batas Lamaran       : {self.data['batas_lamaran']}")