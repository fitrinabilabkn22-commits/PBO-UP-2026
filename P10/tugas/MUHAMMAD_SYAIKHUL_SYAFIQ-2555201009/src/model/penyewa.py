
"""Model domain: petani yang menyewa alat dari UPJA."""

from src.model.alamat import Alamat
from src.model.galat import (
    DataTidakValid,
    NikTidakValid,
    TeleponTidakValid,
)


class Penyewa:
    """Identitas seorang petani yang menyewa alat dari UPJA."""

    def __init__(
        self,
        nik: str,
        nama: str,
        alamat: Alamat,
        telepon: str = "-",
    ) -> None:
        if len(nik) != 16 or not nik.isdigit():
            raise NikTidakValid("NIK harus terdiri dari 16 digit")

        if not nama.strip():
            raise DataTidakValid("nama tidak boleh kosong")

        self._nik = nik
        self._nama = nama
        self._alamat = alamat
        self._telepon = "-"
        self.telepon = telepon

    @property
    def nik(self) -> str:
        return self._nik

    @property
    def alamat(self) -> Alamat:
        return self._alamat

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def telepon(self) -> str:
        return self._telepon

    @telepon.setter
    def telepon(self, nilai: str) -> None:
        if nilai == "-":
            self._telepon = nilai
            return

        bersih = nilai.replace("-", "").replace(" ", "")

        if not bersih.isdigit() or len(bersih) < 10:
            raise TeleponTidakValid(
                "telepon harus berupa angka dengan minimal 10 digit"
            )

        self._telepon = nilai

    def identitas(self) -> str:
        """Mengembalikan baris identitas singkat untuk nota sewa."""
        return f"{self._nama} ({self._nik}) — {self._alamat.singkat()}"

    def kontak(self) -> str:
        """Mengembalikan keterangan cara menghubungi penyewa."""
        if self._telepon == "-":
            return f"{self._nama} belum mencantumkan nomor telepon"

        return f"{self._nama} dapat dihubungi di {self._telepon}"
