L=[1,22,13,7]
s=35
d={}
curr_sum=0
for i in range(len(L)):
    curr_sum+=L[i]
    if curr_sum==s:
        print("subarray found from index 0 to ",i)
        break
    if curr_sum-s in d:
        print("subarray found from index ",d[curr_sum-s]+1," to ",i)
        break
    d[curr_sum]=i