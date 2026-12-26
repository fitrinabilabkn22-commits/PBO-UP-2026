"""Penerjemah eksepsi menjadi pesan yang mudah dipahami pemilik kios."""

from src.model.galat import (
    AngkaProdukTidakValid,
    AturanKiosDilanggar,
    DataProdukTidakValid,
    FormatBarisTidakValid,
    HargaModalTidakValid,
    KiosError,
    NamaProdukTidakValid,
    StokTidakCukup,
    StokTidakValid,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah eksepsi menjadi pesan yang jelas bagi pemilik kios."""
    if isinstance(galat, NamaProdukTidakValid):
        return "Nama produk harus diisi."
    if isinstance(galat, HargaModalTidakValid):
        return "Harga modal harus berada dalam rentang yang ditentukan."
    if isinstance(galat, StokTidakValid):
        return "Stok harus berupa bilangan bulat nonnegatif."
    if isinstance(galat, FormatBarisTidakValid):
        return "Format data harus nama barang;harga modal;stok."
    if isinstance(galat, AngkaProdukTidakValid):
        return "Harga modal dan stok harus ditulis sebagai angka bulat."
    if isinstance(galat, StokTidakCukup):
        return "Stok produk tidak mencukupi untuk transaksi."
    if isinstance(galat, DataProdukTidakValid):
        return "Data produk tidak valid."
    if isinstance(galat, AturanKiosDilanggar):
        return "Transaksi melanggar aturan usaha kios."
    if isinstance(galat, KiosError):
        return "Terjadi kesalahan pada sistem kios."
    return "Terjadi kesalahan yang tidak dikenali."
