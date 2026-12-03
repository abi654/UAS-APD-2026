# Fungsi bantu: format tulisan, tampilan layar, dan input dengan validasi.

import os
from datetime import datetime

from config import DAFTAR_MENU, LEBAR_GARIS


# ============================================================
# FORMAT
# ============================================================

# Mengubah angka menjadi tulisan rupiah, contoh 50000 menjadi Rp 50.000.
# Angka diberi koma ribuan dulu, lalu komanya diganti titik.
def format_rupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")


# Mengambil tanggal dan jam saat ini, contoh 03-12-2026 06:38.
def waktu_sekarang():
    return datetime.now().strftime("%d-%m-%Y %H:%M")


# ============================================================
# TAMPILAN
# ============================================================

# Mengosongkan layar terminal supaya tampilan kembali bersih.
# Windows memakai perintah "cls", Linux dan Mac memakai "clear".
def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


# Mencetak satu baris garis pemisah sepanjang LEBAR_GARIS.
# Simbol garis bisa diganti, bawaannya tanda sama dengan.
def garis(simbol="="):
    print(simbol * LEBAR_GARIS)


# Mengosongkan layar, lalu mencetak judul fitur di tengah, diapit dua garis.
# Dipanggil di awal setiap fitur supaya layar mulai dari kosong.
def judul(teks):
    bersihkan_layar()
    print()
    garis()
    print(teks.center(LEBAR_GARIS))
    garis()


# Menahan layar sampai pengguna menekan ENTER.
# Berguna supaya hasil fitur sempat dibaca sebelum layar dibersihkan.
def jeda(pesan="Tekan ENTER untuk kembali ke menu..."):
    input(f"\n{pesan}")


# Mencetak daftar rekening dalam bentuk tabel.
# Kalau daftar kosong, hanya muncul pemberitahuan lalu fungsi berhenti.
# Tanda < berarti rata kiri, tanda > berarti rata kanan.
# Nama dipotong maksimal 22 huruf supaya kolom tetap lurus.
def tampilkan_tabel(daftar):
    if len(daftar) == 0:
        print("  Tidak ada data untuk ditampilkan.")
        return
    print(f"{'No':<3} {'Kode':<6} {'Nama':<22} {'Saldo':>16} {'Status':<8}")
    garis("-")
    for nomor, (kode, rek) in enumerate(daftar, start=1):
        status = "Aktif" if rek["aktif"] else "Nonaktif"
        print(f"{nomor:<3} {kode:<6} {rek['nama'][:22]:<22} "
              f"{format_rupiah(rek['saldo']):>16} {status:<8}")
    garis("-")
    print(f"Total {len(daftar)} rekening.")


# Mengosongkan layar, lalu mencetak menu utama dalam dua kolom.
# Separuh menu pertama di kiri, separuh sisanya di kanan.
# Dipanggil setiap kali program kembali ke menu utama.
def tampilkan_menu():
    bersihkan_layar()
    print()
    garis()
    print("SISTEM TABUNGAN SEDERHANA".center(LEBAR_GARIS))
    garis()
    separuh = len(DAFTAR_MENU) // 2
    for i in range(separuh):
        kiri = f"{i + 1:>2}. {DAFTAR_MENU[i]}"
        kanan = f"{i + 1 + separuh:>2}. {DAFTAR_MENU[i + separuh]}"
        print(f" {kiri:<32}{kanan}")
    garis()


# ============================================================
# INPUT
# ============================================================

# Meminta angka bulat dengan batas minimal, diulang terus sampai benar.
# Titik dan koma dibuang dulu supaya "50.000" tetap terbaca sebagai 50000.
# Kalau yang diketik bukan angka, muncul pesan lalu pengguna diminta lagi.
def input_angka(pesan, minimum=1):
    while True:
        teks = input(pesan).strip().replace(".", "").replace(",", "")
        try:
            angka = int(teks)
        except ValueError:
            print("   Input harus berupa angka bulat, contoh: 50000")
            continue
        if angka < minimum:
            print(f"   Nilai minimal {format_rupiah(minimum)}.")
            continue
        return angka


# Meminta angka yang berada di antara batas kecil dan besar.
# Diulang terus sampai pengguna mengetik angka yang sesuai.
def input_rentang(pesan, kecil, besar):
    while True:
        try:
            angka = int(input(pesan).strip())
        except ValueError:
            print(f"  Pilihan harus berupa angka {kecil}-{besar}.")
            continue
        if kecil <= angka <= besar:
            return angka
        print(f"   Pilihan harus di antara {kecil} dan {besar}.")


# Meminta nama nasabah yang valid: tidak kosong, hanya huruf, minimal 3 huruf.
# Spasi, titik, dan apostrof diabaikan saat mengecek huruf.
# Nama yang valid dikembalikan dengan huruf awal tiap kata berupa kapital.
def input_nama(pesan):
    while True:
        nama = input(pesan).strip()
        huruf_saja = nama.replace(" ", "").replace(".", "").replace("'", "")
        if nama == "":
            print("  Nama tidak boleh kosong.")
        elif not huruf_saja.isalpha():
            print("  Nama hanya boleh berisi huruf dan spasi.")
        elif len(huruf_saja) < 3:
            print("  Nama minimal 3 huruf.")
        else:
            return nama.title()


# Meminta jawaban ya atau tidak.
# Hasilnya True kalau jawabannya ya, dan False kalau tidak.
# Jawaban lain akan ditolak dan pengguna diminta mengulang.
def input_ya_tidak(pesan):
    while True:
        jawab = input(f"{pesan} (y/n): ").strip().lower()
        if jawab in ("y", "ya"):
            return True
        elif jawab in ("n", "t", "tidak"):
            return False
        print("  Jawab dengan y atau n.")


# Meminta nomor rekening lalu mengecek apakah rekeningnya ada.
# Hasilnya kode rekening kalau ketemu, atau None kalau gagal.
# Kalau belum ada rekening sama sekali, pengguna tidak perlu mengetik apa pun.
def pilih_rekening(data):
    if len(data) == 0:
        print("   Belum ada rekening tersimpan.")
        return None
    kode = input("Masukkan nomor rekening (contoh TB001): ").strip().upper()
    if kode in data:
        return kode
    print(f"   Rekening {kode} tidak ditemukan.")
    return None