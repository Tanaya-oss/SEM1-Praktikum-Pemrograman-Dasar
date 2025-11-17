def jumlah(a,b):
    print("Hasil penjumlahan = ",a+b)

def kurang(a,b):
    print("Hasil pengurangan = ", a-b)

def kali(a,b):
    print("Hasil perkalian = ", a*b)

def bagi(a,b):
    print("Hasil pembagian = ",a/b)

def pangkat(a,b):
    print("Hasil perpangkatan = ",a**b)

def akar(a):
    print("Hasil akar kuadrat = ",a**0.5)

def menu():
    print("\n")
    print("-----------MENU-----------")
    print("[1] Penjumlahan")
    print("[2] Pengurangan")
    print("[3] Perkalian")
    print("[4] Pembagian")
    print("[5] Perpangkatan")
    print("[6] Akar Kuadrat")
    print("[7] Keluar")
    menu = int(input("PILIH MENU> "))
    print("\n")
    if menu <5:
        a = int(input ("Masukkan angka pertama: "))
        b = int(input ("Masukkan angka kedua: "))

    if menu == 1:
        jumlah(a,b)
    elif menu == 2:
        kurang(a,b)
    elif menu == 3:
        kali(a,b)
    elif menu == 4:
        bagi(a,b)
    elif menu == 5:
        a = int(input("Masukkan angka: "))
        b = int(input("Masukkan angka kuadrat: "))
        pangkat(a,b)
    elif menu == 6:
        a = int(input("Masukkan angka: "))
        akar(a)
    else:
        exit()

def identitas(nama,nim):
    print("Nama : ",nama)
    print("NIM : ", nim)

if __name__==("__main__"):
    nama = input("Masukkan Nama Anda: ")
    nim = int(input("Masukkan NIM Anda: "))
    identitas(nama,nim)
    while(True):
        menu()