list_data = [1,5,4,6,7,12,45,9,99,55,100,88,75,60]
list_genap = []
list_ganjil = []
genap = 0
ganjil = 0

print()
print("Data array:",list_data)
for list_data in list_data:
    if (list_data%2 == 0):
        list_genap.append(list_data)
        genap+=1
    else:
        list_ganjil.append(list_data)
        ganjil+=1
print()
print("Ini adalah angka genap :",list_genap)
print("Jumlah angka genap     :", genap)
print("Ini adalah angka ganjil :",list_ganjil)
print("Jumlah angka ganjil     :", ganjil)