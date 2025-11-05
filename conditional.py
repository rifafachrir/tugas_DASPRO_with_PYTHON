# Rifa Fachri Ramadhan
# 2503779

x=0
if(x > 0 ):
    print("angka lebih kecil dari 0")
elif(x < 0):
    print("angka lebih besar dari 0")
else:
    print("angka lebih besar dari 0")


angka = int(input("Masukan angka "))


if(angka % 2 == 0):
    if(angka < 0):
        print(f"{angka} adalah angka genap negatif")
    else:
        print(f"{angka} adalah angka genap positif")
else:
    if(angka < 0):
        print(f"{angka} adalah angka ganjil negatif")
    else:
        print(f"{angka} adalah angka ganjil postif")

