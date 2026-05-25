# Data barang (nama, keuntungan, ukuran)
barang = [
("Barang1", 10, 5),
("Barang2", 40, 4),
("Barang3", 30, 6),
("Barang4", 50, 3),
("Barang5", 35, 7)
]

kapasitas_gudang = 15 # Ukuran Maksimal Gudang

# Fungsi untuk menghitung nilai fitness
def hitung_fitness(kromosom, barang, kapasitas_gudang):
    total_keuntungan = 0
    total_ukuran = 0

    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += barang[i][1]
            total_ukuran += barang[i][2]
    if total_ukuran > kapasitas_gudang:
        return 0 # Penalti jika melebihi kapasitas gudang
    else:
        return total_keuntungan
    
# Definisi contoh populasi awal
populasi_awal = [
    [1, 0, 1, 0, 1], # Contoh kromosom individu
    [0, 1, 0, 1, 0],
    [1, 1, 0, 0, 1],
    # Tambahkan lebih banyak individu sesuai kebutuhan
]

# Contoh penggunaan
fitness_populasi = [hitung_fitness(individu, barang, kapasitas_gudang) for individu in populasi_awal]

# Menampilkan nilai fitness
print("\nNilai Fitness:")
for idx, fitness in enumerate(fitness_populasi):
    print(f"Individu {idx+1}: Fitness = {fitness}")