<!-- status: DRAFT | topic: linear-search | difficulty: BEGINNER | machine_io_candidate: true -->

# Find minimum and maximum

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Find the minimum and maximum values in one pass. For an empty input, print EMPTY.

## Input format

First line n; second line contains n integers when n>0.

## Output format

Print min max, or EMPTY for n=0.

## Constraints

0 ≤ n ≤ 10^6; values fit signed 64-bit integers.

## Sample input

```text
5
4 -2 9 1 7
```

## Expected sample output

```text
-2 9

```

## Hints

1. Initialize both values from the first element when n>0.
2. Update both extrema for each remaining item.

## Guided solution (DRAFT)

Handle n=0 before reading an initial value. Otherwise initialize minimum and maximum to the first item and scan the rest, updating each when needed. This uses two comparisons per value in a simple implementation; comparison-count optimizations are optional and must handle odd lengths correctly.

**Time complexity:** O(n).  
**Auxiliary space:** O(1).


## Correctness, proof, and edge-case walkthrough (V29)

If `n=0`, print the explicitly specified token `EMPTY` before attempting to read or initialize from an array element. Otherwise initialize both `minimum` and `maximum` to the first value. After processing any non-empty prefix, maintain the invariant that these variables are respectively the smallest and largest values in that prefix. For each next value `x`, replace the minimum if `x` is smaller and replace the maximum if `x` is larger. The invariant is preserved, and after the final value the two variables are the extrema of the entire input. Initializing from the first value is essential because the domain includes negative values and the full signed 64-bit range.

The input format says the second line contains values when `n>0`; robust parsing should tolerate ordinary whitespace between integers without accidentally treating an absent second line as a numeric zero. The empty case is a distinct output contract, not the pair `0 0`. Comparisons do not require arithmetic on the values, so avoid computing `max-min`, which could overflow for extreme endpoints.

**Boundary review.** Test `n=0`, one element, all negative values, all positive values, all equal values, extrema at both signed 64-bit limits, and a maximum-size input. Confirm the output is `min max` in that order and no value is narrowed to 32 bits.

**Complexity.** The scan reads each value exactly once: `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
