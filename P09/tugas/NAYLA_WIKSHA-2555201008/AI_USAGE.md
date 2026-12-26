# AI_USAGE.md

# Penggunaan Artificial Intelligence (AI)

## 1. AI yang Digunakan

- **Nama AI:** ChatGPT
- **Pengembang:** OpenAI
- **Tujuan penggunaan:** Membantu memahami materi, proses refactoring, pemeriksaan kode, dan penyelesaian praktikum P09 Pemrograman Berorientasi Objek.

## 2. Bentuk Penggunaan AI

AI digunakan sebagai alat bantu selama pengerjaan praktikum P09, antara lain:

1. Membantu memahami konsep Abstract Base Class (ABC) dan abstract method.
2. Membantu memahami konsep Protocol dan structural subtyping.
3. Membantu memeriksa implementasi kelas `AlatTani`, `Traktor`, `PompaAir`, dan `Perontok`.
4. Membantu memeriksa penggunaan `Sewaan` pada kelas `DaftarHarga` dan `GerobakDorong`.
5. Membantu memahami penggunaan Enum melalui kelas `StatusSewa`.
6. Membantu menemukan ketidaksesuaian perhitungan subtotal pada kelas `BarisSewa`.
7. Membantu menyusun dan memperbaiki pengujian pada `tests/test_sewa.py`.
8. Membantu menganalisis hasil pemeriksaan menggunakan pytest, mypy, dan pemeriksa disiplin PBO.

## 3. Contoh Bantuan AI

Beberapa contoh bantuan yang digunakan:

- Memeriksa apakah `AlatTani` sudah menerapkan ABC dengan benar.
- Memeriksa apakah `GerobakDorong` memenuhi kontrak `Sewaan` tanpa mewarisi `AlatTani`.
- Menganalisis kesalahan perhitungan subtotal karena biaya tambahan alat belum diperhitungkan.
- Membantu memperbaiki pengujian biaya operator Traktor dan minimum masa sewa Perontok.
- Membantu menganalisis hasil pengujian ketika terjadi kegagalan.

## 4. Verifikasi Hasil

Saran dan kode yang diberikan AI tidak langsung dianggap benar. Hasilnya diperiksa kembali melalui pengujian dan pemeriksaan kode.

Hasil pemeriksaan akhir:

| Pemeriksaan | Hasil |
|---|---|
| Pytest | 149 passed |
| Mypy | Success, 33 source files |
| Pemeriksa disiplin PBO profil P09 | LOLOS |
| Program utama (`python -m src.main`) | Berjalan normal |

## 5. Tanggung Jawab

AI digunakan sebagai alat bantu pembelajaran, bukan pengganti pemahaman mahasiswa. Kode dan hasil pengerjaan diperiksa serta diuji kembali agar sesuai dengan ketentuan praktikum.

Mahasiswa bertanggung jawab atas kode, pengujian, dan hasil akhir tugas yang dikumpulkan.