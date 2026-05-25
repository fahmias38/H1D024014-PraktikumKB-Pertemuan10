import random

# Uniform Mutation
def uniform_mutation(kromosom, mutation_rate=0.1):
    # Pastikan kromosom adalah list
    kromosom = list(kromosom) # Konversi ke list jika perlu

    for i in range(len(kromosom)):
        if random.random() < mutation_rate:
            kromosom[i] = 1-kromosom[i] # Membalik nilai gen
    return kromosom

# Definisikan anak1 dan anak2 sebelum digunakan
anak1 = [0, 1, 1, 0, 1] # Contoh kromosom, sesuaikan dengan kebutuhan Anda
anak2 = [1, 0, 0, 1, 0] # Contoh kromosom, sesuaikan dengan kebutuhan Anda

# Contoh penggunaan
mutasi_anak1 = uniform_mutation(anak1.copy())
mutasi_anak2 = uniform_mutation(anak2.copy())

# Menampilkan hasil setelah mutasi
print("\nAnak Setelah Mutasi:")
print(f"Anak 1 (Uniform Mutation): {mutasi_anak1}")
print(f"Anak 2 (Uniform Mutation): {mutasi_anak2}")