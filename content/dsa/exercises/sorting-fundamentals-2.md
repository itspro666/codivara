<!-- status: DRAFT | machine_io_candidate: true | topic: sorting-fundamentals | difficulty: INTERMEDIATE -->

# Choose a stable sort

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

A report contains records with score and original arrival order. Sort by score while preserving arrival order among equal scores. Explain the algorithm property you require.

## Constraints

The sort key may contain duplicates.

## Example description

Equal-score records must retain their original relative order.


## Input format

Read n followed by n records, each containing a signed score and a one-token label. Original input order is the arrival order.

## Output format

Print labels ordered by ascending score while preserving arrival order among equal scores, one space-separated line.

## Sample input

```text
4
90 A
80 B
90 C
80 D
```

## Expected sample output

```text
B D A C
```


## Correctness, proof, and edge-case walkthrough (V31)

A stable sort preserves the original input order among records whose sort keys compare equal. A stable merge sort achieves this by selecting from the left run when the two current keys are equal. Since the left run contains records that appeared earlier in the original sequence than equal-key records in the right run, taking left first preserves their relative order at every merge. By induction over merge levels, the final sorted sequence is both ordered by score and stable. An alternative is to decorate each record with its original index and sort by `(score,index)`, which makes the tie rule explicit even when the underlying sort is unstable.

The output asks for labels only, but every label must remain attached to its score through sorting. Do not sort the scores and labels independently. The problem's labels are one token, so whitespace-containing labels are outside the parser contract. If scores can be equal, the sample order `B D A C` demonstrates stable ties: B precedes D at score 80 and A precedes C at score 90.

**Boundary review.** Test `n=0`, one record, all scores equal, all scores distinct, equal-score groups separated in input order, negative scores, and labels that repeat if the contract permits them. Verify non-decreasing scores internally and compare equal-score output order against original input positions.

**Complexity.** Stable merge sort takes `O(n log n)` time and `O(n)` auxiliary storage. Decorating with original indices gives the same asymptotic bound plus index storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Stability is a property of how equal keys are handled.
2. Merge sort is a standard stable O(n log n) comparison sort.

## Guided solution (DRAFT)

A stable algorithm such as merge sort preserves equal-key order. A library sort may also be stable, but confirm the exact language/API contract.
