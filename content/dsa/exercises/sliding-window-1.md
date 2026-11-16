<!-- status: DRAFT | machine_io_candidate: true | topic: sliding-window | difficulty: BEGINNER -->

# Maximum sum of k consecutive values

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return the maximum sum among all contiguous windows of exactly k elements.

## Constraints

1 <= k <= n; values may be negative.

## Example description

Input [2, 1, 5, 1, 3, 2], k=3 returns 9.


## Input format

Read n k followed by n signed 32-bit integers, where 1 <= k <= n.

## Output format

Print the maximum sum of any contiguous window of exactly k elements.

## Sample input

```text
6 3
2 -1 4 5 -3 2
```

## Expected sample output

```text
8
```


## Correctness, proof, and edge-case walkthrough (V30)

Compute the sum of the first `k` elements as the first candidate. When the window shifts one place right, its new sum equals the old sum minus the outgoing value plus the incoming value; all other elements are shared and cancel. Repeating this update visits every window of exactly `k` consecutive elements, so maintaining the largest observed sum returns the required maximum. Initialize the maximum from the first complete window rather than zero because all values may be negative.

The window width is fixed and the input guarantees `1 <= k <= n`, so at least one candidate window exists. Use a sum type wide enough for `k` signed 32-bit values; adding into a 32-bit accumulator can overflow even though every element is valid. The output is the maximum over fixed-width windows, not the maximum subarray of arbitrary length. Do not shrink or expand the window based on the sum because negative values invalidate that strategy.

**Boundary review.** Test `k=1`, `k=n`, one-element input, all-negative values, all-positive values, a maximum window in the middle, repeated equal maxima, and values near signed 32-bit limits. Confirm exactly `n-k+1` candidate windows are evaluated.

**Complexity.** The initial sum takes `O(k)` and each of the remaining `n-k` windows takes constant work: `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Compute the first window sum.
2. For each next window subtract the outgoing value and add the incoming value.

## Guided solution (DRAFT)

The initial sum plus one update per shift gives O(n) time and O(1) auxiliary space. Negative values are allowed because the window size is fixed.
