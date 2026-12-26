from src.model.galat import BarisPendataanRusak, HariTidakValid, TarifTidakValid


class GerobakDorong:
    """Mewakili gerobak dorong yang dapat disewakan."""

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
    ) -> None:
        if not kode.strip():
            raise BarisPendataanRusak("Kode gerobak tidak boleh kosong")

        if not nama.strip():
            raise BarisPendataanRusak("Nama gerobak tidak boleh kosong")

        if tarif_harian <= 0:
            raise TarifTidakValid("Tarif harian harus lebih dari nol")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        if jumlah_hari <= 0:
            raise HariTidakValid("Jumlah hari harus lebih dari nol")

        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        return "Gerobak dorong untuk mengangkut hasil pertanian."
