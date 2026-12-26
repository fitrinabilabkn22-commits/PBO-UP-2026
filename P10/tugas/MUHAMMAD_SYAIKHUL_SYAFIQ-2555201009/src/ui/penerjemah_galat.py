
"""Penerjemah exception untuk memberikan pesan kepada pengguna."""

from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
    TransaksiTerkunci,
)
from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarisProdukRusak,
    DataKiosTidakValid,
    HargaJualTidakWajar,
    HargaModalTidakValid,
    KiosError,
    KodeProdukDuplikat,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTidakDitemukan,
)


def terjemahkan_galat(galat: SipalaError) -> str:
    """Mengubah exception SIPALA menjadi pesan yang mudah dipahami."""
    try:
        raise galat
    except TarifTidakValid:
        return "Tarif tidak wajar. Silakan periksa kembali angkanya."
    except TransaksiTerkunci:
        return "Transaksi ini sudah ditutup dan tidak dapat diubah."
    except DataTidakValid:
        return "Ada masukan yang tidak sah. Silakan ketik ulang."
    except AturanUsahaDilanggar:
        return "Tindakan itu tidak diizinkan menurut aturan UPJA."
    except SipalaError:
        return "Terjadi kesalahan pada sistem. Hubungi pengurus."


def terjemahkan_galat_kios(galat: KiosError) -> str:
    """Mengubah exception Kios menjadi pesan yang mudah dipahami."""
    try:
        raise galat
    except KodeProdukTidakValid:
        return "Kode produk tidak boleh kosong."
    except NamaProdukTidakValid:
        return "Nama produk tidak boleh kosong."
    except HargaModalTidakValid:
        return "Harga modal terlalu rendah."
    except HargaJualTidakWajar:
        return "Harga jual belum memenuhi laba minimum."
    except BarisProdukRusak:
        return "Format data produk salah. Periksa kembali empat kolomnya."
    except KodeProdukDuplikat:
        return "Kode produk sudah digunakan. Gunakan kode yang berbeda."
    except ProdukTidakDitemukan:
        return "Produk tidak ditemukan. Periksa kembali kode produk."
    except DataKiosTidakValid:
        return "Data produk tidak valid. Silakan periksa kembali."
    except AturanKiosDilanggar:
        return "Tindakan tidak dapat dilakukan karena melanggar aturan Kios."
    except KiosError:
        return "Terjadi kesalahan pada Kios. Hubungi pengelola."
