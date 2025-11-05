#Dictionary
# jika ada dua key maka key yang pertama bakal terganti dengan yang baru
kucing = {
    "name": "Shella",
    "name": "Bule",
    "age": 2,
    "ras": "Anggora",
    "jantan": True,
    "hobi": ["tidur", "makan"]
}

# print(kucing)
# panggil satu key
nama = kucing["name"]
# print(kucing.get("age")) # cara lain memanggil key
# print(nama)

# print(kucing["hobi"][0]) # memanggil list pada key hobi

# update

kucing["age"] = 1
print(kucing)
kucing.update({"age":2})
print(kucing)

# nama key dan value di dictionary
kucing["warna"] = "putih" # menambah key dan value baru
print(kucing)

#menghapus key dan dictionary
kucing.pop("warna") # menghapus key warna
print(kucing)

# print(len(kucing)) #menghitung banyak key pada dictionary

# print(kucing.values()) # menampilkan value pada dictionary
# print(kucing.keys()) # menampilkan key pada dictionary

# membuat dictionary dengan cara lain
buah = dict(nama = "Apel",
     warna = "Merah", 
     manis = True)

# print(buah)

# ubah data dictionary ke tuple
items = kucing.items()
print(items)
if "name" in kucing:
    print("ada key name di kucing")

mahasiswa = [
    {
    "id": 2509779,
    "nama": "Rifa Fachri Ramadhan",
    "fakultas": "Cibiru",
    "prodi": "RPL",
    "kelas": ["1A"]
    },
    {
    "id": 2503780,
    "nama": "Ray Imanuel",
    "fakultas": "Cibiru",
    "prodi": "RPL",
    "kelas": ["1A", "1C"]
    }
]
print(mahasiswa)
print(mahasiswa[0]["nama"]) # memanggil nama mahasiswa dengan id 2503779