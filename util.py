"""Fungsi bantu: format, tampilan, dan input dengan validasi."""

from datetime import datetime

from config import DAFTAR_MENU, LEBAR_GARIS


# =
# FORMAT

def format_rupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")


def waktu_sekarang():
    return datetime.now().strftime("%d-%m-%Y %H:%M")


# =
# TAMPILAN

def garis(simbol="="):
    print(simbol * LEBAR_GARIS)


def judul(teks):
    print()
    garis()
    print(teks.center(LEBAR_GARIS))
    garis()


def jeda():
    input("Tekan ENTER untuk kembali ke menu...")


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


def tampilkan_menu():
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


# =
# INPUT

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


def input_ya_tidak(pesan):
    while True:
        jawab = input(f"{pesan} (y/n): ").strip().lower()
        if jawab in ("y", "ya"):
            return True
        elif jawab in ("n", "t", "tidak"):
            return False
        print("  Jawab dengan y atau n.")


def pilih_rekening(data):
    if len(data) == 0:
        print("   Belum ada rekening tersimpan.")
        return None
    kode = input("Masukkan nomor rekening (contoh TB001): ").strip().upper()
    if kode in data:
        return kode
    print(f"   Rekening {kode} tidak ditemukan.")
    return None
