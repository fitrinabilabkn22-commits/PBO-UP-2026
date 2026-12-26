"""Model domain: alat yang disewakan UPJA."""

from abc import ABC, abstractmethod
from types import NotImplementedType
from typing import Final

from src.model.galat import (
    BarisPendataanRusak,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Satu unit alat pertanian beserta tarif hariannya."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"

    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        if not kode.strip():
            raise BarisPendataanRusak("kode tidak boleh kosong")
        if not nama.strip():
            raise BarisPendataanRusak("nama tidak boleh kosong")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""
        ...

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat."""
        ...

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def tarif_harian(self) -> int:
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if not AlatTani.tarif_wajar(nilai):
            minimum = AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)
            maksimum = AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)
            raise TarifTidakValid(
                f"tarif harus antara {minimum} dan {maksimum}"
            )
        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa kewajaran tarif tanpa membuat objek."""
        return AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah bilangan menjadi format rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah teks rupiah Indonesia menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"format tarif tidak valid: {teks!r}"
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang berhasil didaftarkan."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek dari baris berkode;nama;tarif."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 3:
            raise BarisPendataanRusak(
                "baris harus berisi kode, nama, dan tarif"
            )

        kode, nama, tarif = bagian

        if not kode.strip() or not nama.strip():
            raise BarisPendataanRusak("kode dan nama tidak boleh kosong")

        try:
            nilai_tarif = int(tarif.strip())
        except ValueError as penyebab:
            raise TarifTidakValid(
                "tarif harus berupa bilangan bulat"
            ) from penyebab

        return cls(kode.strip(), nama.strip(), nilai_tarif)

    def hari_ditagih(self, hari: int) -> int:
        """Menentukan jumlah hari yang harus dibayar."""
        if hari <= 0:
            raise HariTidakValid("jumlah hari harus lebih dari nol")
        return hari

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa beserta biaya tambahan."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan persentase tarif harian."""
        if hari_terlambat < 0:
            raise HariTidakValid("hari terlambat tidak boleh negatif")

        per_hari = (
            self._tarif_harian * AlatTani.PERSEN_DENDA_HARIAN // 100
        )
        return per_hari * hari_terlambat

    def keterangan(self) -> str:
        """Mengembalikan baris keterangan alat untuk daftar sewa."""
        tarif = self.format_rupiah(self._tarif_harian)
        return f"[{self._kode}] {self._nama} - {tarif}/hari"

    def __str__(self) -> str:
        """Mengembalikan keterangan alat."""
        return self.keterangan()

    def __repr__(self) -> str:
        """Mengembalikan representasi objek beserta atributnya."""
        atribut = ", ".join(
            f"{nama.lstrip('_')}={nilai!r}"
            for nama, nilai in self.__dict__.items()
        )
        return f"{type(self).__name__}({atribut})"

    def __eq__(self, other: object) -> bool | NotImplementedType:
        """Membandingkan alat berdasarkan kode identitas."""
        if not isinstance(other, AlatTani):
            return NotImplemented
        return self._kode == other._kode

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan kode identitas."""
        return hash(self._kode)
