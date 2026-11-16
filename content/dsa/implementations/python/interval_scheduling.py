intervals = [(1, 3), (2, 4), (3, 5), (0, 7), (5, 7)]
chosen = []; finish = float('-inf')
for start, end in sorted(intervals, key=lambda item: (item[1], item[0])):
    if start >= finish: chosen.append((start, end)); finish = end
print(len(chosen))
