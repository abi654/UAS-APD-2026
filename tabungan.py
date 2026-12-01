

from datetime import datetime


JENIS_TRANSAKSI = ("SETORAN", "PENARIKAN", "BUNGA")
DAFTAR_MENU = (
    "Tambah Rekening", "Tampilkan Rekening", "Ubah Data Nasabah",
    "Hapus Rekening", "Cari Rekening", "Urutkan Rekening",
    "Setoran", "Penarikan", "Riwayat Transaksi",
    "Hitung Bunga Bulanan", "Laporan Tabungan", "Keluar",
)

SETORAN_AWAL_MINIMAL = 50000   
SETORAN_MINIMAL = 10000        
SALDO_MINIMAL = 10000          
BATAS_TIER_1 = 1000000         
BATAS_TIER_2 = 10000000        
bagus = 66



def format_rupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")


def waktu_sekarang():
    return datetime.now().strftime("%d-%m-%Y %H:%M")


def garis(simbol="="):
    print(simbol * bagus)


def judul(teks):
    print()
    garis()
    print(teks.center(bagus))
    garis()


def jeda():
    input("Tekan ENTER untuk kembali ke menu...")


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


def buat_nomor_rekening(data):
    urutan = len(data) + 1
    kode = f"TB{urutan:03d}"
    while kode in data:
        urutan += 1
        kode = f"TB{urutan:03d}"
    return kode


def catat_transaksi(rekening, jenis, jumlah):
    rekening["riwayat"].append({
        "no": len(rekening["riwayat"]) + 1,
        "waktu": waktu_sekarang(),
        "jenis": jenis,
        "jumlah": jumlah,
        "saldo_akhir": rekening["saldo"],
    })


def proses_setoran(rekening, jumlah):
    if not rekening["aktif"]:
        return (False, "Rekening nonaktif, setoran ditolak.")
    if jumlah < SETORAN_MINIMAL:
        return (False, f"Setoran minimal {format_rupiah(SETORAN_MINIMAL)}.")
    rekening["saldo"] += jumlah
    catat_transaksi(rekening, "SETORAN", jumlah)
    return (True, "Setoran berhasil.")


def proses_penarikan(rekening, jumlah):
    if not rekening["aktif"]:
        return (False, "Rekening nonaktif, penarikan ditolak.")
    maksimal = max(rekening["saldo"] - SALDO_MINIMAL, 0)
    if jumlah > maksimal:
        return (False, "Saldo tidak cukup. Saldo mengendap "
                       f"{format_rupiah(SALDO_MINIMAL)}, maksimal penarikan "
                       f"{format_rupiah(maksimal)}.")
    rekening["saldo"] -= jumlah
    catat_transaksi(rekening, "PENARIKAN", jumlah)
    return (True, "Penarikan berhasil.")


def buat_rekening(data, nama, setoran_awal):
    kode = buat_nomor_rekening(data)
    data[kode] = {
        "nama": nama,
        "saldo": setoran_awal,
        "aktif": True,
        "tgl_buka": waktu_sekarang(),
        "riwayat": [],
    }
    catat_transaksi(data[kode], "SETORAN", setoran_awal)
    return kode


def tentukan_suku_bunga(saldo):
    if saldo < BATAS_TIER_1:
        return 0.02
    elif saldo < BATAS_TIER_2:
        return 0.03
    else:
        return 0.04


def hitung_bunga_bulanan(saldo):
    return int(round(saldo * tentukan_suku_bunga(saldo) / 12))


def cari_rekening(data, kriteria, kata_kunci):
    hasil = []
    for kode, rek in data.items():
        if kriteria == "kode":
            cocok = kode.lower() == kata_kunci.lower()
        elif kriteria == "nama":
            cocok = kata_kunci.lower() in rek["nama"].lower()
        elif kriteria == "saldo":
            batas_bawah, batas_atas = kata_kunci
            cocok = batas_bawah <= rek["saldo"] <= batas_atas
        elif kriteria == "status":
            cocok = rek["aktif"] == kata_kunci
        else:
            cocok = False
        if cocok:
            hasil.append((kode, rek))
    return hasil


def ambil_nilai_urut(item, kunci):
    kode, rek = item
    if kunci == "nama":
        return rek["nama"].lower()
    elif kunci == "saldo":
        return rek["saldo"]
    elif kunci == "transaksi":
        return len(rek["riwayat"])
    else:
        return kode


def urutkan_daftar(daftar, kunci, menurun=False):
    hasil = daftar[:]
    n = len(hasil)
    for i in range(n - 1):
        terpilih = i
        for j in range(i + 1, n):
            nilai_j = ambil_nilai_urut(hasil[j], kunci)
            nilai_terpilih = ambil_nilai_urut(hasil[terpilih], kunci)
            if menurun:
                lebih_baik = nilai_j > nilai_terpilih
            else:
                lebih_baik = nilai_j < nilai_terpilih
            if lebih_baik:
                terpilih = j
        if terpilih != i:
            hasil[i], hasil[terpilih] = hasil[terpilih], hasil[i]
    return hasil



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



def menu_tambah(data):
    judul("Tambah Rekening")
    nama = input_nama("Nama nasabah          : ")
    setoran = input_angka(
        f"Setoran awal (min {format_rupiah(SETORAN_AWAL_MINIMAL)}): ",
        SETORAN_AWAL_MINIMAL)
    kode = buat_rekening(data, nama, setoran)
    print(f"       Rekening dibuat. Nomor rekening: {kode}")
    print(f"       Atas nama {nama}, saldo {format_rupiah(setoran)}")


