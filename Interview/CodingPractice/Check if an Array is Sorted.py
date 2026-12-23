nums=[10,20,30,40]
is_sorted=True
for i in range(len(nums)-1):
    if nums[i]>nums[i+1]:
        is_sorted=False
        break
if is_sorted==True:
    print(nums)
