import Tugas2pilihan
def persegi():
    print("Menghitung Luas Persegi Panjang: ")
    p = float(input("Masukkan Panjang: "))
    l = float(input("Masukkan Lebar : "))
    luas = p*l
    print("Luas Persegi Panjang adalah ",luas)
    print()
    print("Coba lagi [Y/N]?")
    back = input().upper()
    if back == "Y":
        Tugas2pilihan.menu()
    else:
        exit()

def lingkaran():
    print("Menghitung Luas Lingkaran")
    r = float(input("Masukkan Jari-Jari: "))
    luas = 3.14*(r**2)
    print("Luas Lingkaran adalah: ",luas)
    print()
    print("Coba lagi [Y/N]?")
    back = input().upper()
    if back == "Y":
        Tugas2pilihan.menu()
    else:
        exit()

def segitiga():
    print("Menghitung Luas Segitiga")
    a = float(input("Masukkan ALas: "))
    t = float(input("Masukkan Tinggi: "))
    luas = (a*t)/2
    print("Luas Segitiga adalah ",luas)
    print()
    print("Coba Lagi [Y/N]?")
    back = input().upper()
    if back == "Y":
        Tugas2pilihan.menu()
    else:
        exit()



