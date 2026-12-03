# Pengaturan dan nilai tetap (konstanta) yang dipakai di seluruh program.


# Lebar garis pemisah di layar, dihitung dalam jumlah karakter.
LEBAR_GARIS = 66

# Tiga jenis transaksi yang boleh tercatat di riwayat rekening.
JENIS_TRANSAKSI = ("SETORAN", "PENARIKAN", "BUNGA")

# Daftar menu utama. Nomor menu sama dengan urutan di sini ditambah 1.
DAFTAR_MENU = (
    "Tambah Rekening", "Tampilkan Rekening", "Ubah Data Nasabah",
    "Hapus Rekening", "Cari Rekening", "Urutkan Rekening",
    "Setoran", "Penarikan", "Riwayat Transaksi",
    "Hitung Bunga Bulanan", "Laporan Tabungan", "Keluar",
)

# Uang minimal yang harus disetor saat membuka rekening baru.
SETORAN_AWAL_MINIMAL = 50000

# Uang minimal untuk satu kali setoran.
SETORAN_MINIMAL = 10000

# Saldo yang wajib tersisa di rekening, jadi tidak boleh ditarik habis.
SALDO_MINIMAL = 10000

# Saldo di bawah angka ini mendapat bunga tingkat 1 (paling kecil).
BATAS_TIER_1 = 1000000

# Saldo di bawah angka ini mendapat bunga tingkat 2, di atasnya tingkat 3.
BATAS_TIER_2 = 10000000