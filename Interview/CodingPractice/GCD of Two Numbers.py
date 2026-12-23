# # GCD (Greatest Common Divisor) woh sabse bada number hota hai jo dono numbers ko completely divide karta hai
a = 12
b = 18

# while b != 0:
#     remainder = a % b
#     a = b
#     b = remainder

# print("GCD is:", a)
if a>b:
    smaller = b
else:
    smaller = a

for i in range(1, smaller+1):
    if (a % i == 0) and (b % i == 0):
        gcd = i
print("GCD is:", gcd)



# 2. Optimization — Euclidean Algorithm
# Ab tumhare pehle wale code ko samajhte hain.

# Euclidean Algorithm ek mathematical property par kaam karta hai:
# GCD(a,b)=GCD(b,a\bmod b)