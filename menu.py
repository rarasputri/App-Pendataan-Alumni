from manajemen_data import ManajemenData


class Menu:
    def __init__(self):
        self.manajemen = ManajemenData()

    # ================= MENU UTAMA =================

    def menu_utama(self):
        while True:
            print("\n==== ALUMNI TRACK ====")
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

    # ================= MENU ALUMNI =================

    def menu_alumni(self):
        while True:
            print("\n==== KELOLA ALUMNI ====")
            print("1. Tambah Alumni")
            print("2. Tampilkan Alumni")
            print("3. Ubah Alumni")
            print("4. Hapus Alumni")
            print("5. Kembali ke Menu Utama")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                nim = input("Masukkan NIM: ")
                nama = input("Masukkan Nama: ")
                tahun = input("Masukkan Tahun Lulus: ")
                status = input("Masukkan Status Pekerjaan: ")

                berhasil, pesan = self.manajemen.tambah_alumni(
                    nim, nama, tahun, status
                )
                print(pesan)

            elif pilihan == "2":
                data = self.manajemen.tampilkan_alumni()

                if not data:
                    print("Belum ada data alumni.")
                else:
                    for alumni in data:
                        alumni.tampilkan_data()

            elif pilihan == "3":
                nim = input("Masukkan NIM alumni: ")
                nama = input("Nama baru (kosongkan jika tetap): ")
                tahun = input("Tahun lulus baru (kosongkan jika tetap): ")
                status = input("Status baru (kosongkan jika tetap): ")

                berhasil, pesan = self.manajemen.ubah_alumni(
                    nim, nama, tahun, status
                )
                print(pesan)

            elif pilihan == "4":
                nim = input("Masukkan NIM yang akan dihapus: ")

                berhasil, pesan = self.manajemen.hapus_alumni(nim)
                print(pesan)

            elif pilihan == "5":
                break

            else:
                print("Pilihan tidak valid.")

    # ================= MENU LOWONGAN =================

    def menu_lowongan(self):
        while True:
            print("\n==== KELOLA LOWONGAN ====")
            print("1. Tambah Lowongan")
            print("2. Tampilkan Lowongan")
            print("3. Kembali ke Menu Utama")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                kode