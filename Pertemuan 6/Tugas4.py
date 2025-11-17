A = {100,7,8}
B = {200,4,5}
C = {300,2,3}
D = {100,200,300}

print("A irisan B")
print(A.intersection(B))
print()

print("B irisan C")
print(B.intersection(C))
print()

print("B irisan C irisan D") 
print(B.intersection(C,D))
print()

print("A irisan B irisan C irisan D")
print(A.intersection(B,C,D))
print()