# Logika bisnis: rekening, transaksi, bunga, laporan, dan data contoh.

from config import (
    BATAS_TIER_1,
    BATAS_TIER_2,
    SALDO_MINIMAL,
    SETORAN_MINIMAL,
)
from util import format_rupiah, waktu_sekarang


# ============================================================
# REKENING
# ============================================================

# Membuat nomor rekening baru yang belum dipakai: TB001, TB002, dan seterusnya.
# Urutan dimulai dari jumlah rekening + 1, dan ":03d" membuatnya 3 digit.
# Kalau kodenya ternyata sudah ada (misalnya setelah ada yang dihapus),
# urutan dinaikkan terus sampai ketemu kode yang kosong.
def buat_nomor_rekening(data):
    urutan = len(data) + 1
    kode = f"TB{urutan:03d}"
    while kode in data:
        urutan += 1
        kode = f"TB{urutan:03d}"
    return kode


# Menulis satu transaksi baru ke daftar riwayat milik sebuah rekening.
# Yang dicatat: nomor urut, waktu, jenis, jumlah uang, dan saldo setelahnya.
def catat_transaksi(rekening, jenis, jumlah):
    rekening["riwayat"].append({
        "no": len(rekening["riwayat"]) + 1,
        "waktu": waktu_sekarang(),
        "jenis": jenis,
        "jumlah": jumlah,
        "saldo_akhir": rekening["saldo"],
    })


# Membuat rekening baru dan menyimpannya ke data, lalu mengembalikan kodenya.
# Tiap rekening berupa dictionary berisi nama, saldo, status, tanggal buka,
# dan riwayat. Setoran awal langsung dicatat sebagai transaksi pertama.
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


# Mencari rekening menurut salah satu dari empat kriteria.
# "kode": kode harus sama persis, besar kecil huruf tidak berpengaruh.
# "nama": nama cukup mengandung kata yang dicari.
# "saldo": saldo harus ada di antara batas bawah dan batas atas.
# "status": True untuk rekening aktif, False untuk yang nonaktif.
# Hasilnya list berisi pasangan (kode, rekening) yang cocok.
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


# Mengambil nilai sebuah rekening yang akan dibandingkan saat pengurutan.
# Pilihannya nama (huruf kecil semua), saldo, jumlah transaksi, atau kode.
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


# Mengurutkan daftar rekening memakai metode selection sort.
# Caranya: cari data terbaik di sisa daftar, lalu tukar ke posisi paling depan.
# Kalau menurun bernilai True, urutannya dari besar ke kecil.
# Yang diurutkan adalah salinan, jadi daftar aslinya tidak berubah.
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


# ============================================================
# TRANSAKSI
# ============================================================

# Menambah saldo lewat setoran. Hasilnya pasangan (berhasil, pesan).
# Ditolak kalau rekening nonaktif atau jumlahnya di bawah setoran minimal.
# Kalau lolos, saldo bertambah dan transaksinya dicatat.
def proses_setoran(rekening, jumlah):
    if not rekening["aktif"]:
        return (False, "Rekening nonaktif, setoran ditolak.")
    if jumlah < SETORAN_MINIMAL:
        return (False, f"Setoran minimal {format_rupiah(SETORAN_MINIMAL)}.")
    rekening["saldo"] += jumlah
    catat_transaksi(rekening, "SETORAN", jumlah)
    return (True, "Setoran berhasil.")


# Mengurangi saldo lewat penarikan. Hasilnya pasangan (berhasil, pesan).
# Ditolak kalau rekening nonaktif atau jumlahnya melebihi batas tarik.
# Batas tarik = saldo dikurangi saldo minimal yang wajib mengendap.
# Kalau lolos, saldo berkurang dan transaksinya dicatat.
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


# ============================================================
# BUNGA
# ============================================================

# Menentukan bunga per tahun berdasarkan saldo: makin besar saldo, makin tinggi.
# Di bawah tier 1 dapat 2%, di bawah tier 2 dapat 3%, selebihnya 4%.
def tentukan_suku_bunga(saldo):
    if saldo < BATAS_TIER_1:
        return 0.02
    elif saldo < BATAS_TIER_2:
        return 0.03
    else:
        return 0.04


# Menghitung bunga untuk satu bulan, yaitu bunga tahunan dibagi 12.
# Hasilnya dibulatkan menjadi bilangan bulat.
def hitung_bunga_bulanan(saldo):
    return int(round(saldo * tentukan_suku_bunga(saldo) / 12))


# Mengumpulkan rekening aktif beserta suku bunga dan bunga bulanannya.
# Hanya rekening aktif yang berhak mendapat bunga.
# Hasilnya list berisi tuple (kode, rekening, suku, bunga).
def daftar_kandidat_bunga(data):
    kandidat = []
    for kode, rek in data.items():
        if rek["aktif"]:
            suku = tentukan_suku_bunga(rek["saldo"])
            bunga = hitung_bunga_bulanan(rek["saldo"])
            kandidat.append((kode, rek, suku, bunga))
    return kandidat


# Memasukkan bunga ke saldo setiap rekening dalam daftar kandidat.
# Bunga yang nilainya nol dilewati, dan tiap bunga dicatat sebagai transaksi.
def terapkan_bunga(kandidat):
    for kode, rek, suku, bunga in kandidat:
        if bunga > 0:
            rek["saldo"] += bunga
            catat_transaksi(rek, "BUNGA", bunga)


# ============================================================
# LAPORAN
# ============================================================

# Menghitung semua angka ringkasan yang ditampilkan di laporan.
# Yang dihitung: jumlah rekening aktif dan nonaktif, total saldo, total tiap
# jenis transaksi, sebaran saldo per kelompok, dan rata-rata saldo.
# Dua set dipakai untuk mencatat siapa yang pernah setor dan pernah tarik.
# Selisih set (-) menghasilkan yang hanya menabung, sedangkan irisan set (&)
# menghasilkan yang pernah setor sekaligus tarik.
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

    ringkasan["hanya_menabung"] = sorted(pernah_setor - pernah_tarik)
    ringkasan["setor_dan_tarik"] = sorted(pernah_setor & pernah_tarik)
    return ringkasan


# ============================================================
# DATA CONTOH
# ============================================================

# Membuat tiga rekening contoh untuk keperluan demonstrasi.
# Nasabah 1: setor awal, setor lagi, lalu tarik.
# Nasabah 2: setor awal, lalu setor lagi.
# Nasabah 3: setor awal, tarik, lalu rekeningnya dinonaktifkan.
def muat_data_contoh():
    data = {}

    kode = buat_rekening(data, "Abbie Mujahiddin Asmuransyah", 500000)
    proses_setoran(data[kode], 250000)
    proses_penarikan(data[kode], 100000)

    kode = buat_rekening(data, "Chriistian Fernando Cortez Kwegen Tukan",
                         2000000)
    proses_setoran(data[kode], 1500000)

    kode = buat_rekening(data, "Afif Mumtaz", 15000000)
    proses_penarikan(data[kode], 2500000)
    data[kode]["aktif"] = False
    return data