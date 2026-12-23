nums = [10, 20, 30, 40, 50]
n=len(nums)
temp=nums[n-1]
j=0
for i in range(1,len(nums)):
    nums[i]=nums[i-1]
    nums[j]=temp

print(nums)