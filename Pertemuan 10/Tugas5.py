array = []
nilai = 10
for i in range(4):
    array.append([nilai,nilai+1])
    nilai+=2
print(array)

kolom_pertama = []
for x in array:
    kolom_pertama.append(x[0])

print(kolom_pertama)
