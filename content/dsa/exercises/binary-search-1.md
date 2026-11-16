<!-- status: DRAFT | machine_io_candidate: true | topic: binary-search | difficulty: BEGINNER -->

# First occurrence

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return the first index of a target in a sorted array with duplicates, or -1 if absent.

## Constraints

The array is sorted in non-decreasing order.

## Example description

Input [1, 2, 2, 2, 5], target 2 returns 1.


## Input format

Read n target followed by n non-decreasing integers. Indices are zero-based.

## Output format

Print the first index containing target, or -1.

## Sample input

```text
7 2
1 2 2 2 4 5 8
```

## Expected sample output

```text
1
```


## Correctness, proof, and edge-case walkthrough (V27)

Use a half-open search interval `[lo, hi)`, initially `[0, n)`. The invariant is that if the target occurs at an index not yet ruled out, its first occurrence lies in `[lo, hi)`. At each step choose `mid = lo + (hi - lo) // 2`. If `a[mid] < target`, every position at or before `mid` is too small, so set `lo = mid + 1`. Otherwise set `hi = mid`; this preserves `mid` as a possible first occurrence and discards only later positions. The interval strictly shrinks. On termination `lo == hi`; that position is the lower bound. Return it only if it is inside the array and equals the target, otherwise return `-1`.

This lower-bound formulation, unlike an ordinary search that returns immediately on equality, consistently finds the earliest index when duplicates exist. Computing the midpoint as `lo + (hi-lo)//2` also avoids overflow in languages with bounded integer types.

**Trace.** For `[1, 2, 2, 2, 5]` and target `2`, the search continues left after seeing `2` and returns index `1`, not an arbitrary matching index.

**Boundary review.** Include an empty array, a single matching/non-matching value, target smaller than all values, target greater than all values, duplicates spanning the midpoint, and the first/last positions. The sorted non-decreasing precondition must be enforced by the problem statement.

**Complexity.** The remaining interval is halved each iteration: `O(log n)` time and `O(1)` auxiliary space for the iterative version.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use a half-open interval [low, high).
2. When a midpoint is at least the target, keep searching to its left.

## Guided solution (DRAFT)

Lower-bound search uses O(log n) time and O(1) auxiliary space.
