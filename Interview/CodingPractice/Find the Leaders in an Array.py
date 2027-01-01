# nums = [16, 17, 4, 3, 5, 2]
# le = []
# for i in range(len(nums)):
#     is_leader = True
#     for j in range(i+1, len(nums)):
#         if nums[i] <= nums[j]:
#             is_leader = False
#             break
#     if is_leader:
#         le.append(nums[i])
# print(le)


nums = [16, 17, 4, 3, 5, 2]
le = []
if len(nums) > 0:
    largest = nums[-1]
    le.append(largest)

    for i in range(len(nums)-2, -1, -1):
        if nums[i] > largest:
            largest = nums[i]
            le.append(largest)

    le.reverse()

print(le) 