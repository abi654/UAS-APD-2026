# Titik masuk program Sistem Tabungan Sederhana: jalankan dengan `python main.py`.

from config import DAFTAR_MENU
from logika import muat_data_contoh
from menu import (
    menu_bunga,
    menu_cari,
    menu_hapus,
    menu_laporan,
    menu_penarikan,
    menu_riwayat,
    menu_setoran,
    menu_tambah,
    menu_tampil,
    menu_ubah,
    menu_urut,
)
from util import (
    bersihkan_layar,
    input_rentang,
    input_ya_tidak,
    jeda,
    tampilkan_menu,
)


# Kamus penghubung antara nomor pilihan menu dan fungsi yang dijalankan.
# Nomor 12 (Keluar) sengaja tidak dimasukkan, karena Keluar menghentikan loop.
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


# Fungsi utama yang menjalankan seluruh program.
# Urutannya: sapaan, tawaran memuat data contoh, lalu loop menu utama.
# Di dalam loop, pilihan pengguna dicari di HANDLER_MENU. Kalau tidak
# ditemukan (hasilnya None), berarti pengguna memilih Keluar dan loop berhenti.
# Setelah tiap fitur selesai, program menunggu ENTER sebelum layar dibersihkan.
def main():
    bersihkan_layar()
    print("Selamat datang di Sistem Tabungan Sederhana\n")

    data = {}
    if input_ya_tidak("Muat data contoh untuk demonstrasi?"):
        data = muat_data_contoh()
        print(f"  [OK] {len(data)} rekening contoh dimuat.")
        jeda("Tekan ENTER untuk membuka menu...")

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

    bersihkan_layar()
    print("Terima kasih telah menggunakan Sistem Tabungan. Sampai jumpa!")


# Blok ini hanya berjalan kalau file dijalankan langsung (python main.py).
# Kalau pengguna menekan Ctrl+C atau input terputus, program berhenti dengan
# sopan tanpa menampilkan pesan error.
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan oleh pengguna.")


#MANTAP