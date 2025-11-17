genap = 0
ganjil = 0

daftar = [
    [10, 15, 20],
    [25, 30, 35],
    [40, 45, 50]
]

for x in range(0,len(daftar)):
    for y in range(0,len(daftar[0])):
        if daftar[x][y] %2 == 0:
            genap+=1
        else:
           ganjil+=1



print("Jumlah elemen genap:",genap)
print("Jumlah elemen ganjil:",ganjil)