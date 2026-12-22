n=875659
l=0
while n>0:
    r=n%10
    if r>l:
        l=r
    if l == 9:
        break
    n=n//10
print("Largest digit is:", l)