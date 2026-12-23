# nums1 = [10, 20, 30,40, 40, 50]
# nums2 = [30, 40, 60, 70,50,80]
# common = []
# for i in nums1:
#     if i in nums2 and i not in common:
#         common.append(i)
# print(common)
nums1 = [10, 20, 30, 40, 40, 50]
nums2 = [30, 40, 60, 70, 50, 80]

# s = set(nums2)
# common = set()

# for i in nums1:
#     if i in s and i not in common:
#         common.add(i)
# print(common)

common = set(nums1) & set(nums2)
print(common)
