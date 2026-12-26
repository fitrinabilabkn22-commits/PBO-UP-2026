
"""Pengujian untuk kelas Sewa dan BarisSewa."""

import pytest
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    HariTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.perontok import Perontok
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


class AlatUji(AlatTani):
    """Alat konkret untuk kebutuhan pengujian."""

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        return 0

    def syarat_pemakaian(self) -> str:
        return "Tidak ada syarat khusus."


def buat_alat(kode: str = "TR-01") -> AlatTani:
    return AlatUji(kode, "Traktor", 150_000)


def buat_penyewa() -> Penyewa:
    alamat = Alamat(
        dusun="Kampung Baru",
        desa="Penyasawan",
        kecamatan="Kampar",
    )
    return Penyewa(
        nik="1234567890123456",
        nama="Budi Santoso",
        alamat=alamat,
        telepon="081234567890",
    )


def buat_sewa() -> Sewa:
    return Sewa("SW-001", buat_penyewa())


# ============================================================
# PENGUJIAN BARIS SEWA
# ============================================================

def test_baris_sewa_menghitung_subtotal() -> None:
    baris = BarisSewa(buat_alat(), 3)
    assert baris.subtotal() == 450_000


def test_baris_sewa_menolak_jumlah_hari_nol() -> None:
    with pytest.raises(HariTidakValid):
        BarisSewa(buat_alat(), 0)


def test_baris_sewa_menolak_jumlah_hari_negatif() -> None:
    with pytest.raises(HariTidakValid):
        BarisSewa(buat_alat(), -1)


def test_baris_sewa_menyimpan_snapshot_tarif() -> None:
    alat = buat_alat()
    baris = BarisSewa(alat, 3)

    alat.tarif_harian = 175_000

    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 450_000


def test_baris_sewa_menyimpan_kode_alat() -> None:
    baris = BarisSewa(buat_alat("TR-02"), 2)
    assert baris.kode_alat == "TR-02"


def test_baris_sewa_menyimpan_jumlah_hari() -> None:
    baris = BarisSewa(buat_alat(), 5)
    assert baris.jumlah_hari == 5


def test_baris_sewa_menghasilkan_nota() -> None:
    baris = BarisSewa(buat_alat(), 2)

    assert "TR-01" in baris.baris_nota()
    assert "Rp150.000" in baris.baris_nota()
    assert "Rp300.000" in baris.baris_nota()


def test_baris_sewa_menghitung_biaya_tambahan_traktor() -> None:
    traktor = Traktor("TR-03", "Traktor", 150_000, 50)
    baris = BarisSewa(traktor, 3)

    assert baris.subtotal() == 750_000


def test_baris_sewa_menerapkan_minimum_hari_perontok() -> None:
    perontok = Perontok("PR-01", "Perontok", 400_000, 10)
    baris = BarisSewa(perontok, 1)

    assert baris.jumlah_hari == 2
    assert baris.subtotal() == 800_000


# ============================================================
# PENGUJIAN SEWA
# ============================================================

def test_sewa_menolak_nomor_kosong() -> None:
    with pytest.raises(DataTidakValid):
        Sewa("", buat_penyewa())


def test_sewa_menolak_nomor_berisi_spasi() -> None:
    with pytest.raises(DataTidakValid):
        Sewa("   ", buat_penyewa())


def test_sewa_status_awal_dipesan() -> None:
    sewa = buat_sewa()
    assert sewa.status is StatusSewa.DIPESAN


def test_sewa_mengubah_status() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BERJALAN)

    assert sewa.status is StatusSewa.BERJALAN


def test_sewa_menolak_status_tidak_valid() -> None:
    sewa = buat_sewa()

    with pytest.raises(TypeError):
        sewa.ubah_status("SELESAI")  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "status",
    [StatusSewa.SELESAI, StatusSewa.BATAL],
)
def test_sewa_menolak_penambahan_alat_pada_status_terminal(
    status: StatusSewa,
) -> None:
    sewa = buat_sewa()
    sewa.ubah_status(status)

    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(buat_alat(), 2)


def test_sewa_menambahkan_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 3)

    assert len(sewa.baris) == 1


def test_sewa_menolak_alat_duplikat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 2)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(buat_alat(), 3)


def test_sewa_menolak_lebih_dari_sepuluh_alat() -> None:
    sewa = buat_sewa()

    for nomor in range(10):
        alat = buat_alat(f"TR-{nomor:02d}")
        sewa.tambah_alat(alat, 1)

    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(buat_alat("TR-10"), 1)


def test_sewa_baris_berupa_tuple() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 2)

    assert isinstance(sewa.baris, tuple)


def test_sewa_menghitung_total() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat("TR-01"), 3)
    sewa.tambah_alat(
        AlatUji("TR-02", "Cultivator", 200_000),
        3,
    )

    assert sewa.total() == 1_050_000


def test_sewa_menghasilkan_nota() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 3)

    nota = sewa.nota()

    assert "NOTA SEWA SW-001" in nota
    assert "Budi Santoso" in nota
    assert "TR-01" in nota
    assert "TOTAL: Rp450.000" in nota


def test_sewa_transaksi_mengembalikan_baris_jika_gagal() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat("TR-01"), 2)

    with pytest.raises(AlatSudahAdaDalamSewa), sewa.transaksi():
        sewa.tambah_alat(
            AlatUji("TR-02", "Cultivator", 200_000),
            3,
        )
        sewa.tambah_alat(buat_alat("TR-01"), 1)

    assert len(sewa.baris) == 1
    assert sewa.baris[0].kode_alat == "TR-01"
