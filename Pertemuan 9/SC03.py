data_angka = [4,5,11,12,14,16,16,19]
data_prima = []

print("Mencari Bilangan Prima <(^v^)>\ndari array",data_angka)
for data_angka in data_angka:
    if data_angka == 1:
        continue
    elif data_angka == 2:
        data_prima.append(data_angka)
    elif data_angka == 3:
        data_prima.append(data_angka)
    elif data_angka % 2 == 0:
        continue
    elif data_angka % 3 == 0:
        continue
    else:
        data_prima.append(data_angka)
     
print()
print("Hasil Pencarian Bilangan Prima <(^-^)/")
print("Bilangan prima:",data_prima)
total_prima=len(data_prima)
print("Jumlah bilangan prima:",total_prima)
print()