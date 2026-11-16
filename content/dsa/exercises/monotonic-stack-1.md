<!-- status: DRAFT | topic: monotonic-stack | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Daily temperatures

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

For each day, report how many days must pass until a strictly warmer temperature. Use zero when no warmer day exists.

## Input format

First line n; second line contains n temperatures.

## Output format

Print n wait counts.

## Constraints

1 ≤ n ≤ 2×10^5.

## Sample input

```text
8
73 74 75 71 69 72 76 73
```

## Expected sample output

```text
1 1 4 2 1 1 0 0

```

## Hints

1. Store indices of unresolved days in a decreasing-temperature stack.
2. A warmer current day resolves every smaller temperature on the stack top.

## Guided solution (DRAFT)

Scan left to right. While the current temperature is strictly greater than the temperature at the top index, pop that index i and set answer[i]=currentIndex-i. Then push the current index. Equal temperatures remain unresolved because the problem asks for strictly warmer days.

**Time complexity:** O(n).  
**Auxiliary space:** O(n).


## Correctness, proof, and edge-case walkthrough (V29)

Maintain a stack of indices whose next strictly warmer day has not yet been found. Process days from left to right. While the current temperature is strictly greater than the temperature at the stack top, pop that earlier index `j` and set its answer to `i-j`. The current day is the first warmer day for `j`: it is warmer by the loop condition, and every day between `j` and `i` was already processed without resolving `j`, so none was warmer. Once all smaller unresolved temperatures are removed, push the current index. Equal temperatures are not popped because the required day must be strictly warmer, not merely equal. Any index left in the stack at the end has no warmer day to its right and retains answer zero.

The stack temperatures are non-increasing from bottom to top. Each index is pushed once and popped at most once, which is why the nested while loop is linear overall. Store indices rather than temperatures so the waiting distance can be computed. The answer array must be initialized to zero; unpopped indices then already have the correct result.

**Boundary review.** Test one day, strictly increasing temperatures, strictly decreasing temperatures, all equal temperatures, repeated plateaus followed by a warmer day, and a warmer day at the final position. Confirm equal values do not resolve one another and the output has exactly `n` waits.

**Complexity.** Every index enters and leaves the stack at most once, giving amortized `O(n)` time and `O(n)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
