list_ray = []
list_lipat = []
data_ray = 0

jum_ray = int(input("\nMasukkan jumlah elemen dalam array: "))
for i in range (0,jum_ray):
    data_ray+=1
    list_ray.append(data_ray)
    
print(list_ray)
lipat = int(input("Masukkan kelipatan yang ingin ditampilkan: "))
while(data_ray!=0):
    if(data_ray%lipat==0):
        list_lipat.append(data_ray)
    data_ray-=1
    list_lipat.sort()

print()
if(jum_ray<lipat):
    print("Tidak ada elemen yang merupakan kelipatan",lipat)
else:
    print("Elemen yang merupakan kelipatan dari",lipat,":")
    print(list_lipat)
print()
