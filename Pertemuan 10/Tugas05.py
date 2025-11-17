daftar = []
angka = 10

for i in range(0,4):
    daftar.append([angka, angka+1])
    angka+=2

daftar_baru = []
for j in daftar:
    daftar_baru.append(j[0])

print(daftar_baru)