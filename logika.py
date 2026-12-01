"""Logika bisnis: rekening, transaksi, bunga, laporan, dan data contoh."""

from config import (BATAS_TIER_1, BATAS_TIER_2, SALDO_MINIMAL,
                    SETORAN_MINIMAL)
from util import format_rupiah, waktu_sekarang


# =
# REKENING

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


# =
# TRANSAKSI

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


# =
# BUNGA

def tentukan_suku_bunga(saldo):
    if saldo < BATAS_TIER_1:
        return 0.02
    elif saldo < BATAS_TIER_2:
        return 0.03
    else:
        return 0.04


def hitung_bunga_bulanan(saldo):
    return int(round(saldo * tentukan_suku_bunga(saldo) / 12))


def daftar_kandidat_bunga(data):
    """Rekening aktif beserta suku bunga dan bunga bulanannya."""
    kandidat = []
    for kode, rek in data.items():
        if rek["aktif"]:
            suku = tentukan_suku_bunga(rek["saldo"])
            bunga = hitung_bunga_bulanan(rek["saldo"])
            kandidat.append((kode, rek, suku, bunga))
    return kandidat


def terapkan_bunga(kandidat):
    """Tambahkan bunga ke saldo dan catat sebagai transaksi BUNGA."""
    for kode, rek, suku, bunga in kandidat:
        if bunga > 0:
            rek["saldo"] += bunga
            catat_transaksi(rek, "BUNGA", bunga)


# =
# LAPORAN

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


# =
# DATA CONTOH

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
