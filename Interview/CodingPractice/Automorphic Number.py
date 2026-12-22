
# square = num ** 2
# square_str = str(square)
# num_str = str(num)
# print(square_str)
# print(num_str)

# if square_str.endswith(num_str):
#     print(f"{num} is an automorphic number.")
# else:
#     print(f"{num} is not an automorphic number.")
num = 76
temp = num
countr = 0
square = num ** 2

while temp > 0:
    countr += 1
    temp //= 10

divisor = 10 ** countr
digit = square % divisor

if digit == num:
    print("Automorphic Number")
else:
    print("Not Automorphic Number")