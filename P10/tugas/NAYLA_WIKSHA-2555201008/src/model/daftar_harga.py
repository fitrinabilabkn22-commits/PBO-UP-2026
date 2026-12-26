from src.model.galat import DataTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Mengelola daftar biaya sewa seluruh alat tani."""

    def __init__(self, alat: list[Sewaan]) -> None:
        if not alat:
            raise DataTidakValid(
                "daftar harga tidak dapat disusun dari daftar kosong"
            )

        self._alat = list(alat)

    @property
    def jumlah_alat(self) -> int:
        return len(self._alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def harga_satu_alat(
        self, kode: str, jumlah_hari: int
    ) -> tuple[str, int] | None:
        for alat in self._alat:
            if alat.kode == kode:
                return alat.nama, alat.biaya_sewa(jumlah_hari)

        return None

    def termurah(self, jumlah_hari: int) -> Sewaan:
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )
