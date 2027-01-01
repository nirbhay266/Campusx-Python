# First Approach
nums = [10, 20,20, 30,10, 40]
freq = {}

for i in nums:
    if i not in freq:
        freq[i]=1
    else:
        freq[i]+=1
result=[]
for key, value in freq.items():
    result.append([key,value])
print(result)

# Second approach
nums = [4, 7, 4, 2, 7, 4]

freq = {}

for i in nums:
    # A new value starts at zero before its first occurrence.
    # Repeated values increase their existing count.
    freq[i] = freq.get(i, 0) + 1

result = []
for key, value in freq.items():
    result.append([key, value])
print(result)