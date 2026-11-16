values = [2, 1, 5, 1, 3, 2]
window = 3
current = sum(values[:window])
best = current
for right in range(window, len(values)):
    current += values[right] - values[right - window]
    best = max(best, current)
print(best)
