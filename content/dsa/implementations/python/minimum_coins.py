coins, amount = [1, 5, 7], 11
dp = [0] + [amount + 1] * amount
for coin in coins:
    for value in range(coin, amount + 1):
        dp[value] = min(dp[value], dp[value - coin] + 1)
print(dp[amount] if dp[amount] <= amount else -1)
