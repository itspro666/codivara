<!-- status: DRAFT | machine_io_candidate: true | topic: two-pointers | difficulty: INTERMEDIATE -->

# Remove a target in place

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Move all values not equal to target to the front of an array and return the retained length. Order may be preserved.

## Constraints

The input may contain duplicates and any integer target.

## Example description

Input [3, 2, 2, 3], target 3 returns length 2 with prefix [2, 2].


## Input format

Read n target followed by n integers.

## Output format

Move values not equal to target to the front while preserving their relative order. Print the retained length on the first line and the retained prefix on the second line.

## Sample input

```text
7 3
3 2 2 3 4 3 5
```

## Expected sample output

```text
4
2 2 4 5
```


## Correctness, proof, and edge-case walkthrough (V31)

Maintain a write index `w` equal to the number of retained values from the input prefix processed so far. Scan each input element once. If it differs from the target, write it to position `w` and increment `w`; otherwise leave the write index unchanged. The invariant states that `a[0..w)` contains exactly the non-target values from the scanned prefix, in their original order. Since `w` never exceeds the current read index, writing cannot overwrite an unread future element. After the scan, the prefix of length `w` is exactly the stable filtered array; values after it are unspecified and must not be printed.

Do not use swap-with-end removal because that changes relative order. The target is any integer, so comparisons must use the full input type and should not rely on a sentinel value. For `n=0`, the retained length is zero and the retained prefix is empty. Duplicate non-target values are retained as separate occurrences.

**Boundary review.** Test empty input, all values equal to target, no values equal to target, target absent, target at the beginning/end, alternating retained/discarded values, negative values, and repeated values. Verify the retained prefix is stable and contains no target.

**Complexity.** One read pass performs at most one write per retained item: `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use a read pointer to inspect each element.
2. Use a write pointer to place retained values.

## Guided solution (DRAFT)

The read and write pointers progress monotonically. The algorithm is O(n) time and O(1) extra space.
