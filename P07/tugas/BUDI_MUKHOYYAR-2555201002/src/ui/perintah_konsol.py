
from src.format_nilai import sebagai_teks
from src.model.daftar_harga import DaftarHarga
from src.model.pegawai.pegawai import Pegawai
from src.model.pegawai.penyusun_laporan import PenyusunLaporan


class PerintahKonsol:
    """Menangani perintah daftar harga dan laporan pegawai."""

    BANTUAN = (
        "Daftar perintah:\n"
        "bantuan\n"
        "daftar <hari>\n"
        "harga <kode> <hari>\n"
        "termurah <hari>\n"
        "laporan"
    )

    def __init__(
        self,
        daftar: DaftarHarga,
        daftar_pegawai: list[Pegawai] | None = None,
    ) -> None:
        self._daftar = daftar
        self._laporan = PenyusunLaporan(daftar_pegawai or [])

    def jalankan(self, perintah: str) -> str:
        """Menerjemahkan teks perintah yang diberikan sebagai parameter."""
        bagian = perintah.strip().lower().split()
        hasil = "Perintah tidak dikenal."

        match bagian:
            case []:
                hasil = "Perintah kosong. Ketik 'bantuan'."

            case ["bantuan"] | ["?"]:
                hasil = PerintahKonsol.BANTUAN

            case ["daftar", hari] if hari.isdigit():
                hasil = self._daftar.tabel(int(hari))

            case ["harga", kode, hari] if hari.isdigit():
                hasil = self._harga_satu_alat(kode.upper(), int(hari))

            case ["termurah", hari] if hari.isdigit():
                alat = self._daftar.termurah(int(hari))
                hasil = f"Termurah untuk {hari} hari: {alat.nama}"

            case ["laporan"]:
                hasil = self._buat_laporan()

            case [perintah_pertama, *_]:
                hasil = f"Perintah '{perintah_pertama}' tidak dikenal."

        return hasil

    def _harga_satu_alat(self, kode: str, jumlah_hari: int) -> str:
        return self._daftar.harga_satu_alat(kode, jumlah_hari)

    def _buat_laporan(self) -> str:
        """Menyajikan rekap penghasilan pegawai."""
        rekap = self._laporan.rekap_penghasilan()

        if not rekap:
            return "Belum ada data pegawai untuk dilaporkan."

        baris = ["=== LAPORAN PENGHASILAN PEGAWAI ==="]

        for nama, penghasilan in rekap:
            baris.append(f"{nama}: {sebagai_teks(penghasilan)}")

        tertinggi = self._laporan.pegawai_tertinggi()
        terendah = self._laporan.pegawai_terendah()

        if tertinggi is not None:
            baris.append(
                f"Penghasilan tertinggi: {tertinggi[0]} "
                f"({sebagai_teks(tertinggi[1])})"
            )

        if terendah is not None:
            baris.append(
                f"Penghasilan terendah: {terendah[0]} "
                f"({sebagai_teks(terendah[1])})"
            )

        baris.append(
            f"Total penghasilan: "
            f"{sebagai_teks(self._laporan.total_penghasilan())}"
        )

        return "\n".join(baris)
