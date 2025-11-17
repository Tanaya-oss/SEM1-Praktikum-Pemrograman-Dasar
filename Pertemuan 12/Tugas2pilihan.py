import Tugas2rumus
#Mencetak Menu
def menu():
    print("Pilih bentuk 2D")
    print()
    print("1. Persegi Panjang")
    print("2. Lingkaran")
    print("3. Segitiga")
    print("4. Keluar")
    pilihan = int(input("Masukkan nomor menu: "))
    if pilihan == 1:
        Tugas2rumus.persegi()
    elif pilihan == 2:
        Tugas2rumus.lingkaran()
    elif pilihan == 3:
        Tugas2rumus.segitiga()
    elif pilihan == 4:
        exit()

while True:
    menu()