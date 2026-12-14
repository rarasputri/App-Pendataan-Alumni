from manajemen_data import ManajemenData

class Menu:
    def __init__(self):
        self.manajemen = ManajemenData()
    def menu_utama(self):
        while True:
            print("==== ALUMNI TRACK ====")
            print("1. Kelola Alumni")
            print("2. Kelola Lowongan")
            print("3. Cari Data")
            print("4. Keluar")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.menu_alumni()
            elif pilihan == "2":
                self.menu_lowongan()
            elif pilihan == "3":
                self.menu_cari()
            elif pilihan == "4":
                print("Terima kasih telah menggunakan Alumni Track!")
                break
            else:
                print("Pilihan tidak valid.")
    def menu_alumni(self):
        while True:
            print("==== KELOLA ALUMNI ====")
            print("1. Tambah Alumni")
            print("2. Tampilkan Alumni")
            print("3. Ubah Alumni")
            print("4. Hapus Alumni")
            print("5. Kembali ke Menu Utama")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.manajemen.tambah_alumni()
            elif pilihan == "2":
                self.manajemen.tampilkan_alumni()
            elif pilihan == "3":
                self.manajemen.ubah_alumni()
            elif pilihan == "4":
                self.manajemen.hapus_alumni()
            elif pilihan == "5":
                break
            else:
                print("Pilihan tidak valid.")
    def menu_lowongan(self):
        while True:
            print("==== KELOLA LOWONGAN ====")
            print("1. Tambah Lowongan")
            print("2. Tampilkan Lowongan")
            print("3. Kembali ke Menu Utama")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.manajemen.tambah_lowongan()
            elif pilihan == "2":
                self.manajemen.tampilkan_lowongan()
            elif pilihan == "3":
                break
            else:
                print("Pilihan tidak valid.")
    def menu_cari(self):
        while True:
            print("==== CARI DATA ====")
            print("1. Cari Alumni")
            print("2. Cari Lowongan")
            print("3. Kembali ke Menu Utama")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                kata_kunci = input("Masukkan NIM atau Nama Alumni: ")
                self.manajemen.cari_alumni(kata_kunci)
            elif pilihan == "2":
                kode = input("Masukkan Kode Lowongan: ")
                self.manajemen.cari_lowongan(kode)
            elif pilihan == "3":
                break
            else:
                print("Pilihan tidak valid.")