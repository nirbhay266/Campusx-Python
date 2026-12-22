strs = ["flower", "flow", "flight"]
shortest_str = min(strs, key=len)
print(shortest_str)
# def longest_common_prefix(strs):
#     if not strs:
#         return ""
    
#     # Find the shortest string in the list
#     shortest_str = min(strs, key=len)
    
#     for i in range(len(shortest_str)):
#         char = shortest_str[i]
#         for string in strs:
#             if string[i] != char:
#                 return shortest_str[:i]
    
#     return shortest_str

# print(longest_common_prefix(strs))

