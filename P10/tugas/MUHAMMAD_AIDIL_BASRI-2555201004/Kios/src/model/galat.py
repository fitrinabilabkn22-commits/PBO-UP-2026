
"""Hierarki eksepsi khusus untuk aplikasi Kios."""


class KiosError(Exception):
    """Induk seluruh galat khusus yang berasal dari aplikasi Kios."""


# Cabang pertama: kesalahan data.
class DataKiosTidakValid(KiosError, ValueError):
    """Data masukan tidak memenuhi format atau nilai yang ditentukan."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk kosong atau tidak sesuai aturan."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk kosong atau tidak sesuai aturan."""


class HargaModalTidakValid(DataKiosTidakValid):
    """Harga modal bukan angka yang sah atau tidak lebih dari nol."""


class StokTidakValid(DataKiosTidakValid):
    """Jumlah stok bukan angka yang sah atau bernilai negatif."""


class BarisProdukTidakValid(DataKiosTidakValid):
    """Baris data produk tidak dapat dibaca."""


# Cabang kedua: pelanggaran aturan usaha.
class AturanKiosDilanggar(KiosError):
    """Data benar, tetapi tindakan melanggar aturan usaha kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Stok produk tidak mencukupi jumlah yang diminta."""


class ProdukDuplikat(AturanKiosDilanggar):
    """Kode produk sudah digunakan oleh produk lain."""


class ProdukTidakDitemukan(AturanKiosDilanggar):
    """Produk yang dicari tidak tersedia dalam inventaris."""
