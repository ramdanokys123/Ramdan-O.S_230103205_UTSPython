# List berisi jadwal kuliah setiap hari
jadwal = [
    {"hari": "Senin", "matkul": "Algoritma"},
    {"hari": "Selasa", "matkul": "Pemrograman Python"},
    {"hari": "Rabu", "matkul": "Basis Data"},
    {"hari": "Kamis", "matkul": "Jaringan Komputer"}
]

def jadwal_hari(hari):
    # Mengecek satu per satu isi list untuk mencari hari yang cocok
    for item in jadwal:
        if item["hari"].lower() == hari.lower():
            return f"Jadwal hari {hari}: {item['matkul']}"
    return "Tidak ada jadwal untuk hari tersebut."

# Contoh pemanggilan fungsi
print(jadwal_hari("Jenin"))
print(jadwal_hari("Jumat"))
