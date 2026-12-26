
import pytest
from src.model.alat_tani import AlatTani
from src.model.galat import (
    AturanUsahaDilanggar,
    DataTidakValid,
    SipalaError,
    TarifTidakValid,
)


def test_data_tidak_valid_merupakan_value_error_dan_sipala_error() -> None:
    galat = DataTidakValid("data salah")

    assert isinstance(galat, ValueError)
    assert isinstance(galat, SipalaError)


def test_aturan_usaha_dilanggar_bukan_value_error() -> None:
    galat = AturanUsahaDilanggar("aturan dilanggar")

    assert isinstance(galat, SipalaError)
    assert not isinstance(galat, ValueError)


def test_baca_rupiah_menyimpan_penyebab_asli() -> None:
    with pytest.raises(TarifTidakValid) as hasil:
        AlatTani.baca_rupiah("tarif tidak valid")

    assert isinstance(hasil.value.__cause__, ValueError)
