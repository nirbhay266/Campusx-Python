nums = [12, 45, 12, 63, 45, 74, 12, 35]
count=0
duplicates = []
for i in range(0,len(nums)):
    count=0
    for j in range(i,len(nums)):
        if nums[i]==nums[j]:
            count+=1
    if count>1 and nums[i] not in duplicates:
        duplicates.append(nums[i])
print(duplicates)
#------------------------------------------------
seen = set()
duplicates = set()
for i in range(0,len(nums)):
    if nums[i] in seen:
        duplicates.add(nums[i])
    else:
        seen.add(nums[i])

print(duplicates)






