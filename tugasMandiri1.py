#Rifa Fachri Ramadhan
#2503779

nilai_mahasiswa = [88, 75, 63, 97, 82, 74, 91, 80, 81, 63]


print("nilai tertinggi: ", max(nilai_mahasiswa))
print("nilai terendah: ", min(nilai_mahasiswa)) 
avg = sum(nilai_mahasiswa) / len(nilai_mahasiswa)
print("nilai rata-rata: ", avg)
nilai_mahasiswa.sort(reverse=True)
print(nilai_mahasiswa)
print("nilai ke 2 tertinggi: ", nilai_mahasiswa[1])