def menu_tampil(data):
    judul("DAFTAR REKENING NASABAH")
    tampilkan_tabel(list(data.items()))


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
    print(f"Ditemukan {len(hasil)} rekening:")
    tampilkan_tabel(hasil)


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



def menu_bunga(data):
    judul("HITUNG BUNGA BULANAN")
    kandidat = []
    for kode, rek in data.items():
        if rek["aktif"]:
            suku = tentukan_suku_bunga(rek["saldo"])
            bunga = hitung_bunga_bulanan(rek["saldo"])
            kandidat.append((kode, rek, suku, bunga))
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
        for kode, rek, suku, bunga in kandidat:
            if bunga > 0:
                rek["saldo"] += bunga
                catat_transaksi(rek, "BUNGA", bunga)
        print("    Bunga bulanan berhasil ditambahkan.")
    else:
        print("  Proses bunga dibatalkan.")



def hitung_laporan(data):
    ringkasan = {
        "jumlah_rekening": len(data), "aktif": 0, "nonaktif": 0,
        "total_saldo": 0, "total_setoran": 0, "total_penarikan": 0,
        "total_bunga": 0, "jumlah_transaksi": 0,
        "sebaran": {"Di bawah Rp 1 juta": 0,
                    "Rp 1 juta - Rp 10 juta": 0,
                    "Rp 10 juta ke atas": 0},
    }
    pernah_setor = set()   
    pernah_tarik = set()
    for kode, rek in data.items():
        if rek["aktif"]:
            ringkasan["aktif"] += 1
        else:
            ringkasan["nonaktif"] += 1
        ringkasan["total_saldo"] += rek["saldo"]

        if rek["saldo"] < BATAS_TIER_1:
            ringkasan["sebaran"]["Di bawah Rp 1 juta"] += 1
        elif rek["saldo"] < BATAS_TIER_2:
            ringkasan["sebaran"]["Rp 1 juta - Rp 10 juta"] += 1
        else:
            ringkasan["sebaran"]["Rp 10 juta ke atas"] += 1

        for trx in rek["riwayat"]:
            ringkasan["jumlah_transaksi"] += 1
            if trx["jenis"] == "SETORAN":
                ringkasan["total_setoran"] += trx["jumlah"]
                pernah_setor.add(kode)
            elif trx["jenis"] == "PENARIKAN":
                ringkasan["total_penarikan"] += trx["jumlah"]
                pernah_tarik.add(kode)
            else:
                ringkasan["total_bunga"] += trx["jumlah"]

    if len(data) > 0:
        ringkasan["rata_saldo"] = ringkasan["total_saldo"] / len(data)
    else:
        ringkasan["rata_saldo"] = 0.0
    # Operasi himpunan (set)
    ringkasan["hanya_menabung"] = sorted(pernah_setor - pernah_tarik)
    ringkasan["setor_dan_tarik"] = sorted(pernah_setor & pernah_tarik)
    return ringkasan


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
    print(f"  Rata-rata saldo      : {format_rupiah(int(round(r['rata_saldo'])))}")
    print(f"  Saldo tertinggi      : {format_rupiah(rek_max['saldo'])} "
          f"({rek_max['nama']}, {kode_max})")
    print(f"  Saldo terendah       : {format_rupiah(rek_min['saldo'])} "
          f"({rek_min['nama']}, {kode_min})")

    print("\nRINGKASAN TRANSAKSI")
    print(f"  Jumlah transaksi     : {r['jumlah_transaksi']}")
    print(f"  Total setoran        : {format_rupiah(r['total_setoran'])}")
    print(f"  Total penarikan      : {format_rupiah(r['total_penarikan'])}")
    print(f"  Total bunga          : {format_rupiah(r['total_bunga'])}")

    print("SEBARAN SALDO")
    for label, jumlah in r["sebaran"].items():
        print(f"  {label:<24}: {jumlah} rekening")

    print("POLA NASABAH (operasi himpunan)")
    print(f"  Hanya menabung       : {', '.join(r['hanya_menabung']) or '-'}")
    print(f"  Pernah setor & tarik : {', '.join(r['setor_dan_tarik']) or '-'}")

    print("3 SALDO TERBESAR")
    for peringkat, (kode, rek) in enumerate(terurut[:3], start=1):
        print(f"  {peringkat}. {rek['nama']:<20} {format_rupiah(rek['saldo']):>16}"
              f"  ({kode})")



def muat_data_contoh():
    data = {}
    kode = buat_rekening(data, "Abbie Mujahiddin Asmuransyah", 500000)
    proses_setoran(data[kode], 250000)
    proses_penarikan(data[kode], 100000)

    kode = buat_rekening(data, "Chriistian Fernando Cortez Kwegen Tukan", 2000000)
    proses_setoran(data[kode], 1500000)

    kode = buat_rekening(data, "Afif Mumtaz", 15000000)
    proses_penarikan(data[kode], 2500000)

    data[kode]["aktif"] = False
    return data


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

        if pilihan == 1:
            menu_tambah(data)
        elif pilihan == 2:
            menu_tampil(data)
        elif pilihan == 3:
            menu_ubah(data)
        elif pilihan == 4:
            menu_hapus(data)
        elif pilihan == 5:
            menu_cari(data)
        elif pilihan == 6:
            menu_urut(data)
        elif pilihan == 7:
            menu_setoran(data)
        elif pilihan == 8:
            menu_penarikan(data)
        elif pilihan == 9:
            menu_riwayat(data)
        elif pilihan == 10:
            menu_bunga(data)
        elif pilihan == 11:
            menu_laporan(data)
        else:
            berjalan = False

        if berjalan:
            jeda()

    print("Terima kasih telah menggunakan Sistem Tabungan. Sampai jumpa")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("Program dihentikan oleh pengguna.")
