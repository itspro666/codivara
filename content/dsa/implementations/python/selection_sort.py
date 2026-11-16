values = [64, 25, 12, 22, 11]
for i in range(len(values)):
    smallest = min(range(i, len(values)), key=values.__getitem__)
    values[i], values[smallest] = values[smallest], values[i]
print(*values)
