
"""Model domain: traktor pertanian."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class Traktor(AlatTani):
    """Alat pertanian berupa traktor."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        tenaga_kuda: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise DataTidakValid("tenaga kuda harus lebih dari nol")

        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        return self._tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator selama masa sewa."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Harus dioperasikan oleh operator."

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Traktor:
        """Membuat traktor dari kode;nama;tarif;tenaga_kuda."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisPendataanRusak(
                "baris traktor harus berisi 4 bagian"
            )

        kode, nama, tarif, tenaga_kuda = bagian

        try:
            tarif_int = int(tarif.strip())
            tenaga_kuda_int = int(tenaga_kuda.strip())
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "data angka traktor tidak valid"
            ) from penyebab

        return cls(
            kode.strip(),
            nama.strip(),
            tarif_int,
            tenaga_kuda_int,
        )
