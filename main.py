from manajemen_data import ManajemenData
from menu import Menu

def main():
    manajemen = ManajemenData()

    aplikasi = Menu(manajemen)

    aplikasi.tampilkan_menu()

if __name__ == "__main__":
    main()