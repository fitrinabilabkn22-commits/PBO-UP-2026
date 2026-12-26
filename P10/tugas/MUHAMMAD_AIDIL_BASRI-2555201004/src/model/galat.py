"""Hierarki eksepsi khusus untuk aplikasi SIPALA."""


class SipalaError(Exception):
    """Induk seluruh kegagalan yang berasal dari aturan SIPALA sendiri."""


class DataTidakValid(SipalaError, ValueError):
    """Masukan tidak memenuhi bentuk yang sah."""


class TarifTidakValid(DataTidakValid):
    """Tarif tidak valid atau berada di luar rentang wajar."""


class NikTidakValid(DataTidakValid):
    """NIK tidak memenuhi format yang ditentukan."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak memenuhi format yang ditentukan."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):
    """Masukan sah, tetapi tidak diizinkan menurut aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama tidak boleh dimasukkan dua kali dalam satu transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam satu transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi selesai atau batal tidak dapat diubah lagi."""
