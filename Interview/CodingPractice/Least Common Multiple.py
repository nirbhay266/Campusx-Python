

from itertools import product


a = 4
b = 6

if a > b:
    l = a
else:
    l = b

# for i in range(l, a*b + 1):
#     if i % a == 0 and i % b == 0:
#         print("LCM is:", i)
#         break
product = a * b
while b!= 0:
    remainder= a % b
    a = b
    b = remainder
    gcd=a
    lcm = product // gcd

print("GCD is:", gcd)
print("LCM is:", lcm)

 #Short Handwritten Notes
# LCM — Optimized Approach
# - LCM = Smallest common multiple.
# - Original product store karo.
# - Euclidean algorithm se GCD nikalo.
# - LCM = Product // GCD.