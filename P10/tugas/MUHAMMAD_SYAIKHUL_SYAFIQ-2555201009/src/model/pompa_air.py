
"""Model domain: pompa air pertanian."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class PompaAir(AlatTani):
    """Alat pertanian berupa pompa air."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise DataTidakValid("debit harus lebih dari nol")

        self._debit = debit

    @property
    def debit(self) -> int:
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung kebutuhan solar per hari."""
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar selama masa sewa."""
        return (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan pompa air."""
        return "Pastikan sumber air tersedia sebelum digunakan."

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        """Membuat pompa dari kode;nama;tarif;debit."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisPendataanRusak(
                "baris pompa harus berisi 4 bagian"
            )

        kode, nama, tarif, debit = bagian

        try:
            tarif_int = int(tarif.strip())
            debit_int = int(debit.strip())
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "data angka pompa tidak valid"
            ) from penyebab

        return cls(
            kode.strip(),
            nama.strip(),
            tarif_int,
            debit_int,
        )
