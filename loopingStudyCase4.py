# Rifa Fachri Ramadhan
# 2503779
# A
listBilangan = []
for i in range(1, 81):
    if(i % 3 == 0):
        listBilangan.append(str(i))
    elif(i % 5 == 0):
        listBilangan.append(str(i))

show = ', '.join(listBilangan)
print(show)