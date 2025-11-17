#import module matematika math
import math

#input koefisien dari keyboard
a = int(input('Masukkan a: '))
b = int(input('Masukkan b: '))
c = int(input('Masukkan c: '))

#hitung diskriminan d
d = (b**2)-(4*a*c)

if d<0:
    print("Persamaan kuadrat tidak memiliki akar real (kedua akar tidak real)")
else:
    #menemukan x1 dan x2
    x1 = (-b+math.sqrt(d))/(2*a)
    x2 = (-b-math.sqrt(d))/(2*a)
    print('Solusinya adalah {0} dan {1}'.format(x1,x2))


