"""Titik masuk program: jalankan dengan `python main.py`."""

from config import DAFTAR_MENU
from logika import muat_data_contoh
from menu import (menu_bunga, menu_cari, menu_hapus, menu_laporan,
                  menu_penarikan, menu_riwayat, menu_setoran, menu_tambah,
                  menu_tampil, menu_ubah, menu_urut)
from util import input_rentang, input_ya_tidak, jeda, tampilkan_menu

# Nomor pilihan menu -> fungsi yang dijalankan (12 = Keluar).
HANDLER_MENU = {
    1: menu_tambah,
    2: menu_tampil,
    3: menu_ubah,
    4: menu_hapus,
    5: menu_cari,
    6: menu_urut,
    7: menu_setoran,
    8: menu_penarikan,
    9: menu_riwayat,
    10: menu_bunga,
    11: menu_laporan,
}


def main():
    print("Selamat datang di Sistem Tabungan Sederhana")
    data = {}
    if input_ya_tidak("Muat data contoh untuk demonstrasi?"):
        data = muat_data_contoh()
        print(f"  [OK] {len(data)} rekening contoh dimuat.")

    berjalan = True
    while berjalan:
        tampilkan_menu()
        pilihan = input_rentang("Pilih Menu: ", 1, len(DAFTAR_MENU))

        handler = HANDLER_MENU.get(pilihan)
        if handler is None:
            berjalan = False
        else:
            handler(data)

        if berjalan:
            jeda()

    print("Terima kasih telah menggunakan Sistem Tabungan. Sampai jumpa")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("Program dihentikan oleh pengguna.")
