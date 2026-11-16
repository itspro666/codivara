<!-- status: DRAFT | topic: merge-sort | difficulty: BEGINNER | machine_io_candidate: true -->

# Merge two sorted arrays

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given two non-decreasing arrays, produce one non-decreasing array containing all values from both.

## Input format

First line n m; next line n values; next line m values.

## Output format

Print the merged values on one line.

## Constraints

0 ≤ n,m ≤ 2×10^5.

## Sample input

```text
3 4
1 4 7
2 3 6 8
```

## Expected sample output

```text
1 2 3 4 6 7 8

```

## Hints

1. Maintain one pointer in each array.
2. Take the smaller front value, then append the unconsumed suffix.

## Guided solution (DRAFT)

Use two indices. While both arrays have remaining elements, append the smaller current value and advance its index. Append any remaining suffix. Choosing from the left array first on equality preserves the left-before-right tie order if stability is relevant.

**Time complexity:** O(n + m).  
**Auxiliary space:** O(n + m) for output; O(1) auxiliary beyond the output.


## Correctness, proof, and edge-case walkthrough (V29)

Maintain two indices pointing to the smallest unconsumed value in each sorted input. At every step, append the smaller front value (choose the left input on equality if stable source ordering is required) and advance only that input's index. The selected value is the smallest among all unconsumed values because each remaining suffix is itself sorted; therefore the output prefix remains sorted and no smaller unconsumed value is skipped. Once one input is exhausted, the other suffix can be appended unchanged. Every input index advances exactly once, so every occurrence—including duplicates—is preserved.

Do not advance both indices on equality: that would drop one occurrence. The arrays may individually be empty, and the case where both are empty must still print a valid empty output line. The method assumes non-decreasing input; it is not a replacement for sorting arbitrary arrays. If an output delimiter is required, avoid leading/trailing spaces and ensure newline behavior matches the judge's whitespace-tolerant contract.

**Boundary review.** Check both arrays empty, either side empty, one element on each side, disjoint value ranges, identical arrays, duplicate runs spanning both inputs, negative values, and maximum combined length. Confirm the output length is exactly `n+m`.

**Complexity.** Each element is copied once, giving `O(n+m)` time and `O(n+m)` output storage; the merge pointers require `O(1)` extra working space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
