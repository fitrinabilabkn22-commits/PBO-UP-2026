
"""Pengujian model Kios, inventaris, dan penanganan galat."""

import pytest

from src.model.galat import (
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
from src.model.inventaris import InventarisKios
from src.model.kios import Kios
from src.model.penerjemah import terjemahkan_galat


def buat_produk(
    kode: str = "P001",
    nama: str = "Beras",
    harga: int = 10000,
    stok: int = 10,
) -> Kios:
    """Membuat produk untuk kebutuhan pengujian."""
    return Kios(kode, nama, harga, stok)


def test_produk_valid() -> None:
    produk = buat_produk()

    assert produk.kode == "P001"
    assert produk.nama == "Beras"
    assert produk.harga_modal == 10000
    assert produk.stok == 10


def test_kode_kosong() -> None:
    with pytest.raises(KodeProdukTidakValid) as hasil:
        buat_produk(kode="   ")

    assert type(hasil.value) is KodeProdukTidakValid


def test_nama_kosong() -> None:
    with pytest.raises(NamaProdukTidakValid) as hasil:
        buat_produk(nama="   ")

    assert type(hasil.value) is NamaProdukTidakValid


def test_harga_modal_nol() -> None:
    with pytest.raises(HargaModalTidakValid) as hasil:
        buat_produk(harga=0)

    assert type(hasil.value) is HargaModalTidakValid


def test_stok_negatif() -> None:
    with pytest.raises(StokTidakValid) as hasil:
        buat_produk(stok=-1)

    assert type(hasil.value) is StokTidakValid


def test_data_tidak_valid_merupakan_value_error() -> None:
    assert issubclass(DataKiosTidakValid, ValueError)


def test_galat_kios_memiliki_induk_khusus() -> None:
    assert issubclass(DataKiosTidakValid, KiosError)
    assert issubclass(StokTidakCukup, KiosError)


def test_harga_jual() -> None:
    produk = buat_produk(harga=10000)

    assert produk.hitung_harga_jual() == 11000


def test_format_rupiah() -> None:
    assert Kios.format_rupiah(15000) == "Rp15.000"


def test_baris_csv_valid() -> None:
    produk = Kios.dari_baris_csv("P002;Gula;12000;5")

    assert produk.kode == "P002"
    assert produk.nama == "Gula"
    assert produk.harga_modal == 12000
    assert produk.stok == 5


def test_baris_csv_tidak_lengkap() -> None:
    with pytest.raises(BarisProdukTidakValid) as hasil:
        Kios.dari_baris_csv("P002;Gula;12000")

    assert type(hasil.value) is BarisProdukTidakValid


def test_exception_chaining_harga_csv() -> None:
    with pytest.raises(HargaModalTidakValid) as hasil:
        Kios.dari_baris_csv("P002;Gula;bukanangka;5")

    assert type(hasil.value) is HargaModalTidakValid
    assert isinstance(hasil.value.__cause__, ValueError)


def test_tambah_produk_ke_inventaris() -> None:
    inventaris = InventarisKios()
    produk = buat_produk()

    inventaris.tambah_produk(produk)

    assert inventaris.cari_produk("P001") is produk


def test_produk_duplikat() -> None:
    inventaris = InventarisKios()
    inventaris.tambah_produk(buat_produk())

    with pytest.raises(ProdukDuplikat) as hasil:
        inventaris.tambah_produk(buat_produk())

    assert type(hasil.value) is ProdukDuplikat


def test_produk_tidak_ditemukan() -> None:
    inventaris = InventarisKios()

    with pytest.raises(ProdukTidakDitemukan) as hasil:
        inventaris.cari_produk("TIDAK-ADA")

    assert type(hasil.value) is ProdukTidakDitemukan


def test_penjualan_mengurangi_stok() -> None:
    inventaris = InventarisKios()
    inventaris.tambah_produk(buat_produk(stok=10))

    inventaris.jual_produk("P001", 3)

    assert inventaris.cari_produk("P001").stok == 7


def test_penjualan_melebihi_stok() -> None:
    inventaris = InventarisKios()
    inventaris.tambah_produk(buat_produk(stok=2))

    with pytest.raises(StokTidakCukup) as hasil:
        inventaris.jual_produk("P001", 5)

    assert type(hasil.value) is StokTidakCukup


def test_jumlah_penjualan_tidak_valid() -> None:
    inventaris = InventarisKios()
    inventaris.tambah_produk(buat_produk())

    with pytest.raises(StokTidakValid) as hasil:
        inventaris.jual_produk("P001", 0)

    assert type(hasil.value) is StokTidakValid


def test_rollback_stok_dan_produk_baru() -> None:
    inventaris = InventarisKios()
    produk_awal = buat_produk(stok=10)
    inventaris.tambah_produk(produk_awal)
    jumlah_sebelum = Kios.jumlah_produk()

    with pytest.raises(RuntimeError):
        with inventaris.transaksi():
            inventaris.jual_produk("P001", 4)
            inventaris.tambah_produk(
                buat_produk(
                    kode="P002",
                    nama="Gula",
                    harga=12000,
                    stok=5,
                )
            )
            raise RuntimeError("simulasi kegagalan transaksi")

    assert inventaris.cari_produk("P001").stok == 10
    assert "P002" not in inventaris.produk
    assert inventaris.cari_produk("P001") is produk_awal
    assert Kios.jumlah_produk() == jumlah_sebelum


def test_translator_galat() -> None:
    pesan = terjemahkan_galat(
        ProdukTidakDitemukan("produk tidak ada")
    )

    assert "tidak ditemukan" in pesan.lower()


def test_translator_galat_umum() -> None:
    pesan = terjemahkan_galat(Exception("galat umum"))

    assert "tidak dikenali" in pesan.lower()
