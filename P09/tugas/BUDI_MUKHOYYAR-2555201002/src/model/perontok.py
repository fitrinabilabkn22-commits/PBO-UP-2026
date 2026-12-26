
from typing import Final

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mesin perontok padi dengan minimum sewa dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2
    JUMLAH_KOLOM_CSV: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise ValueError(
                f"kapasitas harus lebih dari nol, diterima {kapasitas}"
            )

        self._kapasitas = kapasitas

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError(
                "Baris harus berisi kode, nama, tarif harian, dan kapasitas."
            )

        kode, nama, tarif_teks, kapasitas_teks = bagian

        try:
            tarif = int(tarif_teks.strip())
            kapasitas = int(kapasitas_teks.strip())
        except ValueError as exc:
            raise ValueError(
                "Tarif harian dan kapasitas harus berupa angka."
            ) from exc

        return cls(kode.strip(), nama.strip(), tarif, kapasitas)

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menagih sekurang-kurangnya dua hari."""
        if jumlah_hari <= 0:
            raise ValueError("jumlah hari harus lebih dari nol")

        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Perontok tidak memiliki biaya tambahan."""
        del jumlah_hari
        return 0

    def syarat_pemakaian(self) -> str:
        """Syarat penggunaan mesin perontok."""
        return "Penyewaan minimal dua hari."
