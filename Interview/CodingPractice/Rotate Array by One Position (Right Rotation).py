nums = [10, 20, 30, 40, 50]
# rotate=[nums[-1]]
# for i in range(len(nums)-1):
#     rotate.append(nums[i])
# print(rotate)
temp = nums[-1]
for i in range(len(nums)-1, -1, -1):
    if i !=0:
        nums[i]=nums[i-1]
    else:
        nums[i]=temp
print(nums)