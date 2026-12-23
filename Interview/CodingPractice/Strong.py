a = 145
original = a
s = 0

while a > 0:
    b = a % 10
    a = a // 10
    d = 1

    for i in range(b, 1, -1):
        d = d * i

    s = s + d

if original==s and original > 0:
    print("Strong Number")
else:
    print("Not Strong Number")