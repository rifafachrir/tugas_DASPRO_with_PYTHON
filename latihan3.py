# Rifa Fachri Ramadhan
# 2503779

student_info = {
    "Alice": {"age": 20, "major": "Computer Science"},
    "Bob": {"age": 22, "major": "Mathematics"},
    "Charlie": {"age": 23, "major": "Physics"},
}

search = input("Masukan Nama Murid: ")
if search:
    info = student_info[search]
    print(f"Nama: {search}, Umur: {info['age']}, Jurusan: {info['major']}")
else:
    print("Murid tidak ditemukan.")