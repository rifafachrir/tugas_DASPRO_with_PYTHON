# Rifa Fachri Ramadhan
# 2503779


# for i in range(1, 51):
#     if(i % 5 == 0):
#         print(f"pass ")
#     else:
#         print(i)

jumlahHewan = int(input("Masukkan jumlah hewan: "))
hewan = []
for i in range(jumlahHewan):
    namaHewan = input(f"Masukkan nama hewan ke-{i+1}: ")
    hewan.append(namaHewan)

print("Daftar hewan:")
for h in range(len(hewan)):
    print(f"hewan ke-{h+1}: {hewan[h]}")