<!-- status: DRAFT | topic: frequency-counting | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Top-k frequent values

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Return the k values with the greatest frequency. Break ties by smaller numeric value.

## Input format

First line n k; second line contains n integers.

## Output format

Print k values in ranking order, most frequent first and then ascending value for ties.

## Constraints

1 ≤ n ≤ 2×10^5; 1 ≤ k ≤ number of distinct values.

## Sample input

```text
8 3
4 4 1 2 2 2 1 4
```

## Expected sample output

```text
2 4 1

```

## Hints

1. Build a frequency map.
2. Use a bounded heap or sort the distinct (frequency,value) pairs with the required tie order.

## Guided solution (DRAFT)

Count each value. Sort distinct keys by descending frequency and ascending value, then take the first k. Sorting u distinct values is O(u log u); a size-k heap can be preferable when k is much smaller than u. The tie-breaker must be encoded explicitly.

**Time complexity:** O(n + u log u) with sorting; O(n + u log k) with a bounded heap.  
**Auxiliary space:** O(u + k).


## Correctness, proof, and edge-case walkthrough (V29)

Count each distinct value exactly once in a frequency map. Define the ranking key as `(-frequency, value)`: sorting this key ascending orders larger frequencies first and, among equal frequencies, smaller numeric values first. Taking the first `k` distinct entries therefore produces exactly the required ranking. The tie-break must be based on numeric value, not on the order in which a hash map happens to enumerate keys. A bounded min-heap can reduce the selection cost when `k` is much smaller than the number of distinct values, but its root ordering must represent the worst retained candidate so that a better value can replace it.

The contract permits repeated inputs and requires the selected values themselves to be unique because ranking is over distinct values. `k` is guaranteed not to exceed the number of distinct values, but the parser should still reject invalid values rather than indexing past the candidate list. Frequency counters must hold up to `n`, and the comparator must avoid subtraction-based comparisons that can overflow for extreme signed integers.

**Boundary review.** Check `k=1`, `k` equal to the distinct count, all values equal, all values unique, a tie at the cutoff, negative values, zero, and a high-frequency value that appears late in the input. Verify ties use ascending numeric value regardless of insertion order.

**Complexity.** Counting is expected `O(n)`. Sorting `u` distinct values costs `O(u log u)` time and `O(u)` storage; a carefully ordered size-`k` heap costs `O(u log k)` selection time, plus `O(k log k)` to emit descending rank order.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
