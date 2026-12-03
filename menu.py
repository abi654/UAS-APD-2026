# Semua menu interaktif (lapisan antarmuka): tampilan dan alur tanya-jawab.

from config import JENIS_TRANSAKSI, SETORAN_AWAL_MINIMAL
from logika import (
    buat_rekening,
    cari_rekening,
    daftar_kandidat_bunga,
    hitung_laporan,
    proses_penarikan,
    proses_setoran,
    terapkan_bunga,
    urutkan_daftar,
)
from util import (
    format_rupiah,
    garis,
    input_angka,
    input_nama,
    input_rentang,
    input_ya_tidak,
    judul,
    pilih_rekening,
    tampilkan_tabel,
)


# ============================================================
# MENU REKENING
# ============================================================

# Menu 1: menambah rekening nasabah baru.
# Pengguna mengisi nama dan setoran awal, lalu nomor rekening ditampilkan.
def menu_tambah(data):
    judul("TAMBAH REKENING")
    nama = input_nama("Nama nasabah          : ")
    setoran = input_angka(
        f"Setoran awal (min {format_rupiah(SETORAN_AWAL_MINIMAL)}): ",
        SETORAN_AWAL_MINIMAL)
    kode = buat_rekening(data, nama, setoran)
    print(f"\n  [OK] Rekening dibuat. Nomor rekening: {kode}")
    print(f"       Atas nama {nama}, saldo {format_rupiah(setoran)}")


# Menu 2: menampilkan semua rekening dalam bentuk tabel.
def menu_tampil(data):
    judul("DAFTAR REKENING NASABAH")
    tampilkan_tabel(list(data.items()))


# Menu 3: mengubah nama nasabah atau status aktif rekening.
# Kalau rekening tidak ditemukan, menu langsung selesai.
# Untuk status, tanda "not" membalik nilainya: aktif jadi nonaktif,
# dan nonaktif jadi aktif.
def menu_ubah(data):
    judul("UBAH DATA NASABAH")
    kode = pilih_rekening(data)
    if kode is None:
        return
    rek = data[kode]
    print(f"Nasabah: {rek['nama']} | Status: "
          f"{'Aktif' if rek['aktif'] else 'Nonaktif'}")
    print("1. Ubah nama nasabah")
    print("2. Aktifkan / nonaktifkan rekening")
    pilihan = input_rentang("Pilih (1-2): ", 1, 2)
    if pilihan == 1:
        nama_lama = rek["nama"]
        rek["nama"] = input_nama("Nama baru: ")
        print(f"  [OK] Nama diubah dari {nama_lama} menjadi {rek['nama']}.")
    else:
        rek["aktif"] = not rek["aktif"]
        status = "diaktifkan" if rek["aktif"] else "dinonaktifkan"
        print(f"  [OK] Rekening {kode} {status}.")


# Menu 4: menghapus rekening.
# Kalau masih ada saldo, pengguna diingatkan bahwa saldo akan dicairkan tunai.
# Rekening baru dihapus setelah pengguna menjawab yakin, supaya tidak
# terhapus karena salah pencet.
def menu_hapus(data):
    judul("HAPUS REKENING")
    kode = pilih_rekening(data)
    if kode is None:
        return
    rek = data[kode]
    print(f"Nasabah: {rek['nama']} | Saldo: {format_rupiah(rek['saldo'])}")
    if rek["saldo"] > 0:
        print(f"  Saldo {format_rupiah(rek['saldo'])} akan dicairkan tunai.")
    if input_ya_tidak("Yakin ingin menghapus rekening ini?"):
        del data[kode]
        print(f"  [OK] Rekening {kode} berhasil dihapus.")
    else:
        print("  Penghapusan dibatalkan.")


# Menu 5: mencari rekening dengan salah satu dari empat cara.
# Jawaban pengguna diubah menjadi kriteria dan kata kunci, lalu diteruskan
# ke fungsi cari_rekening. Hasilnya ditampilkan dalam tabel.
def menu_cari(data):
    judul("CARI REKENING")
    print("1. Nomor rekening   3. Rentang saldo")
    print("2. Nama nasabah     4. Status (aktif/nonaktif)")
    pilihan = input_rentang("Cari berdasarkan (1-4): ", 1, 4)
    if pilihan == 1:
        kriteria = "kode"
        kata_kunci = input("Nomor rekening: ").strip()
    elif pilihan == 2:
        kriteria = "nama"
        kata_kunci = input("Sebagian/seluruh nama: ").strip()
    elif pilihan == 3:
        kriteria = "saldo"
        bawah = input_angka("Saldo minimal (Rp): ", 0)
        atas = input_angka("Saldo maksimal (Rp): ", bawah)
        kata_kunci = (bawah, atas)
    else:
        kriteria = "status"
        kata_kunci = input_ya_tidak("Tampilkan rekening yang aktif?")
    hasil = cari_rekening(data, kriteria, kata_kunci)
    print(f"\nDitemukan {len(hasil)} rekening:")
    tampilkan_tabel(hasil)


