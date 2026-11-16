<!-- status: DRAFT | topic: heaps-and-priority-queues | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# K largest elements

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Return the k largest values in descending order without sorting the entire input when k is small.

## Input format

First line n k; second line contains n integers.

## Output format

Print k values in descending order.

## Constraints

1 ≤ k ≤ n ≤ 2×10^5.

## Sample input

```text
7 3
4 1 9 2 8 5 3
```

## Expected sample output

```text
9 8 5

```

## Hints

1. Maintain a min-heap containing at most k values.
2. The heap root is the smallest value among the current k largest candidates.

## Guided solution (DRAFT)

Push each input value into a min-heap and remove the root whenever the size exceeds k. At the end, the heap contains the k largest values. Extract them and reverse the order (or sort the k selected values) to print descending output. Duplicate values are retained as separate occurrences.

**Time complexity:** O(n log k + k log k).  
**Auxiliary space:** O(k).


## Correctness, proof, and edge-case walkthrough (V29)

Maintain a min-heap containing at most `k` values. After processing any prefix of the input, the heap invariant is that it contains the `k` largest values seen so far, or all values seen so far when the prefix has fewer than `k` elements. Insert the next value; if the heap grows beyond `k`, remove its minimum. That removed value is no larger than each of the retained `k` candidates, and no value discarded earlier can become one of the `k` largest after more inputs arrive: at least `k` retained values were already greater than or equal to it. By induction the invariant holds after the full scan. Sorting or extracting the final `k` retained values in descending order produces the required output.

The heap stores occurrences, not distinct keys. If the input contains repeated values, repeated copies may appear in the output when they rank among the largest occurrences. Do not use a set or a frequency map for this task. When `k=n`, every value remains and the method is equivalent to sorting the full array; when `k=1`, the heap contains the current maximum. Avoid subtraction comparators for signed integers because overflow can reverse ordering.

**Boundary review.** Test `k=1`, `k=n`, all values equal, duplicate maxima, negative-only inputs, values at signed 32-bit limits, ascending and descending streams, and `n=1`. Confirm output has exactly `k` values in non-increasing order.

**Complexity.** Each input value causes at most one heap insertion and one removal: `O(n log k)` time, plus `O(k log k)` to order the retained values for output; heap storage is `O(k)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
