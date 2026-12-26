"""Hierarki exception khusus untuk aplikasi SIPALA."""


class SipalaError(Exception):
    """Kelas dasar seluruh kesalahan dalam aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):
    """Kesalahan pada data yang dimasukkan atau dibaca."""


class TarifTidakValid(DataTidakValid):
    """Tarif alat tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari penyewaan tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon penyewa tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data alat tidak sesuai format."""


class AturanUsahaDilanggar(SipalaError):
    """Kesalahan karena aturan usaha atau transaksi dilanggar."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah tercatat dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi sudah selesai atau dibatalkan."""
