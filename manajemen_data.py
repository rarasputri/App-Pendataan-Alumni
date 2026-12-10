from model import Alumni, Lowongan
class ManajemenData:
    def __init__(self):
        self.data_alumni = {}
        self.data_lowongan = {}
    def tambah_alumni(self, nim, nama, tahun_lulus, status):
        nim, nama, status = nim.strip(), nama.strip(), status.strip()
        tahun_lulus = str(tahun_lulus).strip()
        if not all([nim, nama, tahun_lulus, status]):
            return False, "Semua field harus diisi."
        if nim in self.data_alumni:
            return False, "NIM sudah terdaftar."
        if not self._tahun_valid(tahun_lulus):
            return False, "Tahun lulus harus 4 digit angka."
        self.data_alumni[nim] = Alumni(nim, nama, int(tahun_lulus), status)
        return True, "Data alumni berhasil ditambahkan."
    def tampilkan_alumni(self):
        return list(self.data_alumni.values())
    def cari_alumni(self, kata_kunci):
        kata = kata_kunci.strip().lower()
        if not kata:
            return []
        return [a for a in self.data_alumni.values() if kata == a.nim.lower() or kata in a.nama.lower()]
    def ubah_alumni(self, nim, nama=None, tahun_lulus=None, status=None):
        alumni = self.data_alumni.get(nim.strip())
        if alumni is None:
            return False, "Alumni dengan NIM tersebut tidak dapat ditemukan."
        tahun_lulus = str(tahun_lulus).strip()
        if tahun_lulus and not self._tahun_valid(tahun_lulus):
            return False, "Tahun lulus harus 4 digit angka."
        if nama.strip():
            alumni.nama = nama.strip()
        if tahun_lulus:
            alumni.tahun_lulus = int(tahun_lulus)
        if status.strip():
            alumni.status = status.strip()
        return True, "Data alumni berhasil diperbarui."
    def hapus_alumni(self, nim):
        if self.data_alumni.pop(nim.strip(), None) is None:
            return False, "NIM tidak ditemukan."
        return True, "Data alumni berhasil dihapus."
    def tambah_lowongan(self, kode, posisi, perusahaan, lokasi, deskripsi):
        kode = kode.strip().upper()
        posisi, perusahaan = posisi.strip(), perusahaan.strip()
        batas_lamaran = batas_lamaran.strip()
        if not all([kode, posisi, perusahaan, batas_lamaran]):
            return False, "Semua data wajib diisi."
        if kode in self.data_lowongan:
            return False, "Kode lowongan sudah terdaftar."
        self.data_lowongan[kode] = Lowongan(kode, posisi, perusahaan, batas_lamaran)
        return True, "Data lowongan berhasil ditambahkan."
    def tampilkan_lowongan(self):
        return list(self.data_lowongan.values())
    def cari_lowongan(self, kata_kunci):
        kata = kata_kunci.strip().lower()
        if not kata:
            return []
        return [l for l in self.data_lowongan.values() if kata == l.kode.lower() or kata in l.posisi.lower()]
    @staticmethod
    def _tahun_valid(tahun):
        return tahun.isdigit() and len(tahun) == 4