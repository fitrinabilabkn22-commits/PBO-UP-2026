
"""Pengujian untuk kelas abstrak AlatTani."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_alat_tani_merupakan_kelas_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("TR-01", "Traktor", 150000)  # type: ignore[abstract]

def test_biaya_sewa_traktor_tiga_hari() -> None:
    alat = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)
    assert alat.biaya_sewa(3) == 750000


def test_dua_objek_punya_data_sendiri() -> None:
    traktor = Traktor("TR-01", "Traktor", 150000, 8)
    pompa = PompaAir("PA-01", "Pompa", 75000, 100)
    assert traktor.biaya_sewa(1) != pompa.biaya_sewa(1)


def test_keterangan_format_rupiah() -> None:
    alat = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)
    assert alat.keterangan() == "[TR-01] Traktor Roda Dua — Rp150.000/hari"


def test_biaya_sewa_nol_hari_ditolak() -> None:
    alat = Traktor("TR-01", "Traktor", 150000, 8)
    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_tarif_minus_ditolak_sejak_konstruktor() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", -5000, 8)


def test_tarif_nol_ditolak_sejak_konstruktor() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 0, 8)


def test_tarif_minus_ditolak_lewat_setter() -> None:
    alat = Traktor("TR-01", "Traktor", 150000, 8)
    with pytest.raises(ValueError):
        alat.tarif_harian = -5000
    assert alat.tarif_harian == 150000


def test_tarif_tidak_wajar_ditolak() -> None:
    alat = Traktor("TR-01", "Traktor", 150000, 8)
    with pytest.raises(ValueError):
        alat.tarif_harian = 6_000_000


def test_kode_tidak_punya_setter() -> None:
    alat = Traktor("TR-01", "Traktor", 150000, 8)
    with pytest.raises(AttributeError):
        alat.kode = "TR-99"  # type: ignore[misc]


def test_nama_tidak_punya_setter() -> None:
    alat = Traktor("TR-01", "Traktor", 150000, 8)
    with pytest.raises(AttributeError):
        alat.nama = "Traktor Baru"  # type: ignore[misc]


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("   ", "Traktor", 150000, 8)
