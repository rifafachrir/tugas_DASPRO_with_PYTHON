# Rifa Fachri Ramadhan
# 2503779

jumlahHewan = int(input("Masukkan jumlah hewan: "))
hewan = []
for i in range(jumlahHewan):
    namaHewan = input(f"Masukkan nama hewan ke-{i+1}: ")
    hewan.append(namaHewan)

print("Daftar hewan:")
for h in range(len(hewan)):
    print(f"hewan ke-{h+1}: {hewan[h]}")