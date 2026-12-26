
from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class PompaAir(AlatTani):
    """Mewakili alat tani berupa pompa air."""

    HARGA_SOLAR_PER_LITER = 7_000
    LITER_PER_SERATUS_DEBIT = 3
    JUMLAH_KOLOM_CSV = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise DataTidakValid("Debit harus lebih dari nol")

        self._debit = debit

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        """Membuat objek pompa air dari baris CSV."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris harus berisi kode, nama, tarif, dan debit"
            )

        kode, nama, tarif_teks, debit_teks = bagian

        try:
            tarif = int(tarif_teks)
            debit = int(debit_teks)
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Tarif dan debit harus berupa angka"
            ) from penyebab

        return cls(kode.strip(), nama.strip(), tarif, debit)

    @property
    def debit(self) -> int:
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung konsumsi solar pompa air per hari."""
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar berdasarkan jumlah hari."""
        solar_per_hari = self.konsumsi_solar_harian()
        biaya_solar = solar_per_hari * self.HARGA_SOLAR_PER_LITER
        return biaya_solar * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian pompa air."""
        return "Gunakan bahan bakar solar dan pastikan sumber air tersedia."
