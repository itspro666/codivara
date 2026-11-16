<!-- status: DRAFT | topic: quicksort | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Sort with randomized quicksort

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Sort an integer array using randomized-pivot quicksort. The output must be non-decreasing.

## Input format

First line n; second line n integers.

## Output format

Print the sorted values.

## Constraints

0 ≤ n ≤ 2×10^5; duplicate values are common.

## Sample input

```text
7
4 2 4 1 9 2 5
```

## Expected sample output

```text
1 2 2 4 4 5 9

```

## Hints

1. Randomize or shuffle before partitioning to reduce input-order dependence.
2. Use three-way partitioning when many keys equal the pivot.

## Guided solution (DRAFT)

Choose a pivot randomly and partition into less-than, equal-to, and greater-than regions. Recursively sort the less-than and greater-than regions. Three-way partitioning prevents a large block of equal keys from causing repeated unbalanced partitions. The expected bound assumes an appropriate randomized pivot process; worst-case time remains quadratic.

**Time complexity:** Expected O(n log n); worst-case O(n²).  
**Auxiliary space:** Expected O(log n) recursion; worst-case O(n) recursion.


## Correctness, proof, and edge-case walkthrough (V30)

A three-way partition divides the current interval into values less than the pivot, equal to the pivot, and greater than the pivot. After partitioning, the equal region is already in its final position relative to all values in that interval; it must not be recursively sorted again. Recursively sort only the less-than and greater-than regions. Induction on interval size establishes correctness: intervals of size zero or one are sorted, and if both outer regions are sorted, concatenating them around the equal region produces a non-decreasing interval.

Randomizing the pivot (or shuffling once before sorting) prevents an adversarial fixed input order from consistently forcing extreme pivots, but it does not remove the theoretical quadratic worst case. Three-way partitioning is particularly useful for duplicate-heavy arrays because all pivot-equal values are removed from recursion in one pass. The output contract is deterministic sorted values even though the internal pivot sequence may be random. Avoid using `rand() % n` without considering bias/quality in security-sensitive contexts; sorting does not need cryptographic randomness.

**Boundary review.** Test `n=0`, one value, all values equal, two distinct values, sorted and reverse-sorted arrays, many duplicates, negative values, and maximum input size. Check output is non-decreasing and is a permutation of all input occurrences.

**Complexity.** Expected time is `O(n log n)` with suitably randomized pivots; worst-case time is `O(n²)`. Expected recursion depth is `O(log n)`, while worst-case depth can be `O(n)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
