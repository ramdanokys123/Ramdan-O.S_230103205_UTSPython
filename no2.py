# Program menghitung total 3 setoran mingguan koperasi

# Input 3 angka setoran
s1 = int(input("Setoran 1: "))
s2 = int(input("Setoran 2: "))
s3 = int(input("Setoran 3: "))

# Jika ada setoran ≤ 0, input tidak valid
if s1 <= 0 or s2 <= 0 or s3 <= 0:
    print("Input tidak valid")
else:
    # Hitung total setoran
    total = s1 + s2 + s3
    print("Total setoran:", total)

    # Klasifikasi berdasarkan total
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")
