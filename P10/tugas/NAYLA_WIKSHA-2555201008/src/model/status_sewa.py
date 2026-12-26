
from enum import Enum


class StatusSewa(Enum):
    """Mewakili status suatu transaksi penyewaan."""

    DIPESAN = "Dipesan"
    BERJALAN = "Berjalan"
    SELESAI = "Selesai"
    BATAL = "Batal"

    def boleh_diubah(self) -> bool:
        """Memeriksa apakah sewa masih boleh diubah."""
        return self in (StatusSewa.DIPESAN, StatusSewa.BERJALAN)
