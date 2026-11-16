<!-- status: DRAFT | topic: counting-radix-sort | difficulty: ADVANCED | machine_io_candidate: true -->

# LSD radix sort

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Sort non-negative integers using stable base-10 digit passes from the ones place to the highest required digit.

## Input format

First line n; second line contains n non-negative integers.

## Output format

Print sorted values on one line.

## Constraints

0 ≤ n ≤ 10^5; 0 ≤ value ≤ 10^9.

## Sample input

```text
6
170 45 75 90 802 24
```

## Expected sample output

```text
24 45 75 90 170 802

```

## Hints

1. Use a stable counting pass for each digit.
2. Stop when the divisor exceeds the maximum input value.

## Guided solution (DRAFT)

For divisor 1, 10, 100 and so on, stably group values by the current decimal digit. Stability preserves the order established by the lower digits. All values are non-negative, so no sign normalization is required. Handle the all-zero and empty-array cases.

**Time complexity:** O(d(n + b)) where b=10 and d is the maximum decimal digit count.  
**Auxiliary space:** O(n + b).


## Correctness, proof, and edge-case walkthrough (V28)

Process decimal digits from least significant to most significant using a stable counting pass for each digit. After the ones pass, the array is ordered by the ones digit. Assume that after processing positions below the current digit, the array is ordered by that lower-digit suffix. A stable pass on the current digit orders by the current digit while preserving the prior order among values with equal current digits; the result is therefore ordered by the combined suffix through the current digit. By induction, after the most significant required digit is processed, values are fully sorted.

Stability is essential. An unstable digit sort can destroy the ordering established by earlier, less-significant passes. Determine the number of passes from the maximum value; for an all-zero array, one pass is sufficient or the implementation may safely handle the zero maximum as a special case. The contract restricts values to non-negative integers, so no sign-bit normalization is required. Avoid multiplying the divisor after it has exceeded the useful range if that multiplication could overflow; use a guarded loop or wider arithmetic.

**Boundary review.** Test `n=0`, all zeros, one value, values with different digit lengths, repeated values, maximum `10^9`, and arrays already sorted/reverse-sorted. Confirm every pass uses the same stable rule and the final output contains exactly `n` values.

**Complexity.** With `d` decimal digits and base `b=10`, each pass costs `O(n+b)`, for `O(d(n+b))` time and `O(n+b)` auxiliary storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
