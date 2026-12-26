from src.model.daftar_harga import DaftarHarga
from src.model.pegawai.pegawai_honorer import PegawaiHonorer
from src.model.pegawai.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai.pegawai_tetap import PegawaiTetap
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def main() -> None:
    """Memperagakan perintah daftar harga dan laporan pegawai."""

    alat = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 100),
        Perontok("PR-01", "Mesin Perontok Padi", 50_000, 500),
    ]

    pegawai = [
        PegawaiTetap("001", "Andi", 3_000_000, 500_000),
        PegawaiHonorer("002", "Siti", 25_000, 80),
        PegawaiKontrak("003", "Rina", 3_000_000, 200_000),
    ]

    daftar = DaftarHarga(alat)
    konsol = PerintahKonsol(daftar, pegawai)

    print("=== DEMO PERINTAH KONSOL ===")

    contoh_perintah = [
        "bantuan",
        "daftar 1",
        "harga PA-01 2",
        "termurah 3",
        "laporan",
    ]

    for perintah in contoh_perintah:
        print(f"\n> {perintah}")
        print(konsol.jalankan(perintah))


if __name__ == "__main__":
    main()
