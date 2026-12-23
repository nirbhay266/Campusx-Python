nums = [12, 45, 89, 89, 23]
largest = nums[0]

for i in nums:
    if i > largest:
        largest = i

remaining = []

for i in nums:
    if i < largest:
        remaining.append(i)

if remaining:
    second = remaining[0]

    for i in remaining:
        if i > second:
            second = i

    print(second)
else:
    print("No second largest")