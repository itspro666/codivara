<!-- status: DRAFT | topic: linear-search | difficulty: BEGINNER | machine_io_candidate: true -->

# Find first and last occurrence

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given an unsorted array and a target, return the first and last indices where it appears, or -1 -1 if absent.

## Input format

First line n target; second line contains n integers.

## Output format

Print firstIndex lastIndex.

## Constraints

0 ≤ n ≤ 10^6.

## Sample input

```text
7 2
4 2 7 2 2 9 1
```

## Expected sample output

```text
1 4

```

## Hints

1. A single pass can update both boundaries.
2. Do not stop after the first match when the last index is required.

## Guided solution (DRAFT)

Scan the array once. On a matching value, set first only if it is still -1 and always update last. The first index is never overwritten; the last index ends as the final matching position. No sorting or extra collection is needed.

**Time complexity:** O(n).  
**Auxiliary space:** O(1).


## Correctness, proof, and edge-case walkthrough (V27)

Initialize `first = -1` and `last = -1`, then scan indices in increasing order. When `a[i] == target`, set `first = i` only while it is still `-1`, and always assign `last = i`. After processing the first `i` elements, `first` is the smallest matching index seen so far and `last` is the largest matching index seen so far; if no match has appeared, both remain `-1`. The assignments preserve this invariant. After the complete scan, the two values are exactly the first and last occurrences in the full array.

Do not stop after finding the first match: the final index is still unknown. Do not overwrite `first` on later matches. Sorting would destroy original indices and is unnecessary. Because the scan is ordered, the algorithm does not need to retain every matching index.

**Trace.** In `[4, 2, 7, 2, 2, 9, 1]`, target `2` first sets both values to `1`; later matches leave `first` at `1` and move `last` to `4`.

**Boundary review.** Test `n=0`, a one-element match and miss, no matches, one match, all elements matching, and matches at both ends. Indices are zero-based, and the not-found representation is the pair `-1 -1`.

**Complexity.** Exactly `n` values are inspected, so time is `O(n)` and auxiliary space is `O(1)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
