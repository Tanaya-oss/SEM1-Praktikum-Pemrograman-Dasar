data_angka = []
total_angka = 0

while True:
    for i in range (1,6):
        data = float(input("Masukkan angka sebanyak 5 kali: "))
        data_angka.append(data)
        total_angka+= data

    print("Angka yang telah di-inputkan:",data_angka)
    print("\nPilihan")
    print("1. Lihat jumlah dari semua angka yang telah di-inputkan")
    print("2. Lihat rata-rata dari angka yang telah di-inputkan")
    pilihan = int(input("Masukkan pilihan: "))
    
    if pilihan == 1:
        print("Jumlah Total Angka:",total_angka)
    elif pilihan == 2:
        rata = total_angka / 5
        print("Rata-rata Angka:",rata)
    else:
        print("Pilihan tidak valid")