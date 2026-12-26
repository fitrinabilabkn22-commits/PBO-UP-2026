
"""Pengelolaan inventaris dan transaksi pada aplikasi Kios."""

from contextlib import contextmanager
from typing import Iterator

from src.model.galat import (
    ProdukDuplikat,
    ProdukTidakDitemukan,
    StokTidakCukup,
    StokTidakValid,
)
from src.model.kios import Kios


class InventarisKios:
    """Mengelola kumpulan produk dan transaksi penjualan kios."""

    def __init__(self) -> None:
        self._produk: dict[str, Kios] = {}

    @property
    def produk(self) -> dict[str, Kios]:
        """Mengembalikan salinan daftar produk."""
        return self._produk.copy()

    def tambah_produk(self, produk: Kios) -> None:
        """Menambahkan produk baru ke inventaris."""
        if produk.kode in self._produk:
            raise ProdukDuplikat(
                f"produk dengan kode {produk.kode} sudah terdaftar"
            )

        self._produk[produk.kode] = produk

    def cari_produk(self, kode: str) -> Kios:
        """Mencari produk berdasarkan kode."""
        if kode not in self._produk:
            raise ProdukTidakDitemukan(
                f"produk dengan kode {kode} tidak ditemukan"
            )

        return self._produk[kode]

    def jual_produk(self, kode: str, jumlah: int) -> None:
        """Mengurangi stok setelah penjualan berhasil."""
        if jumlah <= 0:
            raise StokTidakValid(
                "jumlah produk yang dijual harus lebih dari nol"
            )

        produk = self.cari_produk(kode)

        if produk.stok < jumlah:
            raise StokTidakCukup(
                f"stok {produk.nama} tidak mencukupi"
            )

        produk._stok -= jumlah

    @contextmanager
    def transaksi(self) -> Iterator[None]:
        """Menjalankan transaksi dengan pemulihan jika terjadi galat."""
        produk_sebelum = self._produk.copy()
        stok_sebelum = {
            kode: produk.stok
            for kode, produk in produk_sebelum.items()
        }
        jumlah_sebelum = Kios._jumlah_produk

        try:
            yield
        except Exception:
            self._produk = produk_sebelum

            for kode, stok in stok_sebelum.items():
                self._produk[kode]._stok = stok

            Kios._jumlah_produk = jumlah_sebelum
            raise