# Menu 6: mengurutkan rekening lalu menampilkannya.
# Nomor pilihan diubah menjadi nama kunci urutan lewat tuple.
# Pilihan arah 2 berarti urutan menurun (besar ke kecil atau Z ke A).
def menu_urut(data):
    judul("URUTKAN REKENING")
    print("Urutkan berdasarkan:")
    print("1. Nomor rekening   3. Saldo")
    print("2. Nama nasabah     4. Jumlah transaksi")
    pilihan = input_rentang("Pilih (1-4): ", 1, 4)
    kunci = ("kode", "nama", "saldo", "transaksi")[pilihan - 1]
    print("1. Naik (kecil -> besar / A -> Z)")
    print("2. Turun (besar -> kecil / Z -> A)")
    arah = input_rentang("Pilih arah (1-2): ", 1, 2)
    terurut = urutkan_daftar(list(data.items()), kunci, arah == 2)
    print()
    tampilkan_tabel(terurut)


# ============================================================
# MENU TRANSAKSI
# ============================================================

# Menu 7: menyetor uang ke sebuah rekening.
# Fungsi proses_setoran memberi tahu berhasil atau tidak beserta pesannya,
# lalu pesan itu ditampilkan ke pengguna.
def menu_setoran(data):
    judul("SETORAN TUNAI")
    kode = pilih_rekening(data)
    if kode is None:
        return
    rek = data[kode]
    print(f"Nasabah: {rek['nama']} | Saldo: {format_rupiah(rek['saldo'])}")
    jumlah = input_angka("Jumlah setoran (Rp): ")
    berhasil, pesan = proses_setoran(rek, jumlah)
    if berhasil:
        print(f"  [OK] {pesan} Saldo baru: {format_rupiah(rek['saldo'])}")
    else:
        print(f"   {pesan}")


# Menu 8: menarik uang dari sebuah rekening.
# Caranya sama seperti setoran, tetapi memakai proses_penarikan yang juga
# mengecek saldo minimal yang harus tersisa.
def menu_penarikan(data):
    judul("PENARIKAN TUNAI")
    kode = pilih_rekening(data)
    if kode is None:
        return
    rek = data[kode]
    print(f"Nasabah: {rek['nama']} | Saldo: {format_rupiah(rek['saldo'])}")
    jumlah = input_angka("Jumlah penarikan (Rp): ")
    berhasil, pesan = proses_penarikan(rek, jumlah)
    if berhasil:
        print(f"  [OK] {pesan} Saldo baru: {format_rupiah(rek['saldo'])}")
    else:
        print(f"   {pesan}")


# Menu 9: menampilkan riwayat transaksi satu rekening.
# Pengguna boleh memilih satu jenis transaksi saja, atau menekan ENTER untuk
# menampilkan semuanya. Jenis yang tidak dikenal dianggap sebagai "semua".
# Di bawah tabel ditampilkan berapa transaksi yang tampil dari seluruhnya.
def menu_riwayat(data):
    judul("RIWAYAT TRANSAKSI")
    kode = pilih_rekening(data)
    if kode is None:
        return
    rek = data[kode]
    print(f"Nasabah: {rek['nama']} ({kode}) | Dibuka: {rek['tgl_buka']}")
    filter_jenis = input("Filter jenis SETORAN/PENARIKAN/BUNGA "
                         "(ENTER = semua): ").strip().upper()
    if filter_jenis != "" and filter_jenis not in JENIS_TRANSAKSI:
        print("   Jenis tidak dikenal, menampilkan semua transaksi.")
        filter_jenis = ""
    print(f"\n{'No':<3} {'Waktu':<16} {'Jenis':<10} "
          f"{'Jumlah':>14} {'Saldo Akhir':>16}")
    garis("-")
    tampil = 0
    for trx in rek["riwayat"]:
        if filter_jenis == "" or trx["jenis"] == filter_jenis:
            print(f"{trx['no']:<3} {trx['waktu']:<16} {trx['jenis']:<10} "
                  f"{format_rupiah(trx['jumlah']):>14} "
                  f"{format_rupiah(trx['saldo_akhir']):>16}")
            tampil += 1
    garis("-")
    print(f"Menampilkan {tampil} dari {len(rek['riwayat'])} transaksi.")


