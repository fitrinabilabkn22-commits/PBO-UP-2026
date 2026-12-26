from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.pegawai.pegawai_honorer import PegawaiHonorer
from src.model.pegawai.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai.pegawai_tetap import PegawaiTetap
from src.model.pegawai.penyusun_laporan import PenyusunLaporan
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def main() -> None:
    """Memperagakan perintah daftar harga dan laporan pegawai."""

    alat: list[Sewaan] = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 100),
        Perontok("PR-01", "Mesin Perontok Padi", 50_000, 500),
        GerobakDorong("GD-01", "Gerobak Dorong", 50_000),
    ]

    pegawai = [
        PegawaiTetap("001", "Andi", 3_000_000, 500_000),
        PegawaiHonorer("002", "Siti", 25_000, 80),
        PegawaiKontrak("003", "Rina", 3_000_000, 200_000),
    ]

    daftar = DaftarHarga(alat)
    laporan = PenyusunLaporan(pegawai)
    konsol = PerintahKonsol(daftar, laporan)

    print("=== DEMO SISTEM SEWA ALAT DAN LAPORAN PEGAWAI ===")

    contoh_perintah = [
        "bantuan",
        "daftar 1",
        "harga PA-01 2",
        "termurah 3",
        "laporan",
        "tertinggi",
        "terendah",
        "total",
    ]

    for perintah in contoh_perintah:
        print(f"\n> {perintah}")
        print(konsol.jalankan(perintah))


if __name__ == "__main__":
    main()
