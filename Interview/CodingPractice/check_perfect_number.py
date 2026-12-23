num = 28
ran=num//2
total = 0

for i in range(1, ran+1):
    if  num%i==0:
        total += i

if total == num and num > 0:
    print("Perfect Number")
else:
    print("Not Perfect Number")




