# Refleksi Praktikum PBO Pertemuan 10

Pada praktikum PBO Pertemuan 10, saya mempelajari cara membuat hierarki exception sendiri untuk menangani kesalahan dalam program. Saya memahami bahwa kesalahan data dan pelanggaran aturan usaha sebaiknya dibedakan karena keduanya memiliki maksud penanganan yang berbeda.

Saya menerapkan kelas dasar `SipalaError` dengan dua cabang utama, yaitu `DataTidakValid` dan `AturanUsahaDilanggar`. Dengan pembagian ini, kesalahan seperti tarif yang tidak valid dapat ditangani berbeda dari kesalahan seperti menambahkan alat yang sama dua kali dalam satu transaksi.

Saya juga mempelajari penggunaan `raise ... from` untuk menyimpan penyebab asli dari suatu kesalahan. Dengan demikian, ketika pembacaan tarif gagal, program tetap dapat menunjukkan bahwa penyebab awalnya berasal dari `ValueError`.

Selain itu, saya mempelajari context manager melalui metode `transaksi()`. Fitur ini digunakan agar perubahan pada daftar alat dapat dikembalikan ke kondisi semula apabila terjadi kesalahan selama transaksi berlangsung.

Kesulitan yang saya alami adalah memahami hubungan pewarisan exception dan menentukan jenis kesalahan yang tepat untuk setiap kondisi. Saya mengatasinya dengan memeriksa kembali struktur kelas serta menjalankan pengujian menggunakan pytest.

Dari praktikum ini, saya memahami bahwa penanganan exception bukan hanya untuk mencegah program berhenti, tetapi juga untuk memberikan informasi kesalahan yang lebih jelas dan menjaga konsistensi data dalam program.