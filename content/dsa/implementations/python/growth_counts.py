n = 4
linear_steps = n
pair_visits = sum(1 for _i in range(n) for _j in range(_i + 1, n))
print(f"n={n} linear={linear_steps} pairwise={pair_visits}")
