num = 583729
s = num % 10

while num > 0:
    digit = num % 10

    if digit < s:
        s = digit

    if s == 0:
        break

    num //= 10

print(s)