def quick_sort(a):
    if len(a) < 2: return a
    pivot = a[len(a) // 2]
    return quick_sort([x for x in a if x < pivot]) + [x for x in a if x == pivot] + quick_sort([x for x in a if x > pivot])
print(*quick_sort([4, 2, 4, 1, 9, 2, 5]))
