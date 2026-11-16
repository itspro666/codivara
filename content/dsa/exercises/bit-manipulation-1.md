<!-- status: DRAFT | topic: bit-manipulation | difficulty: BEGINNER | machine_io_candidate: true -->

# Count set bits

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

For each non-negative integer, count how many one-bits appear in its binary representation.

## Input format

First line n; second line contains n integers.

## Output format

Print one set-bit count per input value.

## Constraints

0 ≤ n ≤ 10^5; 0 ≤ value < 2^63.

## Sample input

```text
4
0 7 8 15
```

## Expected sample output

```text
0
3
1
4

```

## Hints

1. Repeatedly clear the lowest set bit with x &= x - 1.
2. The loop executes once per set bit.

## Guided solution (DRAFT)

For each value, initialize count to zero. While the value is nonzero, clear its lowest set bit and increment the count. This Kernighan loop performs one iteration per set bit, so it is O(number of set bits), bounded by the integer width.

**Time complexity:** O(n × w) worst-case for fixed word width w.  
**Auxiliary space:** O(1) auxiliary per value.


## Correctness, proof, and edge-case walkthrough (V28)

For a non-negative integer `x`, the operation `x & (x - 1)` clears its least significant set bit and leaves all other bits unchanged. To see why, write the binary suffix as zeros followed by a one and any trailing zeros: subtracting one changes that rightmost one to zero and turns the trailing zeros into ones; AND with the original value clears that one and retains the more significant prefix. Each loop iteration therefore removes exactly one one-bit. When the value reaches zero, all original set bits have been removed, so the number of iterations equals the population count.

A zero input performs no iterations and returns zero. The input domain is non-negative and less than `2^63`; use an unsigned or sufficiently wide type that can represent all allowed values. Signed right shifts and fixed-width signed bit tricks are unnecessary here. For a built-in population-count operation, verify that it accepts the full specified width and unsigned domain.

**Trace.** `15` is binary `1111`: repeated clearing yields `1110`, `1100`, `1000`, then `0000`, for four iterations. `8` has one set bit and takes one iteration.

**Boundary review.** Include zero, a power of two, one less than a power of two, the largest permitted value, and repeated equal inputs. Check the output order corresponds one-to-one with input order.

**Complexity.** Each value takes one iteration per set bit, at most 63 for the stated range. For `n` values, time is `O(n·w)` with `w=63` and auxiliary space is `O(1)` beyond the output.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
