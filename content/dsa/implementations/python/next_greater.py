values = [2, 1, 2, 4, 3]
answer = [-1] * len(values); stack = []
for i, value in enumerate(values):
    while stack and values[stack[-1]] < value: answer[stack.pop()] = value
    stack.append(i)
print(*answer)
