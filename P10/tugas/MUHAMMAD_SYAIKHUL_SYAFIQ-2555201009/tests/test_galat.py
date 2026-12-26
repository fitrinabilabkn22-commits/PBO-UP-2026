
"""Pengujian hierarki exception SIPALA."""

from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    BarisPendataanRusak,
    BatasAlatTerlampaui,
    DataTidakValid,
    HariTidakValid,
    NikTidakValid,
    SipalaError,
    TarifTidakValid,
    TeleponTidakValid,
    TransaksiTerkunci,
)


def test_sipala_error_merupakan_exception() -> None:
    assert issubclass(SipalaError, Exception)


def test_data_tidak_valid_mewarisi_value_error() -> None:
    assert issubclass(DataTidakValid, ValueError)
    assert issubclass(DataTidakValid, SipalaError)


def test_tarif_tidak_valid_mewarisi_data_tidak_valid() -> None:
    assert issubclass(TarifTidakValid, DataTidakValid)


def test_nik_tidak_valid_mewarisi_data_tidak_valid() -> None:
    assert issubclass(NikTidakValid, DataTidakValid)


def test_hari_tidak_valid_mewarisi_data_tidak_valid() -> None:
    assert issubclass(HariTidakValid, DataTidakValid)


def test_telepon_tidak_valid_mewarisi_data_tidak_valid() -> None:
    assert issubclass(TeleponTidakValid, DataTidakValid)


def test_baris_pendataan_rusak_mewarisi_data_tidak_valid() -> None:
    assert issubclass(BarisPendataanRusak, DataTidakValid)


def test_aturan_usaha_dilanggar_mewarisi_sipala_error() -> None:
    assert issubclass(AturanUsahaDilanggar, SipalaError)
    assert not issubclass(AturanUsahaDilanggar, ValueError)


def test_alat_duplikat_mewarisi_aturan_usaha() -> None:
    assert issubclass(AlatSudahAdaDalamSewa, AturanUsahaDilanggar)


def test_batas_alat_mewarisi_aturan_usaha() -> None:
    assert issubclass(BatasAlatTerlampaui, AturanUsahaDilanggar)


def test_transaksi_terkunci_mewarisi_aturan_usaha() -> None:
    assert issubclass(TransaksiTerkunci, AturanUsahaDilanggar)
