tothrg = 0
i = 0
p = 1
isian = [0]

print("="*45)
print("SELAMAT DATANG DI TOKO GROSIR SKINCARE NIYA")
print("="*45)
print("Kode | Nama Barang            | Harga")
print("="*45,"""
1    | Serum Nutrishe         | 130000
2    | Moisturizer FFY        | 119000
3    | Facial Wash Wardah     | 25000
4    | Cleansing Oil Skin1004 | 170000
5    | Masker Wajah Bioaqua   | 3000
6    | Sunscreen OMG          | 22000
7    | Bodylotion Marina      | 15000""")
print("="*45)

jenisbrg= int(input("Berapa jenis skincare yang dibeli?: "))
while(jenisbrg!=0):
    kode = int(input("Masukan Kode Barang: "))   
    if (kode==1):
        bkd1 = int(input("Berapa banyak Serum Nutrishe yang dibeli?: "))
        hbkd = bkd1*130000
        isian.append(hbkd)
        tothrg+=hbkd
    elif(kode==2):
        bkd2 = int(input("Berapa banyak Moisturizer FFY yang dibeli?: "))
        hbkd = bkd2*119000
        isian.append(hbkd)
        tothrg+=hbkd   
    elif(kode==3):
        bkd3 =  int(input("Berapa banyak Facialwash Wardah yang dibeli?: "))
        hbkd = bkd3*25000
        isian.append(hbkd)
        tothrg+=hbkd
    elif(kode==4):
        bkd4 =  int(input("Berapa banyak Cleansing Oil Skin1004 yang dibeli?: "))
        hbkd = bkd4*170000
        isian.append(hbkd)
        tothrg+=hbkd
    elif(kode==5):
        bkd5 =  int(input("Berapa banyak Masker Wajah Bioaqua yang dibeli?: "))
        hbkd = bkd5*3000
        isian.append(hbkd)
        tothrg+=hbkd
    elif(kode==6):
        bkd6 =  int(input("Berapa banyak Sunscreen OMG yang dibeli?: "))
        hbkd = bkd6*22000
        isian.append(hbkd)
        tothrg+=hbkd
    elif(kode==7):
        bkd7 =  int(input("Berapa banyak Body lotion Marina yang dibeli?: "))
        hbkd = bkd7*15000
        isian.append(hbkd)
        tothrg+=hbkd
    else:
        print("Kode Isian tidak valid, silakan masukkan ulang.")
        jenisbrg+=1
        i-=1
    i+=1
    jenisbrg-=1
    
print()    
print("Struk Belanja".center(40,"="))
while(p!=i+1):
    print("Barang",p, ": Harga Rp ",isian[p])
    p+=1
    
print("="*40)
print("Total Harga: ",tothrg)
if(20000<tothrg<50000):
    diskon = 0.1
    persen = "10%" 
elif(50000<tothrg<100000):
    diskon = 0.15
    persen = "15%"
elif(100000<tothrg):
    diskon = 0.2  
    persen = "20%"  
else:
    diskon = 0
    persen = "0%"

hrgdiskon = float(tothrg*diskon)
totbaru = tothrg - hrgdiskon
print("Diskon",persen,":",hrgdiskon) 
print("Total yang harus dibayar : ",totbaru)
print()
print("Terima kasih telah berbelanja!")
      
