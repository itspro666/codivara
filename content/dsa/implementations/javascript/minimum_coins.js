const amount = 11, coins = [1, 5, 7], dp = Array(amount + 1).fill(amount + 1); dp[0] = 0;
for (const coin of coins) for (let value = coin; value <= amount; value++) dp[value] = Math.min(dp[value], dp[value - coin] + 1);
console.log(dp[amount] <= amount ? dp[amount] : -1);
