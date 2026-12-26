
"""Pengujian penerjemah exception SIPALA dan Kios."""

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
from src.ui.penerjemah_galat import (
    terjemahkan_galat,
    terjemahkan_galat_kios,
)


def test_tarif_tidak_valid_diterjemahkan_secara_khusus() -> None:
    galat = TarifTidakValid("tarif tidak wajar")
    assert terjemahkan_galat(galat) == (
        "Tarif tidak wajar. Silakan periksa kembali angkanya."
    )


def test_transaksi_terkunci_diterjemahkan_secara_khusus() -> None:
    galat = TransaksiTerkunci("transaksi selesai")
    assert terjemahkan_galat(galat) == (
        "Transaksi ini sudah ditutup dan tidak dapat diubah."
    )


def test_data_tidak_valid_diterjemahkan() -> None:
    galat = DataTidakValid("data salah")
    assert terjemahkan_galat(galat) == (
        "Ada masukan yang tidak sah. Silakan ketik ulang."
    )


def test_pelanggaran_aturan_usaha_diterjemahkan() -> None:
    galat = AturanUsahaDilanggar("aturan dilanggar")
    assert terjemahkan_galat(galat) == (
        "Tindakan itu tidak diizinkan menurut aturan UPJA."
    )


def test_sipala_error_umum_diterjemahkan() -> None:
    galat = SipalaError("kesalahan umum")
    assert terjemahkan_galat(galat) == (
        "Terjadi kesalahan pada sistem. Hubungi pengurus."
    )


def test_kode_produk_kosong_diterjemahkan() -> None:
    galat = KodeProdukTidakValid("kode kosong")
    assert terjemahkan_galat_kios(galat) == (
        "Kode produk tidak boleh kosong."
    )


def test_nama_produk_kosong_diterjemahkan() -> None:
    galat = NamaProdukTidakValid("nama kosong")
    assert terjemahkan_galat_kios(galat) == (
        "Nama produk tidak boleh kosong."
    )


def test_harga_modal_tidak_valid_diterjemahkan() -> None:
    galat = HargaModalTidakValid("modal terlalu rendah")
    assert terjemahkan_galat_kios(galat) == (
        "Harga modal terlalu rendah."
    )


def test_harga_jual_tidak_wajar_diterjemahkan() -> None:
    galat = HargaJualTidakWajar("laba kurang")
    assert terjemahkan_galat_kios(galat) == (
        "Harga jual belum memenuhi laba minimum."
    )


def test_baris_produk_rusak_diterjemahkan() -> None:
    galat = BarisProdukRusak("format salah")
    assert terjemahkan_galat_kios(galat) == (
        "Format data produk salah. Periksa kembali empat kolomnya."
    )


def test_kode_produk_duplikat_diterjemahkan() -> None:
    galat = KodeProdukDuplikat("kode sudah ada")
    assert terjemahkan_galat_kios(galat) == (
        "Kode produk sudah digunakan. Gunakan kode yang berbeda."
    )


def test_produk_tidak_ditemukan_diterjemahkan() -> None:
    galat = ProdukTidakDitemukan("produk tidak ada")
    assert terjemahkan_galat_kios(galat) == (
        "Produk tidak ditemukan. Periksa kembali kode produk."
    )


def test_data_kios_umum_diterjemahkan() -> None:
    galat = DataKiosTidakValid("data salah")
    assert terjemahkan_galat_kios(galat) == (
        "Data produk tidak valid. Silakan periksa kembali."
    )


def test_aturan_kios_umum_diterjemahkan() -> None:
    galat = AturanKiosDilanggar("aturan dilanggar")
    assert terjemahkan_galat_kios(galat) == (
        "Tindakan tidak dapat dilakukan karena melanggar aturan Kios."
    )


def test_kios_error_umum_diterjemahkan() -> None:
    galat = KiosError("kesalahan umum")
    assert terjemahkan_galat_kios(galat) == (
        "Terjadi kesalahan pada Kios. Hubungi pengelola."
    )
