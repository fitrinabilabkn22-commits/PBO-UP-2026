
from src.model.alat_tani import AlatTani


class BarisSewa:
    """Satu alat dalam transaksi beserta tarif saat penyewaan."""

    def __init__(self, alat: AlatTani, jumlah_hari: int) -> None:
        if jumlah_hari <= 0:
            raise ValueError(
                f"jumlah hari harus lebih dari nol, diterima {jumlah_hari}"
            )

        self._alat = alat
        self._jumlah_hari = jumlah_hari
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._tarif_saat_sewa = alat.tarif_harian
        self._subtotal = alat.biaya_sewa(jumlah_hari)

    def subtotal(self) -> int:
        """Mengembalikan biaya sewa sesuai tarif saat transaksi."""
        return self._subtotal

    @property
    def kode_alat(self) -> str:
        return self._kode_alat

    @property
    def tarif_saat_sewa(self) -> int:
        return self._tarif_saat_sewa

    def baris_nota(self) -> str:
        rupiah = f"{self._subtotal:,}".replace(",", ".")
        return f"{self._nama_alat} {self._jumlah_hari} hr = Rp{rupiah}"
