L = [4, 3, 2, 5, 6, 7]
# First method to find the left side smallest and right side greater element
# for i in range(1,len(L)-1):
#     flag = True

#     for j in range(0,i):
#         if L[j] >= L[i]:
#             flag = False
#     for j in range(i+1,len(L)):
#         if L[j] <= L[i]:
#             flag = False
#     if flag:
#         print(L[i])

# Second method to find the left side smallest and right side greater element

for i in range(1,len(L)-1):
    # print(L[0:i])
    # print(L[i+1:])
    if min(L[0:i]) < L[i] < min(L[i+1:]):
        print(L[i])


# # third method to find the left side smallest and right side greater element
# max_arr = []
# min_arr = []

# max_val = L[0]
# min_val = L[-1]

# for i in L:
#     if i > max_val:
#         max_val = i
#     max_arr.append(max_val)

# for i in range(len(L)-1,-1,-1):
#     if L[i] < min_val:
#         min_val = L[i]
#     min_arr.insert(0, min_val)

# for i in range(1,len(L)-1):
#     if max_arr  [i-1] < L[i] <min_arr[i+1]:
#         print(L[i])

