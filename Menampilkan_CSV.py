import csv

print("====== Program Membaca File CSV ======")
print("====== Rahmadi_552010125009     ======")


# Fungsi membaca file CSV
def baca_file_csv(nama_file):

    data = []

    try:
        with open(nama_file, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for baris in reader:
                data.append(baris)

        return data

    except FileNotFoundError:
        print(f"ERROR: File '{nama_file}' tidak ditemukan.")
        return []


# Fungsi menghitung rata-rata umur
def hitung_rata_umur(data):

    total = 0
    jumlah = 0

    for mhs in data:

        if mhs["Umur"].strip() != "":
            total += int(mhs["Umur"])
            jumlah += 1

    if jumlah == 0:
        return 0

    return total / jumlah


# Fungsi mencari umur tertinggi
def umur_tertinggi(data):

    data_valid = [
        mhs for mhs in data
        if mhs["Umur"].strip() != ""
    ]

    return max(data_valid, key=lambda x: int(x["Umur"]))


# Fungsi mencari umur terendah
def umur_terendah(data):

    data_valid = [
        mhs for mhs in data
        if mhs["Umur"].strip() != ""
    ]

    return min(data_valid, key=lambda x: int(x["Umur"]))


# Fungsi menyimpan hasil
def simpan_hasil(nama_file, rata):

    with open(nama_file, "w", encoding="utf-8") as file:
        file.write(f"Rata-rata umur: {rata:.2f}\n")


# Program Utama
def main():

    nama_file = "mahasiswa_200.csv"

    data = baca_file_csv(nama_file)

    if data:

        print(f"\nJumlah Data: {len(data)} Mahasiswa")

        rata = hitung_rata_umur(data)

        print(f"Rata-rata Umur : {rata:.2f}")

        tertinggi = umur_tertinggi(data)
        print(
            f"Umur Tertinggi : {tertinggi['Nama']} ({tertinggi['Umur']} Tahun)"
        )

        terendah = umur_terendah(data)
        print(
            f"Umur Terendah  : {terendah['Nama']} ({terendah['Umur']} Tahun)"
        )

        simpan_hasil("hasil.txt", rata)

        print("\nHasil disimpan ke file hasil.txt")


main()


# Penjelasan Singkat
# 1. Program membaca data mahasiswa dari file CSV.
# 2. Data disimpan dalam bentuk list of dictionary.
# 3. Program menghitung rata-rata umur mahasiswa.
# 4. Program mencari umur tertinggi dan terendah.
# 5. Hasil ditampilkan dan disimpan ke file hasil.txt.