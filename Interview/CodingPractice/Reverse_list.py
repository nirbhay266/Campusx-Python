nums=[43,54,65,76,87,98]
# rev=[]
# for i in range(len(nums)-1,-1,-1):
#     rev.append(nums[i])
# print(rev)
n=len(nums)
for i in range(len(nums)//2):
    temp=nums[i]
    nums[i]=nums[n-1-i]
    nums[n-1-i]=temp
print(nums)


