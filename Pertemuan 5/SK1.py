import random
computer = random.randint(1,10)
user = int(input("Tebak angka dari 1 hingga 10: "))

while (True):
    if computer == user:
        print("Tebakan benar!")
        break
    elif computer > user:
        print("Terlalu kecil!")
    elif(user>10):
        print("Masukan hanya angka antara 1 sampai 10!")
    else:
        print("Terlalu besar")
    user = int(input("Tebak angka dari 1 hingga 10: "))     
