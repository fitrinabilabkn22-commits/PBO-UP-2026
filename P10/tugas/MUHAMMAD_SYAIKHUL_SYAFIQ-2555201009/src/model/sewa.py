
"""Model domain: transaksi penyewaan alat pertanian."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa


class Sewa:
    """Transaksi penyewaan alat oleh seorang penyewa."""

    BATAS_ALAT_PER_SEWA: int = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise DataTidakValid("nomor sewa tidak boleh kosong")

        self._nomor = nomor.strip()
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIBUAT

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        return self._penyewa

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        return tuple(self._baris)

    @property
    def jumlah_alat(self) -> int:
        return len(self._baris)

    @property
    def status(self) -> StatusSewa:
        """Mengembalikan status transaksi."""
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status transaksi dengan nilai Enum yang valid."""
        if not isinstance(status, StatusSewa):
            raise DataTidakValid("status sewa tidak valid")

        self._status = status

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        """Menambahkan alat selama transaksi masih dapat diubah."""
        if self._status in (
            StatusSewa.SELESAI,
            StatusSewa.DIBATALKAN,
        ):
            raise TransaksiTerkunci(
                "alat tidak dapat ditambahkan pada transaksi ini"
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                "maksimal 10 alat dalam satu transaksi"
            )

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    "alat yang sama tidak boleh ditambahkan dua kali"
                )

        baris_baru = BarisSewa(alat, jumlah_hari)
        self._baris.append(baris_baru)

    def total(self) -> int:
        """Menghitung total biaya seluruh alat dalam transaksi."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Menyusun nota transaksi penyewaan."""
        garis = "-" * 68
        rincian = "\n".join(
            baris.baris_nota() for baris in self._baris
        )

        if not rincian:
            rincian = "Belum ada alat yang disewa."

        total_rupiah = AlatTani.format_rupiah(self.total())

        return (
            f"NOTA SEWA {self._nomor}\n"
            f"{self._penyewa.identitas()}\n"
            f"STATUS: {self._status.value}\n"
            f"{garis}\n"
            f"{rincian}\n"
            f"{garis}\n"
            f"TOTAL{' ' * 53}{total_rupiah}"
        )

    @contextmanager
    def transaksi(self) -> Iterator["Sewa"]:
        """Memulihkan daftar alat jika terjadi kesalahan dalam transaksi."""
        semula = list(self._baris)

        try:
            yield self
        except Exception:
            self._baris = semula
            raise
