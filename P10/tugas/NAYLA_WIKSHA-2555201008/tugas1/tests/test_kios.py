
import pytest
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
from src.model.kios import Kios
from src.model.penerjemah_galat import terjemahkan_galat

HARGA_BERAS = 100_000
STOK_BERAS = 10
HARGA_JUAL_BERAS = 110_000
HARGA_MINYAK = 25_000
STOK_MINYAK = 8


def test_data_barang_valid() -> None:
    barang = Kios("Beras", HARGA_BERAS, STOK_BERAS)

    assert barang.nama_barang == "Beras"
    assert barang.harga_modal == HARGA_BERAS
    assert barang.stok == STOK_BERAS


def test_nama_barang_dihilangkan_spasinya() -> None:
    barang = Kios("  Gula  ", 20_000, 5)

    assert barang.nama_barang == "Gula"


def test_harga_jual_dengan_margin() -> None:
    barang = Kios("Beras", HARGA_BERAS, STOK_BERAS)

    assert barang.harga_jual() == HARGA_JUAL_BERAS


def test_membuat_barang_dari_baris_teks() -> None:
    barang = Kios.dari_baris_teks("Minyak Goreng;25000;8")

    assert barang.nama_barang == "Minyak Goreng"
    assert barang.harga_modal == HARGA_MINYAK
    assert barang.stok == STOK_MINYAK


def test_harga_minimum_valid() -> None:
    assert Kios.harga_wajar(Kios.BATAS_HARGA_MINIMUM)


def test_harga_maksimum_valid() -> None:
    assert Kios.harga_wajar(Kios.BATAS_HARGA_MAKSIMUM)


def test_pencacah_naik_satu() -> None:
    sebelum = Kios.jumlah_produk()
    Kios("Minyak Goreng", HARGA_MINYAK, STOK_MINYAK)
    sesudah = Kios.jumlah_produk()

    assert sesudah - sebelum == 1


def test_harga_di_bawah_minimum_ditolak() -> None:
    assert not Kios.harga_wajar(Kios.BATAS_HARGA_MINIMUM - 1)


def test_harga_di_atas_maksimum_ditolak() -> None:
    assert not Kios.harga_wajar(Kios.BATAS_HARGA_MAKSIMUM + 1)


def test_harga_boolean_ditolak() -> None:
    assert not Kios.harga_wajar(True)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("", HARGA_BERAS, STOK_BERAS)


def test_harga_modal_tidak_wajar_ditolak() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("Gula", 500, STOK_BERAS)


def test_stok_negatif_ditolak() -> None:
    with pytest.raises(StokTidakValid):
        Kios("Beras", HARGA_BERAS, -1)


def test_format_baris_salah_ditolak() -> None:
    with pytest.raises(FormatBarisTidakValid):
        Kios.dari_baris_teks("Beras;100000")


def test_harga_teks_tidak_valid_ditolak() -> None:
    with pytest.raises(AngkaProdukTidakValid):
        Kios.dari_baris_teks("Beras;mahal;10")


def test_stok_teks_tidak_valid_ditolak() -> None:
    with pytest.raises(AngkaProdukTidakValid):
        Kios.dari_baris_teks("Beras;100000;banyak")


def test_baris_bukan_teks_ditolak() -> None:
    with pytest.raises(TypeError):
        Kios.dari_baris_teks(None)  # type: ignore[arg-type]


def test_hierarki_kesalahan_data() -> None:
    assert issubclass(DataProdukTidakValid, KiosError)
    assert issubclass(DataProdukTidakValid, ValueError)


def test_hierarki_kesalahan_usaha() -> None:
    assert issubclass(AturanKiosDilanggar, KiosError)
    assert not issubclass(AturanKiosDilanggar, ValueError)


def test_nama_produk_turunan_kesalahan_data() -> None:
    assert issubclass(NamaProdukTidakValid, DataProdukTidakValid)


def test_harga_produk_turunan_kesalahan_data() -> None:
    assert issubclass(HargaModalTidakValid, DataProdukTidakValid)


def test_stok_produk_turunan_kesalahan_data() -> None:
    assert issubclass(StokTidakValid, DataProdukTidakValid)


def test_format_produk_turunan_kesalahan_data() -> None:
    assert issubclass(FormatBarisTidakValid, DataProdukTidakValid)


def test_angka_produk_turunan_kesalahan_data() -> None:
    assert issubclass(AngkaProdukTidakValid, DataProdukTidakValid)


def test_stok_tidak_cukup_turunan_kesalahan_usaha() -> None:
    assert issubclass(StokTidakCukup, AturanKiosDilanggar)


def test_exception_chaining_angka() -> None:
    with pytest.raises(AngkaProdukTidakValid) as info:
        Kios.dari_baris_teks("Beras;mahal;10")

    assert isinstance(info.value.__cause__, ValueError)


def test_transaksi_berhasil_mengurangi_stok() -> None:
    barang = Kios("Beras", HARGA_BERAS, STOK_BERAS)

    with barang.transaksi():
        barang.kurangi_stok(3)

    assert barang.stok == 7


def test_transaksi_gagal_mengembalikan_stok() -> None:
    barang = Kios("Beras", HARGA_BERAS, STOK_BERAS)

    with pytest.raises(RuntimeError), barang.transaksi():
        barang.kurangi_stok(4)
        raise RuntimeError("Simulasi kegagalan transaksi")

    assert barang.stok == STOK_BERAS


def test_stok_tidak_cukup_ditolak() -> None:
    barang = Kios("Beras", HARGA_BERAS, STOK_BERAS)

    with pytest.raises(StokTidakCukup):
        barang.kurangi_stok(20)


def test_penerjemah_nama_produk() -> None:
    pesan = terjemahkan_galat(NamaProdukTidakValid(""))

    assert pesan == "Nama produk harus diisi."


def test_penerjemah_harga_produk() -> None:
    pesan = terjemahkan_galat(HargaModalTidakValid(""))

    assert "Harga modal" in pesan


def test_penerjemah_stok_tidak_cukup() -> None:
    pesan = terjemahkan_galat(StokTidakCukup(""))

    assert "tidak mencukupi" in pesan


def test_penerjemah_kesalahan_umum() -> None:
    pesan = terjemahkan_galat(KiosError(""))

    assert pesan == "Terjadi kesalahan pada sistem kios."


def test_penerjemah_galat_tidak_dikenal() -> None:
    pesan = terjemahkan_galat(RuntimeError(""))

    assert pesan == "Terjadi kesalahan yang tidak dikenali."
