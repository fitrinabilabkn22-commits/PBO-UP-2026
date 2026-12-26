
"""Pengujian model Kios dan hierarki galat khusus Kios."""

import pytest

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
from src.model.kios import Kios


@pytest.fixture(autouse=True)
def reset_kios() -> None:
    Kios._produk = {}
    Kios._jumlah_produk = 0


def test_kios_menyimpan_data_produk() -> None:
    kios = Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    assert kios.kode == "P001"
    assert kios.nama == "Pupuk Kompos"
    assert kios.harga_modal == 10_000
    assert kios.harga_jual == 12_000


def test_kode_dan_nama_produk_dibersihkan() -> None:
    kios = Kios(" P001 ", " Pupuk Kompos ", 10_000, 12_000)

    assert kios.kode == "P001"
    assert kios.nama == "Pupuk Kompos"


def test_harga_jual_wajar() -> None:
    assert Kios.harga_jual_wajar(10_000, 11_000)


def test_harga_jual_di_bawah_laba_minimum_ditolak() -> None:
    assert not Kios.harga_jual_wajar(10_000, 10_500)


def test_harga_modal_di_bawah_minimum_ditolak() -> None:
    assert not Kios.harga_jual_wajar(500, 1_000)


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Pupuk Kompos", 10_000, 12_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("P001", "  ", 10_000, 12_000)


def test_harga_modal_terlalu_rendah_ditolak() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("P001", "Bibit Cabai", 500, 1_000)


def test_harga_jual_tidak_cukup_ditolak() -> None:
    with pytest.raises(HargaJualTidakWajar):
        Kios("P001", "Pupuk Kompos", 10_000, 10_500)


def test_kode_produk_duplikat_ditolak() -> None:
    Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    with pytest.raises(KodeProdukDuplikat):
        Kios("P001", "Bibit Cabai", 10_000, 12_000)


def test_dari_baris_valid() -> None:
    kios = Kios.dari_baris("P001;Pupuk Kompos;10000;12000")

    assert kios.nama == "Pupuk Kompos"
    assert kios.harga_jual == 12_000


def test_dari_baris_kolom_kurang_ditolak() -> None:
    with pytest.raises(BarisProdukRusak):
        Kios.dari_baris("P001;Pupuk Kompos;10000")


def test_dari_baris_kolom_lebih_ditolak() -> None:
    with pytest.raises(BarisProdukRusak):
        Kios.dari_baris("P001;Pupuk Kompos;10000;12000;catatan")


def test_dari_baris_harga_bukan_angka_ditolak() -> None:
    with pytest.raises(BarisProdukRusak) as info:
        Kios.dari_baris("P001;Pupuk Kompos;modal;12000")

    assert isinstance(info.value.__cause__, ValueError)


def test_dari_baris_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios.dari_baris("P001; ;10000;12000")


def test_format_rupiah() -> None:
    assert Kios.format_rupiah(12_000) == "Rp12.000"


def test_pencacah_produk_bertambah() -> None:
    Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    assert Kios.jumlah_produk() == 1


def test_mencari_produk_berhasil() -> None:
    produk = Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    hasil = Kios.cari_produk("P001")

    assert hasil is produk


def test_mencari_produk_tidak_ditemukan() -> None:
    with pytest.raises(ProdukTidakDitemukan):
        Kios.cari_produk("P999")


def test_menghapus_produk_berhasil() -> None:
    Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    Kios.hapus_produk("P001")

    assert Kios.jumlah_produk() == 0


def test_menghapus_produk_tidak_ditemukan() -> None:
    with pytest.raises(ProdukTidakDitemukan):
        Kios.hapus_produk("P999")


def test_transaksi_gagal_mengembalikan_produk_baru() -> None:
    Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    with pytest.raises(RuntimeError):
        with Kios.transaksi():
            Kios("P002", "Bibit Cabai", 10_000, 12_000)
            raise RuntimeError("transaksi gagal")

    assert Kios.jumlah_produk() == 1
    assert Kios.cari_produk("P001").nama == "Pupuk Kompos"

    with pytest.raises(ProdukTidakDitemukan):
        Kios.cari_produk("P002")


def test_transaksi_gagal_memulihkan_produk_yang_dihapus() -> None:
    Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    with pytest.raises(RuntimeError):
        with Kios.transaksi():
            Kios.hapus_produk("P001")
            raise RuntimeError("transaksi gagal")

    assert Kios.jumlah_produk() == 1
    assert Kios.cari_produk("P001").nama == "Pupuk Kompos"


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    with Kios.transaksi():
        Kios("P001", "Pupuk Kompos", 10_000, 12_000)

    assert Kios.jumlah_produk() == 1


def test_galat_kios_memiliki_dua_cabang() -> None:
    assert issubclass(DataKiosTidakValid, KiosError)
    assert issubclass(AturanKiosDilanggar, KiosError)


def test_cabang_data_mewarisi_value_error() -> None:
    assert issubclass(DataKiosTidakValid, ValueError)


def test_cabang_aturan_tidak_mewarisi_value_error() -> None:
    assert not issubclass(AturanKiosDilanggar, ValueError)


def test_semua_galat_kios_mewarisi_kelas_induk() -> None:
    kelas_turunan = (
        DataKiosTidakValid,
        KodeProdukTidakValid,
        NamaProdukTidakValid,
        HargaModalTidakValid,
        HargaJualTidakWajar,
        BarisProdukRusak,
        AturanKiosDilanggar,
        KodeProdukDuplikat,
        ProdukTidakDitemukan,
    )

    assert all(issubclass(kelas, KiosError) for kelas in kelas_turunan)
