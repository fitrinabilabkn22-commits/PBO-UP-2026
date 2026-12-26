
"""Model domain: petugas UPJA yang melayani penyewaan."""

from dataclasses import dataclass
from typing import Final


@dataclass(frozen=True)
class PeriodeTugas:
    """Objek nilai beku untuk rentang waktu atau hari bertugas."""

    hari_mulai: str
    hari_selesai: str

    def __post_init__(self) -> None:
        if not self.hari_mulai.strip() or not self.hari_selesai.strip():
            raise ValueError("hari mulai dan selesai tidak boleh kosong")


class Petugas:
    """Petugas UPJA yang melayani penyewaan alat pertanian."""

    TARIF_MAKSIMUM: Final[int] = 1_000_000

    def __init__(
        self,
        nama: str,
        jabatan: str,
        periode: PeriodeTugas,
        tarif_per_jam: int = 100_000,
    ) -> None:
        if not nama.strip():
            raise ValueError("nama petugas tidak boleh kosong")

        self._nama = nama
        self._jabatan = jabatan
        self._periode = periode
        self._tarif_per_jam = 0
        self.tarif_per_jam = tarif_per_jam

    @property
    def nama(self) -> str:
        """Baca-saja: nama petugas tidak dapat diubah."""
        return self._nama

    @property
    def jabatan(self) -> str:
        """Baca-saja: jabatan awal petugas."""
        return self._jabatan

    @property
    def periode(self) -> PeriodeTugas:
        """Baca-saja: periode tugas bersifat tetap."""
        return self._periode

    @property
    def tarif_per_jam(self) -> int:
        """Tarif per jam dapat disesuaikan dengan aturan UPJA."""
        return self._tarif_per_jam

    @tarif_per_jam.setter
    def tarif_per_jam(self, nilai: int) -> None:
        if nilai <= 0:
            raise ValueError(
                f"tarif harus lebih dari nol, diterima {nilai}"
            )

        if nilai > self.TARIF_MAKSIMUM:
            raise ValueError(f"tarif tidak wajar, diterima {nilai}")

        self._tarif_per_jam = nilai

    def hitung_pendapatan(self, jumlah_jam: int) -> int:
        """Menghitung pendapatan petugas berdasarkan jam kerja."""
        if jumlah_jam < 0:
            raise ValueError("jumlah jam kerja tidak boleh minus")

        return self._tarif_per_jam * jumlah_jam

    def cetak_identitas(self) -> str:
        """Mengembalikan informasi ringkas identitas petugas."""
        format_uang = f"{self._tarif_per_jam:,.0f}".replace(",", ".")

        return (
            f"{self._nama} ({self._jabatan}) "
            f"[{self._periode.hari_mulai} s.d "
            f"{self._periode.hari_selesai}] "
            f"— Tarif: Rp {format_uang}"
        )
