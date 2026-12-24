nums = [10, 20, 30, 40, 50,70,42,876,543,7654,321]
# temp = nums[-1]
# for i in range(len(nums)-1, -1, -1):
#     if i !=0 and i !=1:
#         nums[i]=nums[i-1]
#     else:
#         nums[i]=temp
# print(nums)
k=7
n=len(nums)-k


l=[]
for i in range(n,len(nums)):
    l.append(nums[i])
    
for i in range(0,n):
    l.append(nums[i])
print(l)



