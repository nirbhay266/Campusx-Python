# param_1 = [2,7,11,15,5,6,7,8,9,10]
# param_2 = 35
# def three_sum(param_1,param_2):
#     for i in range(len(param_1)-2):
#         for j in range(i+1,len(param_1)-1):
#             for k in range(j+1,len(param_1)):
#                 if param_1[i]+param_1[j]+param_1[k]==param_2:
#                     print(param_1[i],param_1[j],param_1[k],"==> ",param_2)


# three_sum(param_1,param_2)

def three_sum(nums,target):
    nums.sort()
    res=[]
    for i in range(len(nums)-2):
        if i>0 and nums[i]==nums[i-1]:
            continue
        l,r=i+1,len(nums)-1
        while l<r:
            s=nums[i]+nums[l]+nums[r]
            if s<target:
                l+=1
            elif s>target:
                r-=1
            else:
                res.append((nums[i],nums[l],nums[r]))
                while l<r and nums[l]==nums[l+1]:
                    l+=1
                while l<r and nums[r]==nums[r-1]:
                    r-=1
                l+=1;r-=1
    return res
nums=[2,7,11,15,5,6,7,8,9,10]
target=35
print(three_sum(nums,target))