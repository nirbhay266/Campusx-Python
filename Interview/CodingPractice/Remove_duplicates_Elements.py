nums = [12, 45, 12, 63, 45, 74, 63, 35]
# d=[]
# for i in range(len(nums)):
#     if nums[i] not in d:
#         d.append(nums[i])
# print(d)
d=set()
result=[]
for i in nums:
    if i not in d:
        d.add(i)
        result.append(i)
print(result)
