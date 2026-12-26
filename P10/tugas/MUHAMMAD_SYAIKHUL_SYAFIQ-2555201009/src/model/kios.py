
"""Model kios UMKM yang menjual produk pertanian."""

from contextlib import contextmanager
from typing import Final, Iterator

from src.model.galat_kios import (
    BarisProdukRusak,
    HargaJualTidakWajar,
    HargaModalTidakValid,
    KodeProdukDuplikat,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTidakDitemukan,
)


class Kios:
    """Mewakili produk dan mengelola daftar produk yang dijual oleh kios."""

    PERSEN_MINIMUM_LABA: Final[int] = 10
    HARGA_MINIMUM: Final[int] = 1_000
    PEMISAH_BARIS: Final[str] = ";"

    _jumlah_produk: int = 0
    _produk: dict[str, "Kios"] = {}

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
    ) -> None:
        kode = kode.strip()
        nama = nama.strip()

        if not kode:
            raise KodeProdukTidakValid("kode produk tidak boleh kosong")
        if not nama:
            raise NamaProdukTidakValid("nama produk tidak boleh kosong")
        if harga_modal < self.HARGA_MINIMUM:
            raise HargaModalTidakValid("harga modal terlalu rendah")
        if not self.harga_jual_wajar(harga_modal, harga_jual):
            raise HargaJualTidakWajar(
                "harga jual harus memenuhi modal dan laba minimum"
            )
        if kode in Kios._produk:
            raise KodeProdukDuplikat(f"kode produk {kode} sudah digunakan")

        self._kode = kode
        self._nama = nama
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual

        Kios._produk[kode] = self
        Kios._jumlah_produk += 1

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        return self._harga_jual

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        if harga_modal < Kios.HARGA_MINIMUM:
            return False

        harga_minimum = (
            harga_modal * (100 + Kios.PERSEN_MINIMUM_LABA) // 100
        )
        return harga_jual >= harga_minimum

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @classmethod
    def jumlah_produk(cls) -> int:
        return len(Kios._produk)

    @classmethod
    def cari_produk(cls, kode: str) -> Kios:
        produk = Kios._produk.get(kode.strip())
        if produk is None:
            raise ProdukTidakDitemukan(
                f"produk dengan kode {kode} tidak ditemukan"
            )
        return produk

    @classmethod
    def hapus_produk(cls, kode: str) -> None:
        kode = kode.strip()
        if kode not in Kios._produk:
            raise ProdukTidakDitemukan(
                f"produk dengan kode {kode} tidak ditemukan"
            )

        del Kios._produk[kode]
        Kios._jumlah_produk = len(Kios._produk)

    @classmethod
    @contextmanager
    def transaksi(cls) -> Iterator[None]:
        """Mengembalikan daftar produk ke keadaan awal jika transaksi gagal."""
        produk_awal = Kios._produk.copy()
        jumlah_awal = Kios._jumlah_produk

        try:
            yield
        except Exception:
            Kios._produk = produk_awal
            Kios._jumlah_produk = jumlah_awal
            raise

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisProdukRusak(
                "baris produk harus berisi 4 kolom: "
                "kode;nama;harga_modal;harga_jual"
            )

        kode, nama, modal_teks, jual_teks = (
            bagian[0].strip(),
            bagian[1].strip(),
            bagian[2].strip(),
            bagian[3].strip(),
        )

        try:
            harga_modal = int(modal_teks)
            harga_jual = int(jual_teks)
        except ValueError as penyebab:
            raise BarisProdukRusak(
                "harga harus berupa bilangan bulat"
            ) from penyebab

        return cls(kode, nama, harga_modal, harga_jual)

    def keterangan(self) -> str:
        return (
            f"{self._kode:<8} | {self._nama:<24} | "
            f"Modal: {self.format_rupiah(self._harga_modal):>12} | "
            f"Jual: {self.format_rupiah(self._harga_jual):>12}"
        )
