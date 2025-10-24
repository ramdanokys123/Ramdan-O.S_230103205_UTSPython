import os
import csv
import json
import logging

# ------------------------------------------------------------
# Konfigurasi logging agar menampilkan pesan di terminal
# ------------------------------------------------------------
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

try:
    # --------------------------------------------------------
    # 1. Membuat folder 'data' jika belum ada
    # --------------------------------------------------------
    os.makedirs("data", exist_ok=True)
    logging.info("Mulai proses rekap presensi...")

    # --------------------------------------------------------
    # 2. Menulis data ke file CSV
    # --------------------------------------------------------
    with open("data/presensi.csv", "w", newline="") as f:
        tulis = csv.writer(f)
        tulis.writerow(["nim", "nama", "hadir_uts"])  # Header kolom
        tulis.writerow(["230103069", "Fakhriy", 1])
        tulis.writerow(["230103000", "Najib", 1])
        tulis.writerow(["230103200", "Ahsan", 0])

    # --------------------------------------------------------
    # 3. Membaca kembali CSV dan menghitung total hadir
    # --------------------------------------------------------
    total = hadir = 0
    with open("data/presensi.csv") as f:
        baca = csv.DictReader(f)
        for row in baca:
            total += 1
            if row["hadir_uts"] == "1":   # Cek kehadiran
                hadir += 1

    # --------------------------------------------------------
    # 4. Hitung persentase dan simpan ke file JSON
    # --------------------------------------------------------
    ringkasan = {
        "total": total,
        "hadir": hadir,
        "persentase": round(hadir / total * 100, 2)
    }

    with open("data/ringkasan.json", "w") as f:
        json.dump(ringkasan, f, indent=4)

    logging.info("Sukses menyimpan ringkasan ke ahsan/ringkasan.json")

    # --------------------------------------------------------
    # 🔹 Tambahan: Baca & tampilkan isi file JSON
    # --------------------------------------------------------
    with open("data/ringkasan.json", "r", encoding="utf-8") as f:
        hasil = json.load(f)

    print("\n=== HASIL REKAP PRESENSI ===")
    print(f"Total Mahasiswa : {hasil['total']}")
    print(f"Hadir           : {hasil['hadir']}")
    print(f"Persentase      : {hasil['persentase']}%")

    print("\nData ringkasan berhasil disimpan dan ditampilkan!")

# ------------------------------------------------------------
# 5. Tangani error jika ada kesalahan file atau data
# ------------------------------------------------------------
except Exception as e:
    logging.error(f"Gagal memproses data: {e}")
