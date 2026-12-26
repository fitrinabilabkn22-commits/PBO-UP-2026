
from collections.abc import Callable

from src.model.daftar_harga import DaftarHarga
from src.model.pegawai.penyusun_laporan import PenyusunLaporan


class PerintahKonsol:
    """Menangani perintah daftar harga dan laporan pegawai."""

    JUMLAH_ARGUMEN_HARGA = 2

    BANTUAN = (
        "Daftar perintah:\n"
        "bantuan\n"
        "daftar <hari>\n"
        "harga <kode> <hari>\n"
        "termurah <hari>\n"
        "laporan\n"
        "tertinggi\n"
        "terendah\n"
        "total"
    )

    def __init__(
        self,
        daftar: DaftarHarga,
        laporan: PenyusunLaporan,
    ) -> None:
        self._daftar = daftar
        self._laporan = laporan

    def jalankan(self, perintah: str) -> str:
        """Menerjemahkan teks perintah tanpa membaca input keyboard."""
        bagian = perintah.strip().lower().split()

        if not bagian:
            return "Perintah kosong. Ketik 'bantuan'."

        if bagian in (["bantuan"], ["?"]):
            return self.BANTUAN

        perintah_utama = bagian[0]

        penangan = {
            "daftar": self._perintah_daftar,
            "harga": self._perintah_harga,
            "termurah": self._perintah_termurah,
            "laporan": self._perintah_laporan,
            "tertinggi": self._perintah_tertinggi,
            "terendah": self._perintah_terendah,
            "total": self._perintah_total,
        }

        fungsi: Callable[[list[str]], str] | None = (
            penangan.get(perintah_utama)
        )

        if fungsi is None:
            return f"Perintah '{perintah_utama}' tidak dikenal."

        return fungsi(bagian[1:])

    def _perintah_daftar(self, argumen: list[str]) -> str:
        if len(argumen) != 1 or not argumen[0].isdigit():
            return "Format: daftar <hari>"

        return self._daftar.tabel(int(argumen[0]))

    def _perintah_harga(self, argumen: list[str]) -> str:
        if (
            len(argumen) != self.JUMLAH_ARGUMEN_HARGA
            or not argumen[1].isdigit()
        ):
            return "Format: harga <kode> <hari>"

        return self._daftar.harga_satu_alat(
            argumen[0].upper(),
            int(argumen[1]),
        )

    def _perintah_termurah(self, argumen: list[str]) -> str:
        if len(argumen) != 1 or not argumen[0].isdigit():
            return "Format: termurah <hari>"

        alat = self._daftar.termurah(int(argumen[0]))
        return f"Termurah untuk {argumen[0]} hari: {alat.nama}"

    def _perintah_laporan(self, argumen: list[str]) -> str:
        if argumen:
            return "Format: laporan"

        rekap = self._laporan.rekap_penghasilan()
        baris = ["Laporan penghasilan pegawai:"]

        for nama, penghasilan in rekap:
            nominal = f"Rp{penghasilan:,}".replace(",", ".")
            baris.append(f"{nama}: {nominal}")

        total = self._laporan.total_penghasilan()
        nominal_total = f"Rp{total:,}".replace(",", ".")
        baris.append(f"Total penghasilan: {nominal_total}")

        return "\n".join(baris)

    def _perintah_tertinggi(self, argumen: list[str]) -> str:
        if argumen:
            return "Format: tertinggi"

        pegawai = self._laporan.pegawai_tertinggi()

        if pegawai is None:
            return "Belum ada data pegawai."

        nama, penghasilan = pegawai
        nominal = f"Rp{penghasilan:,}".replace(",", ".")

        return f"Penghasilan tertinggi: {nama} ({nominal})"

    def _perintah_terendah(self, argumen: list[str]) -> str:
        if argumen:
            return "Format: terendah"

        pegawai = self._laporan.pegawai_terendah()

        if pegawai is None:
            return "Belum ada data pegawai."

        nama, penghasilan = pegawai
        nominal = f"Rp{penghasilan:,}".replace(",", ".")

        return f"Penghasilan terendah: {nama} ({nominal})"

    def _perintah_total(self, argumen: list[str]) -> str:
        if argumen:
            return "Format: total"

        total = self._laporan.total_penghasilan()
        nominal = f"Rp{total:,}".replace(",", ".")

        return f"Total penghasilan seluruh pegawai: {nominal}"
