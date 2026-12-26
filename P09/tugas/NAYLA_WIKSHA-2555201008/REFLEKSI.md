# REFLEKSI.md

# Refleksi Praktikum P09

## 1. Hal yang Dipelajari

Pada praktikum P09, saya mempelajari cara melakukan refactoring dengan mempertahankan perilaku program. Saya memahami bahwa kelas abstrak (`ABC`) dapat digunakan untuk menetapkan aturan yang wajib diterapkan oleh kelas turunannya.

Saya juga mempelajari `Protocol` sebagai cara mendefinisikan kontrak berdasarkan struktur objek tanpa mengharuskan pewarisan. Selain itu, saya memahami penggunaan `Enum` untuk merepresentasikan status transaksi agar nilai status lebih terstruktur dan konsisten.

## 2. Kesulitan yang Dihadapi

Kesulitan yang saya hadapi adalah memindahkan rumus biaya sewa ke kelas induk tanpa mengubah hasil perhitungan dari setiap jenis alat.

Saya juga mengalami kesulitan saat menyesuaikan kelas `BarisSewa`, karena subtotal harus memperhitungkan biaya tambahan dan aturan minimum hari sewa. Selain itu, perubahan struktur kelas mengharuskan beberapa pengujian disesuaikan kembali.

## 3. Cara Mengatasi Kesulitan

Saya mengatasi kesulitan dengan memeriksa kembali implementasi setiap kelas, membandingkan hasil perhitungan sebelum dan sesudah refactoring, serta menjalankan pengujian secara bertahap.

Saya juga menggunakan pytest untuk memeriksa perilaku program, mypy untuk memeriksa kesesuaian tipe, dan pemeriksa disiplin PBO untuk memastikan struktur kode sesuai ketentuan praktikum.

## 4. Pemahaman tentang ABC dan Protocol

Menurut pemahaman saya, ABC lebih tepat digunakan ketika kelas turunan harus mengikuti aturan pewarisan yang jelas. Jika kelas turunan lupa mengimplementasikan abstract method, kesalahan dapat diketahui saat objek dibuat.

Sementara itu, Protocol lebih fleksibel karena sebuah kelas tidak harus mewarisi Protocol secara langsung. Namun, objek yang memenuhi struktur Protocol belum tentu memiliki makna perilaku yang sesuai dengan tujuan kontrak tersebut.

## 5. Hal yang Masih Perlu Dipelajari

Saya masih perlu memperdalam pemahaman tentang kapan sebaiknya menggunakan ABC dan kapan menggunakan Protocol, terutama ketika proyek memiliki banyak kelas dan hubungan antarkelas yang kompleks.

Saya juga ingin memahami cara merancang pengujian yang lebih baik agar tidak hanya memeriksa tipe dan struktur, tetapi juga memastikan perilaku objek sesuai dengan tujuan program.

## 6. Kesimpulan

Praktikum P09 membantu saya memahami bahwa refactoring bukan sekadar mengubah susunan kode, tetapi juga memperbaiki struktur dan hubungan antarkelas tanpa merusak perilaku program.

Melalui penerapan ABC, Protocol, dan Enum, kode menjadi lebih terstruktur dan lebih mudah dikembangkan. Hasil pengujian menunjukkan bahwa program dapat berjalan dengan baik setelah perubahan dilakukan.