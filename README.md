# Sistem Tabungan Sederhana

Proyek Tugas Akhir Pengganti UAS - **Algoritma dan Pemrograman Dasar**
Aplikasi console Python untuk mengelola rekening tabungan: tambah/ubah/hapus rekening, setoran, penarikan, riwayat transaksi, bunga bulanan, pencarian, pengurutan, dan laporan.

## Kebutuhan

- Python 3.8 atau lebih baru (diuji pada Python 3.12)
- Tidak perlu instalasi pustaka tambahan (hanya memakai `datetime` bawaan Python)

## Cara Menjalankan

1. Simpan `tabungan.py` di satu folder.
2. Buka terminal / Command Prompt di folder tersebut.
3. Jalankan:

   ```
   python tabungan.py
   ```

   (di Windows dapat juga `py tabungan.py`)
4. Saat program bertanya *"Muat data contoh untuk demonstrasi?"*, jawab `y` untuk memuat 4 rekening contoh, atau `n` untuk mulai dari data kosong.
5. Pilih menu dengan mengetik angka 1-12, lalu ikuti petunjuk di layar.

## Daftar Menu

| No | Menu | Keterangan |
|----|------|------------|
| 1 | Tambah Rekening | Nomor rekening dibuat otomatis (TB001, TB002, ...). Setoran awal minimal Rp 50.000 |
| 2 | Tampilkan Rekening | Tabel seluruh rekening |
| 3 | Ubah Data Nasabah | Ubah nama, atau aktifkan/nonaktifkan rekening |
| 4 | Hapus Rekening | Dengan konfirmasi (y/n) |
| 5 | Cari Rekening | Berdasarkan nomor, nama, rentang saldo, atau status |
| 6 | Urutkan Rekening | Berdasarkan nomor, nama, saldo, atau jumlah transaksi (naik/turun) |
| 7 | Setoran | Minimal Rp 10.000 |
| 8 | Penarikan | Saldo mengendap Rp 10.000 tidak dapat ditarik |
| 9 | Riwayat Transaksi | Riwayat satu rekening, dapat difilter jenis transaksi |
| 10 | Hitung Bunga Bulanan | Bunga berjenjang 2% / 3% / 4% per tahun |
| 11 | Laporan Tabungan | Ringkasan rekening, transaksi, sebaran saldo, pola nasabah |
| 12 | Keluar | Mengakhiri program |

## Aturan Program

- Rekening nonaktif tidak dapat bersetor, menarik, maupun menerima bunga.
- Penarikan maksimal = saldo - Rp 10.000 (saldo mengendap).
- Bunga per tahun: saldo < Rp 1.000.000 = 2%; Rp 1.000.000 s.d. < Rp 10.000.000 = 3%; >= Rp 10.000.000 = 4%. Bunga bulanan = saldo x suku / 12.
- Data disimpan di memori, sehingga hilang saat program ditutup.

## Contoh Alur Demo Singkat

1. Jalankan program, jawab `y` (muat data contoh).
2. Menu 2 untuk melihat rekening contoh.
3. Menu 7 (setoran) pada `TB001`, lalu menu 8 (penarikan).
4. Menu 9 untuk melihat riwayat `TB001`.
5. Menu 5 dan 6 untuk pencarian dan pengurutan.
6. Menu 10 (bunga) lalu menu 11 (laporan).
7. Menu 12 untuk keluar.

Coba juga input yang salah (huruf pada nominal, nama kosong, nomor rekening yang tidak ada, pilihan menu 99) untuk melihat validasi input.

## Struktur Data

`data` adalah dictionary bertingkat: nomor rekening -> dictionary nasabah (`nama`, `saldo`, `aktif`, `tgl_buka`, `riwayat`) -> list berisi dictionary transaksi (`no`, `waktu`, `jenis`, `jumlah`, `saldo_akhir`).