# Menu 10: menghitung bunga bulanan lalu menambahkannya kalau pengguna setuju.
# Pertama ditampilkan tabel perkiraan bunga tiap rekening aktif beserta
# totalnya. Saldo baru berubah kalau pengguna menjawab ya.
def menu_bunga(data):
    judul("HITUNG BUNGA BULANAN")
    kandidat = daftar_kandidat_bunga(data)
    if len(kandidat) == 0:
        print("  Tidak ada rekening aktif.")
        return
    print(f"{'Kode':<6} {'Nama':<20} {'Saldo':>16} {'Bunga/thn':>9} "
          f"{'Bunga/bln':>12}")
    garis("-")
    total_bunga = 0
    for kode, rek, suku, bunga in kandidat:
        print(f"{kode:<6} {rek['nama'][:20]:<20} "
              f"{format_rupiah(rek['saldo']):>16} {suku * 100:>8.1f}% "
              f"{format_rupiah(bunga):>12}")
        total_bunga += bunga
    garis("-")
    print(f"Total bunga yang akan dibayarkan: {format_rupiah(total_bunga)}")
    if input_ya_tidak("Tambahkan bunga ke seluruh rekening aktif?"):
        terapkan_bunga(kandidat)
        print("  [OK] Bunga bulanan berhasil ditambahkan.")
    else:
        print("  Proses bunga dibatalkan.")


# ============================================================
# MENU LAPORAN
# ============================================================

# Menu 11: menampilkan ringkasan lengkap kondisi tabungan.
# Rekening diurutkan dari saldo terbesar, sehingga data paling atas adalah
# saldo tertinggi dan data paling bawah adalah saldo terendah.
# Bagian "3 saldo terbesar" memakai [:3] untuk mengambil tiga data teratas.
# Laporan terdiri dari ringkasan rekening, ringkasan transaksi, sebaran saldo,
# pola nasabah (operasi himpunan), dan tiga saldo terbesar.
def menu_laporan(data):
    judul("LAPORAN TABUNGAN")
    if len(data) == 0:
        print("  Belum ada data untuk dilaporkan.")
        return
    r = hitung_laporan(data)
    terurut = urutkan_daftar(list(data.items()), "saldo", True)
    kode_max, rek_max = terurut[0]
    kode_min, rek_min = terurut[-1]

    print("RINGKASAN REKENING")
    print(f"  Jumlah rekening      : {r['jumlah_rekening']} "
          f"({r['aktif']} aktif, {r['nonaktif']} nonaktif)")
    print(f"  Total saldo          : {format_rupiah(r['total_saldo'])}")
    print("  Rata-rata saldo      : "
          f"{format_rupiah(int(round(r['rata_saldo'])))}")
    print(f"  Saldo tertinggi      : {format_rupiah(rek_max['saldo'])} "
          f"({rek_max['nama']}, {kode_max})")
    print(f"  Saldo terendah       : {format_rupiah(rek_min['saldo'])} "
          f"({rek_min['nama']}, {kode_min})")

    print("\nRINGKASAN TRANSAKSI")
    print(f"  Jumlah transaksi     : {r['jumlah_transaksi']}")
    print(f"  Total setoran        : {format_rupiah(r['total_setoran'])}")
    print(f"  Total penarikan      : {format_rupiah(r['total_penarikan'])}")
    print(f"  Total bunga          : {format_rupiah(r['total_bunga'])}")

    print("\nSEBARAN SALDO")
    for label, jumlah in r["sebaran"].items():
        print(f"  {label:<24}: {jumlah} rekening")

    print("\nPOLA NASABAH (operasi himpunan)")
    print(f"  Hanya menabung       : {', '.join(r['hanya_menabung']) or '-'}")
    print(f"  Pernah setor & tarik : {', '.join(r['setor_dan_tarik']) or '-'}")

    print("\n3 SALDO TERBESAR")
    for peringkat, (kode, rek) in enumerate(terurut[:3], start=1):
        print(f"  {peringkat}. {rek['nama'][:20]:<20} "
              f"{format_rupiah(rek['saldo']):>16}  ({kode})")