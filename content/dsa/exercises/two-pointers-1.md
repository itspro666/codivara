<!-- status: DRAFT | machine_io_candidate: true | topic: two-pointers | difficulty: BEGINNER -->

# Pair sum in a sorted array

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Given a sorted array and a target, return whether two distinct positions sum to the target.

## Constraints

The array is sorted in non-decreasing order.

## Example description

Input [1, 2, 4, 6, 9], target 10 returns true.


## Input format

Read n target followed by n non-decreasing integers.

## Output format

Print YES if two distinct positions sum to target; otherwise print NO.

## Sample input

```text
5 9
1 2 4 6 8
```

## Expected sample output

```text
YES
```


## Correctness, proof, and edge-case walkthrough (V27)

Place `left` at the first position and `right` at the last. While `left < right`, compare the sum using a wide enough arithmetic type. If the sum is below the target, then the current left value plus every value at or before `right` is no greater than the current sum, because the array is sorted; no pair using this left position can reach the target, so increment `left`. If the sum is above the target, then the current right value plus every value at or after `left` is at least the current sum; no pair using this right position can reach the target, so decrement `right`. If equal, two distinct positions have been found.

The strict loop condition is important: one element cannot be paired with itself. Duplicate values are allowed; they do not invalidate the elimination argument. A pair of equal values can be used only if they occur at two separate indices. The output is a boolean token, not the pair itself.

**Trace.** For `[1, 2, 4, 6, 8]`, target `9`, the first sum is `9`, so the answer is `YES` immediately. For a target smaller than every possible pair, the right pointer eventually crosses the left pointer and the answer is `NO`.

**Boundary review.** Test arrays of length zero and one, two values that exactly meet the target, repeated values such as `[3,3]` with target `6`, negative values, and no-solution cases. Confirm the sorted precondition.

**Complexity.** Each iteration moves one endpoint inward, so there are at most `n-1` iterations: `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Start at both ends.
2. Move left when the sum is too small and right when it is too large.

## Guided solution (DRAFT)

The sorted order proves which endpoint can be discarded. Each pointer moves at most n times, so time is O(n) and extra space is O(1).
