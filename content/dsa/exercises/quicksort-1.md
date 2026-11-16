<!-- status: DRAFT | topic: quicksort | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Partition around a pivot

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Rearrange an array around the final pivot value using the last element as pivot. Return the pivot's final index. Values smaller than pivot must be on the left; values greater than or equal to pivot may be on the right.

## Input format

First line n; second line n integers.

## Output format

Print the final partitioned array and the pivot index.

## Constraints

0 ≤ n ≤ 2×10^5.

## Sample input

```text
5
7 2 9 4 3
```

## Expected sample output

```text
2 3 9 4 7
1

```

## Hints

1. Keep a boundary between values known to be smaller and values not yet classified.
2. The exact resulting order within a partition need not be sorted.

## Guided solution (DRAFT)

Use a Lomuto-style partition with pivot=array[r]. Maintain i as the boundary of values strictly smaller than pivot. For each j in [l,r), if array[j] < pivot, increment i and swap. Finally swap pivot into i+1 and return that index. This defines one partition scheme; other correct partition schemes may produce a different valid arrangement.

**Time complexity:** O(n).  
**Auxiliary space:** O(1) auxiliary.


## Correctness, proof, and edge-case walkthrough (V30)

Use the last element as pivot and maintain a boundary `i` such that every element in the processed region before or at `i` is strictly smaller than the pivot. Scan `j` from the left endpoint up to (but not including) the pivot. When `a[j] < pivot`, increment `i` and swap `a[i]` with `a[j]`; this extends the smaller-than region by one without moving the pivot. When the scan ends, swap the pivot into `i+1`. Every value before its final index is now smaller than the pivot, and every value after it is greater than or equal to the pivot. Return `i+1`.

This partition operation does not sort either side, and several valid output arrays may satisfy the same partition contract. A verifier should check the pivot index is in range, the value there equals the original last value, all values left are strictly smaller, and all values right are greater than or equal. Duplicate values equal to the pivot belong on the right under this exact strict comparison. For `n=0`, there is no final pivot; the parser/problem contract must define an empty-case response or reject the input rather than accessing `a[-1]`.

**Boundary review.** Test one element, already partitioned values, reverse order, all values smaller, all values equal to pivot, many duplicates, negative values, and pivot minimum/maximum. Verify the array is a permutation of the input.

**Complexity.** One scan of `n-1` values gives `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
