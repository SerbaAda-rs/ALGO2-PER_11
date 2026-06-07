print("==== Program Mengintegrasi   =====")
print("==== Rahmadi_552010125009    =====")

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
    
    return sum(data.values()) / len(data)

#latihan 3 MENYIMPAN HASIL
def simpan_hasil(nama_file, rata):

    with open(nama_file, "w",encoding="utf-8")as file:
        file.write(f"Rata-rata Nilai:{rata:.2f}\n")

#latihan 4 MENGINSTEGRASEKAN 
def main():

    nama_file = input("Masukkan nama file: ")
    data = baca_file(nama_file)


    if data:

        print("") #membuat garis baru
        for nim, nilai in data.items():
            print(f"{nim} : {nilai}")
            
        rata = hitung_rata(data)
        print(f"Rata-rata:, {rata:.2f}")

        simpan_hasil("hasil.txt",rata)
        print("Hasil di simpan di hasil.txt")

main()

