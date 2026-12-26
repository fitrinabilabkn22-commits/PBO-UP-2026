# KEPUTUSAN PERANCANGAN P10

**Proyek:** SIPALA — Sistem Informasi Penyewaan Alat Pertanian
**Pertemuan:** P10 — Hierarki Eksepsi dan Transaksi Aman

## 1. Pemilihan Hierarki Eksepsi Khusus

Pada proyek SIPALA, dibuat kelas induk `SipalaError` yang mewarisi `Exception`. Kelas ini menjadi dasar bagi seluruh eksepsi khusus yang digunakan untuk merepresentasikan kesalahan dalam aturan aplikasi SIPALA.

Hierarki tersebut dibagi menjadi dua kelompok utama, yaitu `DataTidakValid` dan `AturanUsahaDilanggar`.

`DataTidakValid` mewarisi `SipalaError` sekaligus `ValueError`. Pewarisan ganda ini dipilih agar kesalahan data tetap dapat dikenali sebagai eksepsi khusus SIPALA, tetapi juga kompatibel dengan penanganan kesalahan nilai pada Python. Kelas turunannya meliputi `TarifTidakValid`, `NikTidakValid`, `HariTidakValid`, `TeleponTidakValid`, dan `BarisPendataanRusak`.

Sementara itu, `AturanUsahaDilanggar` hanya mewarisi `SipalaError`, bukan `ValueError`. Kelas ini digunakan untuk kesalahan yang terjadi karena suatu tindakan tidak sesuai dengan aturan bisnis, meskipun data yang diberikan mungkin memiliki bentuk yang benar. Kelas turunannya meliputi `AlatSudahAdaDalamSewa`, `BatasAlatTerlampaui`, dan `TransaksiTerkunci`.

Pemisahan ini dipilih agar jenis kesalahan dapat dikenali berdasarkan penyebabnya. Kesalahan data tidak tercampur dengan pelanggaran aturan usaha.

## 2. Penggunaan Eksepsi pada Kelas Model

Eksepsi khusus diterapkan pada kelas-kelas model SIPALA untuk menggantikan penggunaan `ValueError` secara langsung ketika menangani kesalahan yang sudah memiliki jenis khusus.

Sebagai contoh, tarif yang tidak valid ditangani menggunakan `TarifTidakValid`, jumlah hari yang tidak sesuai menggunakan `HariTidakValid`, sedangkan penambahan alat yang sama lebih dari satu kali dalam transaksi ditangani menggunakan `AlatSudahAdaDalamSewa`.

Pendekatan ini dipilih agar kode pemanggil dapat menangani kesalahan secara lebih spesifik. Dengan demikian, penanganan kesalahan menjadi lebih jelas dan sesuai dengan konteks permasalahan.

## 3. Pemilihan Rantai Penyebab Eksepsi (`raise ... from`)

Pada proses pembacaan tarif melalui method `baca_rupiah()`, digunakan `raise ... from` ketika proses konversi nilai mengalami kegagalan.

Eksepsi asli dari Python dijadikan penyebab (`__cause__`) dari `TarifTidakValid`. Cara ini dipilih agar aplikasi dapat menyampaikan jenis kesalahan yang sesuai dengan domain SIPALA tanpa kehilangan informasi mengenai penyebab teknis kesalahan sebelumnya.

Dengan adanya rantai penyebab, proses penelusuran kesalahan menjadi lebih mudah karena informasi eksepsi awal tetap tersedia.

## 4. Pemilihan Context Manager untuk Transaksi

Pada kelas `Sewa`, method `transaksi()` menggunakan context manager melalui decorator `@contextmanager`.

Sebelum transaksi dijalankan, kondisi daftar barang sewaan disimpan sebagai snapshot. Apabila seluruh proses berhasil, perubahan dapat dipertahankan. Namun, apabila terjadi eksepsi di dalam transaksi, daftar barang dikembalikan ke kondisi sebelum transaksi dan eksepsi asli diteruskan kembali menggunakan `raise`.

Context manager dipilih karena dapat mengelola proses transaksi secara terstruktur. Pendekatan ini membantu menjaga konsistensi data dan mencegah perubahan sebagian ketika transaksi mengalami kegagalan.

## 5. Kesimpulan

Penerapan hierarki eksepsi, rantai penyebab eksepsi, dan context manager memiliki tujuan yang saling melengkapi.

Hierarki eksepsi membantu mengelompokkan kesalahan berdasarkan jenis dan penyebabnya. Penggunaan `raise ... from` mempertahankan informasi penyebab asli ketika suatu kesalahan diterjemahkan menjadi eksepsi khusus. Sementara itu, context manager membantu menjaga konsistensi data transaksi dengan mengembalikan kondisi sebelumnya apabila proses gagal.

Ketiga pendekatan tersebut membuat penanganan kesalahan pada SIPALA menjadi lebih terstruktur, mudah ditelusuri, dan lebih aman terhadap kegagalan transaksi.
