"""Hierarki eksepsi khusus untuk Kios Sembako Bangkinang."""


class KiosError(Exception):
    """Induk seluruh kesalahan khusus pada sistem kios."""


# Cabang kesalahan data


class DataProdukTidakValid(KiosError, ValueError):
    """Induk kesalahan akibat data produk yang tidak valid."""


class NamaProdukTidakValid(DataProdukTidakValid):
    """Nama produk kosong atau tidak sesuai."""


class HargaModalTidakValid(DataProdukTidakValid):
    """Harga modal tidak memenuhi batas kewajaran."""


class StokTidakValid(DataProdukTidakValid):
    """Stok bukan bilangan bulat nonnegatif."""


class FormatBarisTidakValid(DataProdukTidakValid):
    """Format baris data produk tidak sesuai."""


class AngkaProdukTidakValid(DataProdukTidakValid):
    """Harga atau stok tidak dapat dibaca sebagai bilangan bulat."""


# Cabang pelanggaran aturan usaha


class AturanKiosDilanggar(KiosError):
    """Induk pelanggaran aturan operasional kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Stok tidak mencukupi untuk memenuhi permintaan."""
