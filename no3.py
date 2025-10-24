# Dictionary berisi tarif dasar untuk beberapa kota
tarif_dasar = {"Solo": 10000, "Jakarta": 15000, "Bandung": 12000}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    
    """
    Menghitung ongkos kirim berdasarkan kota dan berat barang.
    Jika asuransi=True, tambah biaya 3000.
    """
    # Rumus dasar ongkir
    total = tarif_dasar[kota] + 2000 * berat_kg

    # Tambahkan biaya asuransi jika dipilih
    if asuransi:
        total += 3000

    return total  # Mengembalikan hasil perhitungan

# Contoh pemanggilan fungsi
print(hitung_ongkir(2, "Solo"))                 # Tanpa asuransi
print(hitung_ongkir(3, "Jakarta", True))        # Dengan asuransi
