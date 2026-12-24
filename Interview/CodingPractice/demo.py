nums = [1,2,3,4,5]
n = len(nums) + 1

# for i in range(1,n+1):
#     if i not in nums:
#         print(i)
#         break

expected_sum=0
list_sum=sum(nums)
expected_sum = n * (n+1) // 2
print("Mising Values",expected_sum-list_sum)


