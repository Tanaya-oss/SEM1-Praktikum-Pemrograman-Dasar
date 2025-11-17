data_angka = []
data_prima = []
total_prima = 0

print("Mencari Bilangan Prima <(^v^)>")

while True:
    calon_prima = int(input("Masukkan angka atau ketik -1 untuk berhenti: "))
    data_angka.append(calon_prima)
    if (calon_prima == 1):
        continue
    elif (calon_prima == 2):
        data_prima.append(calon_prima)
    elif (calon_prima == 3):
        data_prima.append(calon_prima)
    elif (calon_prima %2 ==0):
        continue
    elif (calon_prima %3 ==0):
        continue
    elif calon_prima == -1:
        break    
    else: 
        data_prima.append(calon_prima)

print()
print("Hasil Pencarian Bilangan Prima <(^-^)/")
print("Bilangan prima:",data_prima)
total_prima=sum(data_prima)
print("Jumlah bilangan prima:",total_prima)
print()