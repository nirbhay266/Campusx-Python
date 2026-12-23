# l=[2,3,4,5,6,7,8,9,10]

# def two_sum(l,target):
#     for i in range(len(l)-1):
#         for j in range(i+1,len(l)):
#             if l[i]+l[j]==target:
#                 print(l[i],l[j],"==> ",target)


# two_sum(l,15)
param_1 = [2,7,11,15]
param_2 = 9
def two_sum(param_1,param_2):
    for i in range(len(param_1)-1):
        for j in range(i+1,len(param_1)):
            if param_1[i]+param_1[j]==param_2:
                print(param_1[i],param_1[j],"==> ",param_2)


two_sum(param_1,param_2)