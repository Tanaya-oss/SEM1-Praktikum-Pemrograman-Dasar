tothrg = 0
isian = []
print("="*35)
print("SELAMAT DATANG DI KANTIN SEBLAK TRI")
print("="*35)
print("KODE | Nama Barang | Harga")
print("="*35,"""
1    | Kerupuk     | 2000
2    | Telur       | 3500
3    | Mie         | 2500
4    | Frozen food | 3000
5    | Sayuran     | 1000
6    | Ceker       | 5000
7    | Jamur       | 2000
8    | Sosis&Bakso | 2000
9    | Cikur       | 1000""")
print("="*35)

jenisbrg= int(input("Berapa jenis isian yang akan dibeli?: "))
while(jenisbrg!=0):
    kode = int(input("Masukan Kode Barang: "))
    jenisbrg-=1
    if (kode==1):
        bkd1 = int(input("Berapa banyak Kerupuk yang dibeli?: "))
        hbkd1 = bkd1*2000
        tothrg+=hbkd1
        
    elif(kode==2):
        bkd2 = int(input("Berapa banyak Telur yang dibeli?: "))
        hbkd2 = bkd2*3500
        tothrg+=hbkd2
        jenisbrg-=1
    elif(kode==3):
        bkd3 =  int(input("Berapa banyak Mie yang dibeli?: "))
        hbkd3 = bkd3*2500
        tothrg+=hbkd3
        jenisbrg-=1
    elif(kode==4):
        bkd4 =  int(input("Berapa banyak Frozen food yang dibeli?: "))
        hbkd4 = bkd4*3000
        tothrg+=hbkd4
        jenisbrg-=1
    elif(kode==5):
        bkd5 =  int(input("Berapa banyak Sayuran yang dibeli?: "))
        hbkd5 = bkd5*1000
        tothrg+=hbkd5
        jenisbrg-=1
    elif(kode==6):
        bkd6 =  int(input("Berapa banyak Ceker yang dibeli?: "))
        hbkd6 = bkd6*5000
        tothrg+=hbkd6
        jenisbrg-=1
    elif(kode==7):
        bkd7 =  int(input("Berapa banyak Jamur yang dibeli?: "))
        hbkd7 = bkd7*2000
        tothrg+=hbkd7
        jenisbrg-=1
    elif(kode==8):
        bkd8 =  int(input("Berapa banyak Sosis&Bakso yang dibeli?: "))
        hbkd8 = bkd8*2000
        tothrg+=hbkd8
        jenisbrg-=1
    elif(kode==9):
        bkd9 =  int(input("Berapa banyak Cikur yang dibeli?: "))
        hbkd9 = bkd9*1000
        tothrg+=hbkd9
        jenisbrg-=1
    else:
        print("Kode Isian tidak valid, silakan masukkan ulang.")

for i in range(1,10):
    print("Barang",i,": Rp",)

print("Struk Belanja".center(33,"="))
print(tothrg)
    