num = 1223522
target = 2

count = 0
while num > 0:
    digit = num % 10
    if digit == target:
        count += 1
    num //= 10
print(f"Frequency of digit {target} is: {count}")




