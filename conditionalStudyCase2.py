# Rifa Fachri Ramadhan
# 2503779
# 1A


JK = input("Masukan jenis kelamin (L/P): ")
umur = int(input("masukan umur calon: "))
tinggi = int(input("Masukan tinggi badan (cm): "))
IQ = int(input("Masukan tingkat kepintara (IQ): "))
calon = {
    'JK': JK.lower(),
    'umur': umur,
    'tinggi': tinggi,
    'IQ': IQ
}

if(calon['JK'] == 'l'):
    if(calon['umur'] >= 18 and calon['umur'] <= 25 and calon['tinggi'] == 175 and calon['IQ'] >= 130):
        print("Semua kriteria calon model terpenuhi")
    else: 
        print("Kriteria calon model tidak terpenuhi")
elif(calon['JK']== 'p'):
    if(calon['umur'] >= 18 and calon['umur'] <= 25 and calon['tinggi'] == 170 and calon['IQ'] >= 130):
        print("Semua kriteria calon model terpenuhi")
    else:
        print("Kriteria calon model tidak terpenuhi")
else: 
    print("data jenis kelamin tidak valid")
    
    
