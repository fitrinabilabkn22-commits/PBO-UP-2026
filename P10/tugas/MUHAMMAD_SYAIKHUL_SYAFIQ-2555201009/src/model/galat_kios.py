
"""Hierarki exception khusus untuk pengelolaan Kios."""


class KiosError(Exception):
    """Kelas induk seluruh kesalahan pada pengelolaan Kios."""


class DataKiosTidakValid(KiosError, ValueError):
    """Kesalahan yang berkaitan dengan data produk Kios."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk kosong atau tidak sesuai ketentuan."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk kosong atau tidak sesuai ketentuan."""


class HargaModalTidakValid(DataKiosTidakValid):
    """Harga modal produk tidak memenuhi ketentuan."""


class HargaJualTidakWajar(DataKiosTidakValid):
    """Harga jual tidak memenuhi ketentuan laba minimum."""


class BarisProdukRusak(DataKiosTidakValid):
    """Format baris data produk tidak sesuai ketentuan."""


class AturanKiosDilanggar(KiosError):
    """Kesalahan karena aturan pengelolaan Kios dilanggar."""


class KodeProdukDuplikat(AturanKiosDilanggar):
    """Kode produk sudah digunakan oleh produk lain."""


class ProdukTidakDitemukan(AturanKiosDilanggar):
    """Produk yang dicari tidak ditemukan dalam Kios."""
