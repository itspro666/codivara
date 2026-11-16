<!-- status: DRAFT | topic: dynamic-programming | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Minimum coins

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given coin denominations and a target amount, return the minimum number of coins needed to make the amount, or -1 if impossible. Each denomination can be used unlimited times.

## Input format

First line n amount; second line contains n positive coin denominations.

## Output format

Print the minimum coin count or -1.

## Constraints

1 ≤ n ≤ 100; 0 ≤ amount ≤ 10^5; denominations are positive.

## Sample input

```text
3 11
1 5 7
```

## Expected sample output

```text
3

```

## Hints

1. Define dp[x] as the minimum number of coins for amount x.
2. Transition from every denomination not exceeding x.

## Guided solution (DRAFT)

Set dp[0]=0 and all other states to infinity. For each amount x, consider every coin c≤x and minimize dp[x] with dp[x-c]+1 when that predecessor is reachable. The answer is dp[amount] or -1 if it remains infinity. This solves the unbounded version; a 0/1 coin constraint would require a different transition order/state.

**Time complexity:** O(amount × n).  
**Auxiliary space:** O(amount).


## Correctness, proof, and edge-case walkthrough (V29)

Let `dp[x]` be the minimum number of coins whose values sum to `x`, with `dp[0]=0` and all positive amounts initially unreachable. Any non-empty optimal representation of amount `x` ends with some denomination `c <= x`; removing that final coin leaves a representation of `x-c`. If the predecessor were not optimal, replacing it with a better one would improve the representation of `x`, contradicting optimality. Thus `dp[x] = 1 + min(dp[x-c])` over reachable predecessors. Evaluating amounts in increasing order ensures each predecessor is already known. Since denominations may be reused without limit, each amount may consider every denomination; this is the unbounded variant.

Do not confuse this with 0/1 coin change, where each physical coin may be used once. Also avoid using a finite sentinel that can overflow when adding one; check predecessor reachability before incrementing. Duplicate denomination values do not change the answer, though they repeat work. The answer for amount zero is zero, including when no denomination can make a positive amount.

**Boundary review.** Check amount zero, a denomination equal to the target, a target smaller than every denomination, an impossible target, denomination one, duplicate denominations, and a target at the maximum constraint. Include non-canonical coin systems such as `{1,3,4}` for amount `6` to catch greedy-only solutions.

**Complexity.** For `A` amounts and `n` denominations, the straightforward recurrence costs `O(A·n)` time and `O(A)` space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
