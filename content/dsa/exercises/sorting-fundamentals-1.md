<!-- status: DRAFT | machine_io_candidate: true | topic: sorting-fundamentals | difficulty: BEGINNER -->

# Insertion sort a small array

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Sort an array in non-decreasing order using insertion sort. Preserve the relative order of equal values.

## Constraints

The array may contain duplicates and negative values.

## Example description

Input [5, 2, 4, 2] becomes [2, 2, 4, 5].


## Input format

Read n followed by n signed 32-bit integers.

## Output format

Print the values sorted in non-decreasing order, separated by spaces.

## Sample input

```text
6
5 2 4 6 1 3
```

## Expected sample output

```text
1 2 3 4 5 6
```


## Correctness, proof, and edge-case walkthrough (V31)

Before iteration `i`, maintain that the prefix `a[0..i)` is sorted and contains exactly the original elements from that prefix. Save `a[i]` as the key, shift each preceding value strictly greater than the key one position right, then place the key in the remaining slot. The sorted prefix grows by one and preserves its multiset, so induction proves the entire array is sorted after the final iteration. The strict `>` comparison is what makes insertion sort stable: an earlier equal value is not shifted past a later equal key, so the original relative order of equal records is preserved.

For integer-only output, stability is not visible from the values alone, but it remains part of the required algorithm property. If records are used, move the entire record while comparing only its sort key. An empty or one-element array is already sorted. A common bug is to overwrite the key while shifting without saving it first; another is to shift on `>=`, which changes stability.

**Boundary review.** Test `n=0`, `n=1`, already sorted input, reverse order, all equal values, duplicate keys with distinguishable records, negative values and maximum length. Use a permutation check as well as sortedness so lost/duplicated items are detected.

**Complexity.** Best case is `O(n)` for already sorted input; average and worst cases are `O(n²)` comparisons/moves. The algorithm sorts in place with `O(1)` auxiliary storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Treat the prefix before the current index as sorted.
2. Shift larger values right and insert the current key.

## Guided solution (DRAFT)

Insertion sort is stable and in-place. Worst and average time are O(n^2), while already sorted input takes O(n).
