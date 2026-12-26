
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa


class Sewa:
    """Satu transaksi penyewaan seorang penyewa dan alatnya."""

    BATAS_ALAT_PER_SEWA: int = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise ValueError("nomor sewa tidak boleh kosong")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        return self._penyewa

    @property
    def status(self) -> StatusSewa:
        return self._status

    @status.setter
    def status(self, nilai: StatusSewa) -> None:
        if not isinstance(nilai, StatusSewa):
            raise TypeError("status harus menggunakan StatusSewa")

        self._status = nilai

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan daftar baris sewa dalam bentuk tuple."""
        return tuple(self._baris)

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        if not self._status.boleh_diubah():
            raise ValueError(
                "Transaksi tidak dapat diubah karena statusnya "
                f"{self._status.value}."
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise ValueError(
                "Jumlah alat yang disewa telah mencapai batas maksimum"
            )

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise ValueError(
                    f"alat {alat.kode} sudah ada dalam transaksi ini"
                )

        self._baris.append(BarisSewa(alat, jumlah_hari))
