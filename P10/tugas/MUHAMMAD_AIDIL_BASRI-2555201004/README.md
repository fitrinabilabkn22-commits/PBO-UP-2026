# SIPALA — Pertemuan 10
## Eksepsi dan Transaksi Aman

SIPALA (Sistem Informasi Penyewaan Alat Pertanian) merupakan proyek praktikum Pemrograman Berorientasi Objek Pertemuan 10.

Pada pertemuan ini, proyek dikembangkan dengan menerapkan hierarki eksepsi khusus, rantai penyebab eksepsi, dan context manager untuk menjaga konsistensi transaksi.

## 1. Hierarki Eksepsi

Seluruh eksepsi khusus aplikasi diturunkan dari `SipalaError`.

```text
SipalaError (Exception)
|
|-- DataTidakValid (SipalaError, ValueError)
|   |-- TarifTidakValid
|   |-- NikTidakValid
|   |-- HariTidakValid
|   |-- TeleponTidakValid
|   `-- BarisPendataanRusak
|
`-- AturanUsahaDilanggar (SipalaError)
    |-- AlatSudahAdaDalamSewa
    |-- BatasAlatTerlampaui
    `-- TransaksiTerkunci
```

`DataTidakValid` mewarisi `ValueError` agar tetap kompatibel dengan penanganan kesalahan data yang sudah ada.

Sementara itu, `AturanUsahaDilanggar` tidak mewarisi `ValueError`, karena pelanggaran aturan bisnis berbeda dari kesalahan bentuk atau nilai masukan.

## 2. Penerapan Eksepsi pada Model

Eksepsi khusus digunakan untuk menangani kesalahan dan pelanggaran aturan pada aplikasi SIPALA.

Contoh penerapannya:
- `TarifTidakValid` untuk tarif yang tidak sesuai ketentuan.
- `NikTidakValid` untuk NIK yang tidak memenuhi format.
- `HariTidakValid` untuk jumlah hari yang tidak valid.
- `AlatSudahAdaDalamSewa` untuk alat yang dimasukkan lebih dari satu kali.
- `BatasAlatTerlampaui` ketika jumlah alat melebihi batas transaksi.
- `TransaksiTerkunci` ketika transaksi yang sudah terkunci diubah kembali.

## 3. Rantai Penyebab Eksepsi

Pada proses pembacaan tarif, kesalahan konversi diteruskan menggunakan `raise ... from`.

Cara ini memungkinkan aplikasi memberikan jenis eksepsi yang sesuai dengan kebutuhan domain, sekaligus mempertahankan penyebab asli kesalahan melalui atribut `__cause__`.

## 4. Context Manager Transaksi

Method `transaksi()` pada kelas `Sewa` digunakan untuk menjaga konsistensi perubahan data.

- Jika transaksi berhasil, perubahan disimpan.
- Jika terjadi eksepsi, data dikembalikan ke kondisi sebelum transaksi.
- Eksepsi asli diteruskan kembali menggunakan `raise`.

Dengan demikian, transaksi tidak meninggalkan perubahan sebagian ketika proses mengalami kegagalan.

## 5. Menjalankan dan Memeriksa Proyek

Jalankan perintah berikut dari folder tugas:

```powershell
python periksa_pbo.py src --profil p10
python -m mypy
python -m pytest
python -m src.main
```

## 6. Hasil Pengujian

Hasil pemeriksaan terakhir:

| Pemeriksaan | Hasil |
|---|---|
| Pemeriksa disiplin PBO | LOLOS |
| mypy | Success: no issues found in 29 source files |
| pytest | 159 passed |
| Program utama | Berjalan berhasil |

## 7. Lingkungan Pengembangan

- Bahasa pemrograman: Python
- Versi Python: 3.14.7
- Pengujian: pytest
- Pemeriksaan tipe: mypy
- Pemeriksaan disiplin PBO: periksa_pbo.py
