# Rifa Fachri Ramadhan
# 2503779



jumlah_bilangan = int(input("Masukan jumlah bilangan: "))
bilangan_list = []
for i in range(jumlah_bilangan):
    bilangan = int(input(f"Bilangan ke-{i+1}"))
    bilangan_list.append(bilangan)

for j in bilangan_list:
    if j % 2 == 0:
        print(f"bilangan {j} adalah genap")
    else:
        print(f"bilangan {j} adalah ganjil")