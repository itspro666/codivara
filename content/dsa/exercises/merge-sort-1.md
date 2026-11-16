<!-- status: DRAFT | topic: merge-sort | difficulty: ADVANCED | machine_io_candidate: true -->

# Count inversions

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Count pairs (i,j) such that i<j and a[i]>a[j]. Use a merge-sort-based algorithm.

## Input format

First line n; second line contains n integers.

## Output format

Print the inversion count.

## Constraints

0 ≤ n ≤ 2×10^5; answer may exceed 32-bit integer range.

## Sample input

```text
5
2 4 1 3 5
```

## Expected sample output

```text
3

```

## Hints

1. While merging, if a right-half value is smaller than the current left value, it forms inversions with all remaining left values.
2. Use a 64-bit counter.

## Guided solution (DRAFT)

During the merge of two sorted halves, when right[j] < left[i], then every left element from i onward is greater than right[j], contributing mid-i inversions. Add that count and emit right[j]. Otherwise emit left[i]. The recursive halves count their internal inversions; the merge counts cross inversions.

**Time complexity:** O(n log n).  
**Auxiliary space:** O(n) temporary merge storage and O(log n) recursion.


## Correctness, proof, and edge-case walkthrough (V27)

The merge-sort counting proof separates inversions into three disjoint groups: pairs entirely in the left half, pairs entirely in the right half, and cross pairs with one index in each half. Recursive calls count the first two groups. During the merge, both halves are sorted. If `left[i] <= right[j]`, the left value forms no cross inversion with the current right value or any later right value, so it is safe to emit it. If `right[j] < left[i]`, sorted order means `right[j]` is smaller than every remaining left value `left[i..]`; it therefore contributes exactly `mid - i` cross inversions. Add that amount and emit the right value. Every cross inversion is counted once, when its right element is chosen before the remaining left suffix.

The strict comparison matters: equal values do not form inversions because the definition uses `>`, not `>=`. The total can be as large as `n(n-1)/2`, which exceeds a signed 32-bit integer for the stated maximum `n`; use a 64-bit accumulator. The merge buffer must be large enough for the current segment, and the merged range must be copied back before the parent merge.

**Boundary review.** Test empty and one-element arrays, sorted input (zero inversions), reverse-sorted input (maximum inversions), duplicates, negative values, and counts above `2^31-1`.

**Complexity.** The merge tree has `O(log n)` levels and each level processes `O(n)` values, giving `O(n log n)` time and `O(n)` auxiliary merge storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
