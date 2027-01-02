arr = [4, 1, 4, 2, 1]

freq = {}
max_freq = 0
ans = -1

for i in arr:
    freq[i] = freq.get(i, 0) + 1

for key, value in freq.items():
    if value > max_freq:
        max_freq = value
        ans = key

    elif max_freq == value and key < ans:
        ans = key

print(ans)
# arr = [4, 1, 4, 2, 1]

# answer = -1
# max_freq = 0

# arr.sort()
# start = 0

# while start < len(arr):
#     end = start

#     # Count equal elements
#     while end < len(arr) and arr[end] == arr[start]:
#         end += 1

#     current_freq = end - start
#     current_value = arr[start]

#     # Update answer
#     if current_freq > max_freq:
#         max_freq = current_freq
#         answer = current_value

#     elif current_freq == max_freq and current_value < answer:
#         answer = current_value

#     # Move to next group
#     start = end

# print(answer)