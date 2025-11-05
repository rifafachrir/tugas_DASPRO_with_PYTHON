# Rifa Fachri Ramadhan
# 2503779


students = {
    "Alice": "Computer Science",
    "Bob": "Mathematics",
    "Charlie": "Physics",
    "David": "Computer Science",
    "Eve": "Mathematics"
}

countCompSci = 0
countMath = 0
countPhysics = 0

for major in students.values():
    if(major == "Computer Science"):
        countCompSci = int(countCompSci) + 1
    elif(major == "Mathematics"):
        countMath = int(countMath) + 1
    elif(major == "Physics"):
        countPhysics = int(countPhysics) + 1


print(f"Jumlah murid computer science: {countCompSci}" )
print(f"Jumlah murid matematika: {countMath}")
print(f"Jumlah murid fisika: {countPhysics}")