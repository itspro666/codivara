values = [-5, 2, -5, 0, 2, -1]
lo, hi = min(values), max(values)
counts = [0] * (hi - lo + 1)
for value in values: counts[value - lo] += 1
sorted_values = [value for offset, count in enumerate(counts) for value in [offset + lo] * count]
print(*sorted_values)
