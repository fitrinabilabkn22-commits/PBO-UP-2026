"""Pengujian khusus fitur eksepsi dan transaksi P10."""

import pytest

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
)
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa


class AlatUji(AlatTani):
    """Implementasi konkret untuk pengujian P10."""

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        return 0

    def syarat_pemakaian(self) -> str:
        return "Untuk pengujian."


def buat_alat(kode: str = "TR-01") -> AlatUji:
    return AlatUji(kode, "Traktor", 150_000)


def buat_penyewa() -> Penyewa:
    alamat = Alamat("Pulau Jambu", "Kuok", "Kampar")
    return Penyewa("1406012509900001", "Budi Santoso", alamat)


def test_hierarki_exception_sipala() -> None:
    assert issubclass(DataTidakValid, SipalaError)
    assert issubclass(DataTidakValid, ValueError)
    assert issubclass(AturanUsahaDilanggar, SipalaError)
    assert not issubclass(AturanUsahaDilanggar, ValueError)


def test_baca_rupiah_menerima_format_rupiah() -> None:
    assert AlatTani.baca_rupiah("Rp150.000") == 150_000


def test_baca_rupiah_menerima_angka_tanpa_pemisah() -> None:
    assert AlatTani.baca_rupiah("150000") == 150_000


def test_baca_rupiah_menolak_format_tidak_valid() -> None:
    with pytest.raises(TarifTidakValid):
        AlatTani.baca_rupiah("seratus ribu")


def test_baca_rupiah_menyimpan_exception_asli() -> None:
    with pytest.raises(TarifTidakValid) as hasil:
        AlatTani.baca_rupiah("bukan angka")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_baca_rupiah_menolak_tarif_di_bawah_minimum() -> None:
    with pytest.raises(TarifTidakValid):
        AlatTani.baca_rupiah("Rp5.000")


def test_baca_rupiah_menolak_tarif_di_atas_maksimum() -> None:
    with pytest.raises(TarifTidakValid):
        AlatTani.baca_rupiah("Rp6.000.000")


def test_transaksi_menyimpan_perubahan_jika_berhasil() -> None:
    sewa = Sewa("SW-01", buat_penyewa())

    with sewa.transaksi():
        sewa.tambah_alat(buat_alat("TR-01"), 2)
        sewa.tambah_alat(buat_alat("TR-02"), 3)

    assert sewa.jumlah_alat() == 2


def test_transaksi_mengembalikan_data_jika_gagal() -> None:
    sewa = Sewa("SW-02", buat_penyewa())
    alat_awal = buat_alat("TR-01")
    sewa.tambah_alat(alat_awal, 2)

    with pytest.raises(RuntimeError, match="simulasi gagal"):
        with sewa.transaksi():
            sewa.tambah_alat(buat_alat("TR-02"), 3)
            raise RuntimeError("simulasi gagal")

    assert sewa.jumlah_alat() == 1
    assert sewa.baris[0].kode_alat == "TR-01"
    assert sewa.baris[0].alat is alat_awal


def test_transaksi_meneruskan_exception_asli() -> None:
    sewa = Sewa("SW-03", buat_penyewa())

    with pytest.raises(AlatSudahAdaDalamSewa):
        with sewa.transaksi():
            sewa.tambah_alat(buat_alat("TR-01"), 2)
            sewa.tambah_alat(buat_alat("TR-01"), 3)

    assert sewa.jumlah_alat() == 0
