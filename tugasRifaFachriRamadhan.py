from datetime import datetime

# Get the current local date and time
waktuSekarang = datetime.now()

# Extract the year attribute
tahunIni = waktuSekarang.year



nama = input("Masukan nama anda: ")
tahun = int(input("masukan tahun kelahiran anda "))

umur = tahunIni - tahun

print(f"Nama anda adalah {nama} dan umur anda adalah {umur}")

