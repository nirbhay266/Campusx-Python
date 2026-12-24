# nums = [10, 20, 30, 40, 50]
# k=2
# n = len(nums)
# for i in range(k,n):
#     temp = nums[i]
#     nums[i] = nums[n-1-i]
#     nums[n-1-i] = temp
# print(nums)
 
# l=[]
# if len(nums)>0:
#     k = k % len(nums)
#     n=len(nums)-k
#     for i in range(n,len(nums)):
#         l.append(nums[i])

#     for i in range(0,n):
#         l.append(nums[i])
#     print(l)
# else:
#     print("Empty List")
def reverse(nums, left, right):
    while left < right:
        temp = nums[left]
        nums[left] = nums[right]
        nums[right] = temp

        left += 1
        right -= 1
nums = [10, 20, 30, 40, 50]
k = 2
n = len(nums)

if n > 0:
    k = k % n

    reverse(nums, 0, n-1)
    reverse(nums, 0, k-1)
    reverse(nums, k, n-1)

print(nums)