nilai = set({3,6,9,2,5,7})
print("nilai :",nilai)

nilai.update({1,2,3,4,5,6,7,8,9,10})
print("nilai setelah proses penambahan :",nilai)

nilai.difference_update({1,3,4,5,7,8,10})
print("nilai setelah proses penghapusan :",nilai)
print()