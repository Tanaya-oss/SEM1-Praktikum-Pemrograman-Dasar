data = 0
nilai = 0
nilai1 = int(input("Masukan nilai atau -1 untuk berhenti : "))

while nilai1 != -1:
    if nilai != -1:
        data= data + 1
        nilai = nilai1+nilai
        jumlah = nilai / data  
    nilai1= int(input("Masukan nilai atau -1 untuk berhenti : "))   
print("Rata-rata dari nilai yang dihasilkan =", jumlah)