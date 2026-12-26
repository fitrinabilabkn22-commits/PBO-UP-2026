
from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class Perontok(AlatTani):
    """Mewakili alat tani berupa mesin perontok."""

    MINIMUM_HARI_SEWA = 2
    JUMLAH_KOLOM_CSV = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise DataTidakValid("Kapasitas harus lebih dari nol")

        self._kapasitas = kapasitas

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        """Membuat objek mesin perontok dari baris CSV."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris harus berisi kode, nama, tarif, dan kapasitas"
            )

        kode, nama, tarif_teks, kapasitas_teks = bagian

        try:
            tarif = int(tarif_teks)
            kapasitas = int(kapasitas_teks)
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Tarif dan kapasitas harus berupa angka"
            ) from penyebab

        return cls(kode.strip(), nama.strip(), tarif, kapasitas)

    @property
    def kapasitas(self) -> int:
        return self._kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menetapkan minimum masa sewa dua hari."""
        hari = super().hari_ditagih(jumlah_hari)
        return max(hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Mesin perontok tidak memiliki biaya tambahan."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian mesin perontok."""
        return "Kapasitas mesin harus disesuaikan dengan kebutuhan panen."
