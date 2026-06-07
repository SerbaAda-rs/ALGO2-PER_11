import os

print("======= Program Membaca dan Parsing File =========")
print("=======       Rahmadi_552010125009       =========")

# Fungsi membaca file
def baca_file(nama_file):

    data = {}

    try:

        with open(nama_file, "r", encoding="utf-8") as file:

            for baris in file:

                # Lewati baris kosong
                if baris.strip() == "":
                    continue

                nim, nilai = baris.strip().split(",")

                data[nim] = int(nilai)

        return data

    except FileNotFoundError:
        print(f"ERROR: File '{nama_file}' tidak ditemukan.")
        return {}

    except ValueError:
        print("ERROR: Format data pada file salah.")
        return {}

# Memanggil fungsi
data_nilai = baca_file("mahasiswa_200.csv")

# Menampilkan hasil
print("\nData Nilai Mahasiswa:")

if len(data_nilai) == 0:
    print("Tidak ada data.")
else:
    for nim, nilai in data_nilai.items():
        print(f"NIM: {nim}, Nilai: {nilai}")