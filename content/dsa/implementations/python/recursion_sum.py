def total(values, index=0):
    if index == len(values):
        return 0
    return values[index] + total(values, index + 1)

print(total([1, -2, 3, 4, 5]))
