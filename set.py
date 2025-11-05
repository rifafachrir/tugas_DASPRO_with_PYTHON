# Set 
a = {"apel", "jeruk", "ceri", 'mangga', "apel"}
# print(a) # print tidak sesuai index
# set tidak bisa double data misal apel dan apel datanya hanya kebaca 1x

# print(len(a)) # menghitung jumlah data pada set
a.add("anggur") # menambah data pada set
# print(len(a))


a = {"print", 2, 3.5, "gitulah", True} # set bisa diisi berbagai tipe data
# print(a)

a = {"apel", "jeruk", "ceri", 'mangga', "apel"}


# for item in a: # mengakses data pada set
    # print(item)

# print("jeruk" in a) # mengecek apakah ada data pada set hasil berbentuk boolean

a.add("anggur") # menambah data pada set
# print(a)

a.remove("jeruk") # menghapus data pada set
# print(a)

b = {"strawberry", "blueberry"}
a.update(b) # menggabungkan dua set
# print(a)


c = a.union(b) # penggabungan dua set dengan set yang baru
# print(c)

a = {"apel", "jeruk", "ceri", 'mangga', "apel"}
b = {"jeruk", "mangga", "anggur", "kiwi"}
# print(a)
# print(b)

a.intersection_update(b) # menyimpan item yang sama dari dua buah set 
# print(a)

# cara kedua
c = a.intersection(b) # 
# print(c)

a.difference_update(b) # penggabungan dua set dengan set yang baru
# print(a)

a.symmetric_difference_update(b) # menyimpan item yang tidak sama dari dua buah set
# print(a)

#cara kedua
c = a.symmetric_difference(b)
# print(c)

# menambahkan list ke set
a = {"apel", "jeruk", "ceri", 'mangga', "apel", "durian"}
b = ["strawberry", "blueberry"]
a.update(b)
# print(a)

# menambhakan data tuple ke set
b = ("strawberry", "blueberry")
a.update(b)
# print(a)

#Menghapus item paling akhir pada set
a.pop()
# print(a)

#Menghapus semua item pada set
a.clear()
print(a)