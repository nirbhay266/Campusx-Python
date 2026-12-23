nums = [0, 12, 0, 45, 63, 0, 74]
j = 0

for i in range(len(nums)):
    if nums[i] != 0:
        temp = nums[i]
        nums[i] = nums[j]
        nums[j] = temp
        j += 1
print(nums)

