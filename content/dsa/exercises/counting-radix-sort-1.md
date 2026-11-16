<!-- status: DRAFT | topic: counting-radix-sort | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Stable counting sort

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Sort non-negative integer values in ascending order using counting sort. The value range is known and small.

## Input format

First line n k; second line contains n values in [0,k].

## Output format

Print the sorted values on one line.

## Constraints

0 ≤ n ≤ 2×10^5; 0 ≤ k ≤ 10^5.

## Sample input

```text
6 5
4 2 2 0 5 1
```

## Expected sample output

```text
0 1 2 2 4 5

```

## Hints

1. Count each key before producing output.
2. For stable record sorting, use cumulative counts and place items from right to left.

## Guided solution (DRAFT)

For scalar output, prefix-summing the counts and emitting each key by its frequency is sufficient. If records carry payloads and stability matters, compute cumulative positions and traverse the input backwards when placing into an output array. State which variant is implemented.

**Time complexity:** O(n + k).  
**Auxiliary space:** O(k) for frequency-only output; O(n + k) for stable record output.


## Correctness, proof, and edge-case walkthrough (V28)

Count how many times each key in `[0,k]` occurs. Emitting each key in increasing order exactly its recorded frequency yields the sorted multiset: every input value contributes once to exactly one counter, and no counter emits a value that was not present. For the scalar output contract, this frequency-only method is sufficient; there are no associated records whose relative order needs to be preserved. The title's use of “stable” refers to the general counting-sort technique for records. A stable record implementation computes cumulative end positions, traverses the input from right to left, places each record at its final position, and decrements the position. That reverse traversal preserves the order of equal-key records.

Keep the distinction explicit in an implementation: sorting just integer values by frequency does not demonstrate record stability. The key range is bounded, so allocate `k+1` counters and check every value lies within the declared range. The empty array is valid under `n=0` and should produce an empty output line. Avoid allocating by `max(value)` without guarding the `k=0` case.

**Boundary review.** Test no values, only zero, all values equal, keys `0` and `k`, repeated keys, and `k` much larger than `n`. Verify output contains exactly `n` values and is non-decreasing.

**Complexity.** Counting and emitting take `O(n+k)` time with `O(k)` counters. If stable records are materialized, the output buffer adds `O(n)` storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
