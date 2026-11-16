<!-- status: DRAFT | topic: problem-solving-patterns | difficulty: BEGINNER | machine_io_candidate: true -->

# Pair sum in a sorted array

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a non-decreasing array and a target, determine whether two distinct indices have values that sum to the target.

## Input format

First line n target; second line contains n sorted integers.

## Output format

Print YES or NO.

## Constraints

0 ≤ n ≤ 2×10^5; negative values and duplicates are allowed.

## Sample input

```text
5 9
1 2 4 5 7
```

## Expected sample output

```text
YES

```

## Hints

1. Start at the lowest and highest indices.
2. If the sum is too small, increment left; if too large, decrement right.

## Guided solution (DRAFT)

With sorted input, the endpoint pair is the smallest and largest available pair. If its sum is below target, the current left value cannot pair with any remaining right-side value, so advance left. If too large, current right cannot pair with any remaining left-side value, so decrement right. Stop when the indices meet.

**Time complexity:** O(n).  
**Auxiliary space:** O(1).


## Correctness, proof, and edge-case walkthrough (V30)

Place pointers at the smallest and largest remaining indices. Because the array is non-decreasing, `a[left]+a[right]` is the largest pair sum that uses the current left index and the smallest pair sum that uses the current right index. If the sum is too small, no pair with this left value and any remaining right endpoint can reach the target, so discard the left index. If the sum is too large, no pair with this right value and any remaining left endpoint can be small enough, so discard the right index. Equality proves a valid pair because the loop maintains `left < right`, which guarantees distinct indices.

The sum must be computed in a wider integer type than the input when adding two signed 32-bit values could overflow. Duplicates are permitted, but one occurrence cannot be reused: `[3]` with target `6` is `NO`, while `[3,3]` is `YES`. The sorted-input precondition is essential to both elimination steps; do not apply this reasoning to an arbitrary array without sorting it first and considering whether output indices are required.

**Boundary review.** Test `n=0`, `n=1`, exactly two values, equal-valued distinct positions, negative numbers, targets below/above all possible sums, and a pair at opposite ends. Include a large positive sum and a large negative sum to exercise widened arithmetic.

**Complexity.** Each iteration moves one pointer inward, so time is `O(n)` and auxiliary space is `O(1)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
