print("==== Program Menghitung Rata-rata =====")
print("==== Rahmadi_552010125009         =====")

#LATIHAN 1 MEMBACA & PARSING FILE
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

                data[nim] = float(nilai)

        return data

    except FileNotFoundError:
        print(f"ERROR: File '{nama_file}' tidak ditemukan.")
        return {}

    except ValueError:
        print("ERROR: Format data pada file salah.")
        return {}

#latihan 2 MENGHITUNG RATA-RATA   
#fungsi menghitung rata-rata
def hitung_rata(data):
    if len(data) == 0:
        return 0
    
    return sum(data.values())/len(data)



# Memanggil fungsi
data_nilai = baca_file("data_nilai.txt")

# Menampilkan hasil
print("\nData Nilai Mahasiswa:")

if len(data_nilai) == 0:
    print("Tidak ada data.")
else:
    for nim, nilai in data_nilai.items():
        print(f"NIM: {nim}, Nilai: {nilai}")
#hitung rata-rata
rata_rata = hitung_rata(data_nilai)

print("\n ======================")
print(f"Rata-rata Nilai = {rata_rata:.2f}")
print(f"Jadi Hasil Rata-ratanya Adalah = {rata_rata:.2f}")