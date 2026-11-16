<!-- status: DRAFT | machine_io_candidate: true | topic: binary-search | difficulty: ADVANCED -->

# Search a rotated sorted array

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Search for a target in an ascending array rotated at an unknown pivot. Values are distinct.

## Constraints

All values are distinct; return the target index or -1.

## Example description

Input [4, 5, 6, 7, 0, 1, 2], target 0 returns 4.


## Input format

Read n target followed by n distinct integers representing an ascending array rotated zero or more positions.

## Output format

Print the zero-based index of target, or -1.

## Sample input

```text
7 0
4 5 6 7 0 1 2
```

## Expected sample output

```text
4
```


## Correctness, proof, and edge-case walkthrough (V28)

With distinct values, at least one side of the current inclusive interval is sorted. Let `mid` be the midpoint. If `a[lo] <= a[mid]`, the left half is sorted. The target belongs to that half exactly when `a[lo] <= target < a[mid]`; otherwise it must be in the other half. If the left half is not sorted, the right half must be sorted, and the target belongs there exactly when `a[mid] < target <= a[hi]`. Retaining only the half whose value range can contain the target preserves the invariant that any answer remains in the current interval. If the midpoint equals the target, return it; if the interval becomes empty, return `-1`.

The distinct-values precondition is what makes the sorted-half test decisive. With duplicates, values at both endpoints and the midpoint can be equal, and neither half may be identifiable from these comparisons; this exercise does not promise logarithmic behavior for that different problem. Use a safe midpoint expression to avoid integer overflow.

**Boundary review.** Test an unrotated array, a rotation by one position, rotation by `n-1`, one element, empty input if admitted by the parser, target at both ends, target absent between values, and rotation pivot adjacent to the midpoint. Confirm indexes are positions in the rotated input, not in the original sorted order.

**Complexity.** Each iteration discards at least half the remaining candidates under the distinct-key guarantee, yielding `O(log n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. At least one half around the midpoint is sorted.
2. Determine whether the target is in that sorted half before discarding the other half.

## Guided solution (DRAFT)

Each iteration eliminates half the search interval, so time is O(log n) and auxiliary space is O(1).
