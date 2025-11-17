daftar = [
    [0,0,0],
    [0,0,0]
]

baris = 2
kolom = 3

for x in range(baris):
    for y in range(kolom):
        print(f"Masukkan nilai ke-[{x}][{y}]", end= '')
        daftar[x][y] = int(input(" "))
        if x == 0 and y == 2:
            print("~"*30)
        
for i in range(0,len(daftar)):
    for j in range(0,len(daftar[0])):
        print(daftar[i][j],end=' ')
    print()