#score quiz 13
#Rifa Fachri Ramadhan
#2503779

buah = ["apel", "jeruk", "ceri", "durian", "apel", "mangga"]
print(buah)
buah[2] = "cherry"
print(buah)

print("menambahkan kolom buah sesuka anda")
index = int(input("Masukkan index: "))
name = input("Masukkan nama buah: ")
print("anda memasukkan index ke-", index, "dengan nama buah", name)

buah.insert(index, name)
print(buah)

buah.sort()
print(buah)