<!-- status: DRAFT | machine_io_candidate: true | topic: hash-tables | difficulty: BEGINNER -->

# Two Sum

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return indices of two distinct elements whose values sum to the target. Exactly one solution is guaranteed.

## Constraints

Do not reuse the same index.

## Example description

Input [2, 7, 11, 15], target 9 returns indices [0, 1].


## Input format

Read n target followed by n integers. Exactly one pair of distinct indices is guaranteed. Indices are zero-based.

## Output format

Print the two indices in ascending order.

## Sample input

```text
4 9
2 7 11 15
```

## Expected sample output

```text
0 1
```


## Correctness, proof, and edge-case walkthrough (V27)

Scan the array from left to right while maintaining a map from each value already seen to its earliest index. At index `i`, let `need = target - a[i]`. If `need` is in the map, its stored index is strictly smaller than `i`, so the two positions are distinct and their values sum to the target. Return the earlier index followed by `i`, matching the output order. If no complement is present, insert the current value and index only if it has not already been stored; preserving the earliest index makes the result deterministic when repeated values occur.

The guarantee that exactly one solution exists means a pair is always found; the implementation should still avoid using the current element to satisfy its own complement. Therefore lookup must occur before insertion. For a pair consisting of two equal values, the first occurrence is stored and the second occurrence finds it. Use a sufficiently wide intermediate type for `target - value` if the input range permits subtraction overflow.

**Boundary review.** Include negative numbers, zero, repeated values, a solution using equal-valued distinct positions, a solution at the first and last indices, and values near the integer limits. Confirm that returned indices are zero-based and ascending.

**Complexity.** Expected map lookup and insertion are `O(1)` each, so expected time is `O(n)` with `O(n)` auxiliary map storage; hash-table worst-case lookup is not a strict constant-time guarantee.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Scan once from left to right.
2. Look up target - value before inserting the current value and index.

## Guided solution (DRAFT)

Expected O(n) time and O(n) extra space using a hash map. The order of lookup and insert prevents reusing the same element.
