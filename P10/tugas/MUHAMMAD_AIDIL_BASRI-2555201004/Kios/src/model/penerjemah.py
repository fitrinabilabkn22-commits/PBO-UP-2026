
"""Penerjemah galat menjadi pesan yang mudah dipahami pemilik kios."""

from src.model.galat import (
    AturanKiosDilanggar,
    BarisProdukTidakValid,
    DataKiosTidakValid,
    HargaModalTidakValid,
    KiosError,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukDuplikat,
    ProdukTidakDitemukan,
    StokTidakCukup,
    StokTidakValid,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah jenis galat menjadi kalimat yang informatif."""
    if isinstance(galat, ProdukDuplikat):
        return "Produk gagal ditambahkan karena kode produk sudah terdaftar."

    if isinstance(galat, ProdukTidakDitemukan):
        return "Produk tidak ditemukan. Periksa kembali kode produk."

    if isinstance(galat, StokTidakCukup):
        return "Stok tidak mencukupi untuk memenuhi penjualan."

    if isinstance(galat, KodeProdukTidakValid):
        return "Kode produk tidak boleh kosong."

    if isinstance(galat, NamaProdukTidakValid):
        return "Nama produk tidak boleh kosong."

    if isinstance(galat, HargaModalTidakValid):
        return "Harga modal harus berupa angka yang sah dan lebih dari nol."

    if isinstance(galat, StokTidakValid):
        return "Jumlah stok harus berupa angka yang sah dan tidak negatif."

    if isinstance(galat, BarisProdukTidakValid):
        return "Format baris produk tidak sesuai. Periksa jumlah kolomnya."

    if isinstance(galat, DataKiosTidakValid):
        return "Data produk tidak valid. Periksa kembali masukan."

    if isinstance(galat, AturanKiosDilanggar):
        return "Tindakan tidak dapat dilakukan karena melanggar aturan kios."

    if isinstance(galat, KiosError):
        return "Terjadi kesalahan pada aplikasi kios."

    return "Terjadi kesalahan yang tidak dikenali."
