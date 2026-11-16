values = [3, -2, 5, 1, 6]
prefix = [0]
for value in values:
    prefix.append(prefix[-1] + value)
left, right = 1, 3  # inclusive, zero-based
print(prefix[right + 1] - prefix[left])
