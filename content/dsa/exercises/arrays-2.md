<!-- status: DRAFT | machine_io_candidate: true | topic: arrays | difficulty: INTERMEDIATE -->

# Remove duplicates from sorted data

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Given a sorted array, compact unique values into its prefix in place and return the new logical length.

## Constraints

The input is sorted in non-decreasing order.

## Example description

Input [1, 1, 2, 2, 3] produces prefix [1, 2, 3] and length 3.


## Input format

Read n followed by n non-decreasing integers.

## Output format

Print the new logical length on the first line and the unique prefix on the second line. Print an empty second line when the length is zero.

## Sample input

```text
7
1 1 2 2 2 3 4
```

## Expected sample output

```text
4
1 2 3 4
```


## Correctness, proof, and edge-case walkthrough (V27)

Maintain a write index `w` such that `a[0..w)` contains exactly the distinct values from the scanned prefix, in their original sorted order. Start with `w = 0`. For each scanned value `x`, write it at `a[w]` only when `w == 0` or `x != a[w-1]`, then increment `w`. Because the input is sorted, any value equal to an earlier retained value must also equal the most recently retained value; comparing only with `a[w-1]` is therefore sufficient. Each write targets the current or an earlier position, so unread suffix values are not overwritten.

When scanning ends, the invariant says the prefix of length `w` is exactly the sorted unique sequence. Values after that prefix are outside the logical result and must not be printed. The output contract explicitly reports both `w` and that prefix.

**Failure cases to guard against.** Printing the original `n` elements exposes stale tail values. Comparing with the previous scanned input element rather than the last retained element can mishandle runs after a duplicate has been skipped. Treating an empty array as though it had a first value causes an out-of-range access.

**Boundary review.** Test `n=0`, `n=1`, all values equal, all values distinct, negative values, and duplicates at the beginning and end. Confirm the non-decreasing precondition; this method does not remove arbitrary duplicates from an unsorted array.

**Complexity.** The read and write indices move only forward, giving `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use a write index for the next unique value.
2. Compare each scanned value with the last retained value.

## Guided solution (DRAFT)

The scan and write pointers only move forward. Each value is processed once, giving O(n) time and O(1) extra space.
