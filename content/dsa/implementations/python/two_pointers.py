values = [1, 2, 4, 6, 10]
target = 10
left, right = 0, len(values) - 1
answer = (-1, -1)
while left < right:
    total = values[left] + values[right]
    if total == target:
        answer = (left, right)
        break
    if total < target:
        left += 1
    else:
        right -= 1
print(*answer)
