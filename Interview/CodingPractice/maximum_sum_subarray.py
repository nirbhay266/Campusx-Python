L = [-2,4,7,-1,6]

d = {}
for i in range(0, len(L)):
    subarray=[]
    for j in range(i, len(L)):
        subarray.append(L[j])
        d[sum(subarray)] = subarray

max_sum = max(d.keys())
for i in d.keys():
    if i == max_sum:
        print("Maximum sum is: ", max_sum)
        print("Subarray is: ", d[i])