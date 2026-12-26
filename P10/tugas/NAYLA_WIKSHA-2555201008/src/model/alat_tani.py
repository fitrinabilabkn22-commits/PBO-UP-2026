from abc import ABC, abstractmethod
from typing import ClassVar

from src.model.galat import (
    BarisPendataanRusak,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Mewakili alat tani dengan tarif sewa yang tervalidasi."""

    TARIF_MINIMUM: ClassVar[int] = 10_000
    TARIF_MAKSIMUM: ClassVar[int] = 5_000_000
    PERSEN_DENDA_HARIAN: ClassVar[int] = 10
    PEMISAH_BARIS: ClassVar[str] = ";"
    JUMLAH_KOLOM_CSV: ClassVar[int] = 3

    _jumlah_terdaftar: ClassVar[int] = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        """Menginisialisasi data alat tani."""
        if not kode.strip():
            raise BarisPendataanRusak("Kode alat tani tidak boleh kosong")

        if not nama.strip():
            raise BarisPendataanRusak("Nama alat tani tidak boleh kosong")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa apakah tarif berada dalam rentang yang wajar."""
        return AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Memformat angka menjadi nominal rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")

        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"Tarif tidak dapat dibaca dari '{teks}'"
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah objek alat tani yang terdaftar."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek dari baris berformat kode;nama;tarif."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris harus berisi kode, nama, dan tarif"
            )

        kode, nama, tarif_teks = bagian

        try:
            tarif = int(tarif_teks)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"Tarif harus berupa angka, diterima '{tarif_teks}'"
            ) from penyebab

        return cls(kode.strip(), nama.strip(), tarif)

    @property
    def kode(self) -> str:
        """Mengembalikan kode alat tani."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama alat tani."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Mengembalikan tarif sewa harian."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        """Mengubah tarif setelah memvalidasi nilainya."""
        if not AlatTani.tarif_wajar(nilai):
            raise TarifTidakValid(
                "Tarif harus antara "
                f"{self.format_rupiah(self.TARIF_MINIMUM)} dan "
                f"{self.format_rupiah(self.TARIF_MAKSIMUM)}"
            )

        self._tarif_harian = nilai

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan persentase tarif harian."""
        if hari_terlambat < 0:
            raise HariTidakValid(
                "Hari keterlambatan tidak boleh negatif"
            )

        denda_per_hari = (
            self._tarif_harian * self.PERSEN_DENDA_HARIAN // 100
        )
        return denda_per_hari * hari_terlambat

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Memvalidasi dan mengembalikan jumlah hari sewa."""
        if jumlah_hari <= 0:
            raise HariTidakValid(
                "Jumlah hari harus lebih dari nol"
            )

        return jumlah_hari

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian alat."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa termasuk biaya tambahan."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat tani."""
        return str(self)

    def __str__(self) -> str:
        return (
            f"{self._kode} - {self._nama} "
            f"({self.format_rupiah(self._tarif_harian)}/hari)"
        )

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(kode={self._kode!r}, "
            f"nama={self._nama!r}, "
            f"tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlatTani):
            return NotImplemented

        return self._kode == other._kode

    def __hash__(self) -> int:
        return hash(self._kode)
