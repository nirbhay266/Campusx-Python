nums = [1,1,1,1,1]
count=0
total=0
for i in range(len(nums)):
    if nums[i]==1:
        count+=1
    else:
        count=0
    if count>total:
        total=count
print(total)