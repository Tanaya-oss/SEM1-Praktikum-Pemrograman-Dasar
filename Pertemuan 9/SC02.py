data_angka = []
total_angka = 0
p = 1
q = 6


for i in range (1,q):
    print("Masukkan angka ke-",p,":", end = "")
    data = float(input(" "))
    data_angka.append(data)
    print(data_angka)
    total_angka+=data
    p+=1

while True:
    print("\nPilihan")
    print("1. Lihat jumlah dari semua angka yang telah di-inputkan")
    print("2. Lihat rata-rata dari angka yang telah di-inputkan")
    print("3. Keluar")
    pilihan = int(input("Masukkan pilihan: "))
    
    if pilihan == 1:
        print("Jumlah Total Angka:",total_angka)
    elif pilihan == 2:
        rata = total_angka / 5
        print("Rata-rata Angka:",rata)
    elif pilihan == 3:
        break
    else:
        print("Pilihan tidak valid")