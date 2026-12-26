# REFLEKSI PRAKTIKUM P10

**Proyek:** SIPALA — Sistem Informasi Penyewaan Alat Pertanian
**Pertemuan:** P10 — Hierarki Eksepsi dan Transaksi Aman

## 1. Hal yang Dipelajari

Pada praktikum P10, saya mempelajari cara membuat dan menerapkan hierarki eksepsi khusus menggunakan konsep pewarisan pada Python. Saya memahami bahwa eksepsi dapat dikelompokkan berdasarkan jenis kesalahan sehingga penanganannya menjadi lebih terarah.

Saya juga mempelajari pewarisan ganda melalui kelas `DataTidakValid`, yang mewarisi `SipalaError` dan `ValueError`. Selain itu, saya memahami perbedaan antara kesalahan data dan pelanggaran aturan usaha melalui pemisahan kelas `DataTidakValid` dan `AturanUsahaDilanggar`.

Materi lain yang dipelajari adalah penggunaan `raise ... from` untuk mempertahankan penyebab asli suatu eksepsi serta context manager untuk mengelola transaksi agar perubahan data dapat dibatalkan ketika terjadi kegagalan.

## 2. Kendala yang Dihadapi

Selama pengerjaan, salah satu hal yang perlu diperhatikan adalah menentukan jenis eksepsi yang tepat untuk setiap kondisi kesalahan. Tidak semua kesalahan dapat ditangani dengan `ValueError`, karena terdapat perbedaan antara data yang tidak valid dan tindakan yang melanggar aturan bisnis.

Saya juga perlu memastikan bahwa proses rollback pada transaksi benar-benar mengembalikan data ke kondisi sebelum transaksi apabila terjadi eksepsi. Selain itu, pemeriksaan kode perlu dilakukan berulang kali agar perubahan tetap sesuai dengan aturan PBO dan tidak menimbulkan masalah pada bagian proyek yang sudah dikerjakan sebelumnya.

## 3. Cara Mengatasi Kendala

Kendala tersebut diatasi dengan membuat hierarki eksepsi khusus pada modul `galat.py`, kemudian menggunakan jenis eksepsi yang sesuai pada setiap kelas model.

Untuk memeriksa rantai penyebab eksepsi, saya memanfaatkan pengujian yang memastikan penyebab asli tetap tersimpan pada atribut `__cause__`.

Untuk memastikan transaksi aman, saya menerapkan snapshot terhadap daftar barang sewaan sebelum transaksi dimulai. Jika terjadi kegagalan, kondisi daftar dikembalikan dan eksepsi diteruskan kembali.

Saya juga menjalankan pemeriksaan menggunakan pemeriksa disiplin PBO, mypy, dan pytest untuk memastikan implementasi berjalan sesuai ketentuan.

## 4. Hasil Pengerjaan

Berdasarkan pemeriksaan terakhir, hasil pengerjaan P10 adalah:

| Pemeriksaan | Hasil |
|---|---|
| Pemeriksa disiplin PBO | LOLOS |
| mypy | Tidak ditemukan masalah pada 29 source files |
| pytest | 159 pengujian berhasil |
| Program utama | Berjalan berhasil |

Hasil tersebut menunjukkan bahwa implementasi hierarki eksepsi, rantai penyebab eksepsi, dan context manager telah melewati pemeriksaan yang dijalankan.

## 5. Kesimpulan dan Pembelajaran

Dari praktikum P10, saya memahami bahwa penanganan kesalahan merupakan bagian penting dalam pengembangan aplikasi berorientasi objek. Penggunaan eksepsi khusus membuat kode lebih mudah dipahami karena setiap kesalahan memiliki jenis yang sesuai dengan konteksnya.

Saya juga memahami pentingnya menjaga konsistensi data ketika menjalankan transaksi. Dengan menggunakan context manager dan mekanisme rollback, perubahan yang gagal tidak meninggalkan kondisi data yang tidak konsisten.

Melalui praktikum ini, saya memperoleh pemahaman yang lebih baik mengenai pewarisan eksepsi, penelusuran penyebab kesalahan, pengujian, dan penerapan prinsip PBO pada proyek SIPALA.
