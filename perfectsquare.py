n = int(input("Enter start: "))
e = int(input("Enter end: "))
jk = []
l = []

for i in range(n, e + 1):
    if 999 < i < 9999:
        root = int(i ** 0.5)

        if root * root == i:
            jk.append(i)

for j in jk:
    even=True
    for k in str(j):
        if int(k) % 2 != 0:
            even=False
            
    if even:
            l.append(j)

print(l)

        


