# def remove_duplicates(n, arr):
#     seen = set()
#     rightmost = {}
    
#     for i in range(n - 1, -1, -1):
#         if arr[i] not in seen:
#             rightmost[arr[i]] = i
#             seen.add(arr[i])
    
#     result = []
#     for i in range(n):
#         if rightmost[arr[i]] == i:
#             result.append(arr[i])
    
#     return result

# n = int(input())
# arr = list(map(int, input().split()))

# result = remove_duplicates(n, arr)
# print(*result)


# n = int(input())
# arr = list(map(int, input().split()))

# # Find rightmost index for each element
# last_occurrence = {}
# for i in range(n):
#     last_occurrence[arr[i]] = i

# # Print elements at their rightmost occurrence
# result = [arr[i] for i in range(n) if last_occurrence[arr[i]] == i]
# print(*result)



# n = int(input())
# arr = list(map(int, input().split()))

# # Find rightmost index for each element
# last_occurrence = {}
# for i in range(n):
#     last_occurrence[arr[i]] = i

# # Keep only elements at their rightmost occurrence
# result = [arr[i] for i in range(n) if last_occurrence[arr[i]] == i]
# print(' '.join(map(str, result)))





n = int(input())
s = input().strip()

stack = []
for c in s:
    if stack and ((stack[-1] == 'A' and c == 'B') or (stack[-1] == 'C' and c == 'D')):
        stack.pop()
    else:
        stack.append(c)

print(len(stack))



# n = int(input())
# s = input().strip()

# stack = []

# for char in s:
#     stack.append(char)
    
#     # Check if last two characters form "AB" or "CD"
#     if len(stack) >= 2:
#         last_two = stack[-2] + stack[-1]
#         if last_two == "AB" or last_two == "CD":
#             stack.pop()  # Remove last char
#             stack.pop()  # Remove second last char

# print(len(stack))