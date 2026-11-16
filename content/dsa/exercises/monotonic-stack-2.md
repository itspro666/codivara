<!-- status: DRAFT | topic: monotonic-stack | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Sliding window maximum

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

For every contiguous window of width k, output its maximum value.

## Input format

First line n k; second line contains n integers.

## Output format

Print n-k+1 maxima.

## Constraints

1 ≤ k ≤ n ≤ 2×10^5.

## Sample input

```text
8 3
1 3 -1 -3 5 3 6 7
```

## Expected sample output

```text
3 3 5 5 6 7

```

## Hints

1. Use a deque of indices with values in decreasing order.
2. Remove expired indices from the front and dominated values from the back.

## Guided solution (DRAFT)

For each index i, remove front indices smaller than i-k+1. While the deque is non-empty and a[i] is at least the value at its back, remove the back because it cannot be a future maximum. Push i. Once i≥k-1, the front index identifies the window maximum. Decide equality handling according to whether older equal maxima should be retained.

**Time complexity:** O(n).  
**Auxiliary space:** O(k).


## Correctness, proof, and edge-case walkthrough (V30)

Maintain a deque of indices whose values are in non-increasing order from front to back. Before inserting index `i`, remove front indices smaller than `i-k+1`; they lie outside the current window and cannot contribute to any later window. Remove indices from the back while their values are less than or equal to the new value. Each removed index is dominated by the new one: the new value is at least as large and its index is later, so it remains inside every future window at least as long. The front is therefore the maximum-valued index among the current window. Once `i >= k-1`, emit that value.

Using `<=` when removing from the back keeps the newest copy of an equal maximum; using `<` keeps older equal values. Either policy yields the same maximum values, but the index invariant and expiry behavior should be consistent. Store indices, not just values, because only indices reveal when an element leaves the window. Each index enters and leaves the deque at most once, so the nested loops are amortized linear.

**Boundary review.** Test `k=1` (the input itself), `k=n` (one maximum), strictly increasing and decreasing arrays, all-equal values, duplicate maxima at a window boundary, negative-only input, and the maximum permitted `n`. Output exactly `n-k+1` values.

**Complexity.** Each element is enqueued once and removed at most once, giving `O(n)` time and `O(k)` deque space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
