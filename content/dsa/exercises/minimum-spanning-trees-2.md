<!-- status: DRAFT | topic: minimum-spanning-trees | difficulty: ADVANCED | machine_io_candidate: true -->

# Check the distinct-edge-weight condition for MST uniqueness

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

For a connected undirected graph, determine whether every edge has a distinct weight. Pairwise-distinct edge weights are a sufficient condition for the minimum spanning tree (MST) to be unique. Repeated weights do not prove that the MST is non-unique; this exercise reports only whether the sufficient condition holds.

## Input format

First line n m; next m lines contain u v w.

## Output format

Print DISTINCT_WEIGHTS or REPEATED_WEIGHTS.

## Constraints

1 ≤ n ≤ 2×10^5; 0 ≤ m ≤ 3×10^5.

## Sample input

```text
3 3
0 1 1
1 2 2
0 2 3
```

## Expected sample output

```text
DISTINCT_WEIGHTS

```

## Hints

1. Sort the edge weights and detect adjacent duplicates.
2. Distinct weights are sufficient for uniqueness, but repeated weights do not prove that multiple MSTs exist.

## Guided solution (DRAFT)

Sort the weights and scan adjacent entries for equality. The output deliberately reports only the sufficient distinct-weight condition, not actual MST uniqueness. A graph may still have a unique MST when some non-critical edges share a weight. The graph connectedness assumption is part of the prompt.

**Time complexity:** O(E log E).  
**Auxiliary space:** O(E) if weights are copied for sorting.


## Correctness, proof, and edge-case walkthrough (V29)

The required output describes only whether all edge weights are pairwise distinct. Copy the `m` weights, sort them in non-decreasing order, and scan adjacent pairs. If any adjacent values are equal, at least one weight is repeated and the output is `REPEATED_WEIGHTS`; if no adjacent pair is equal, every weight occurs once and the output is `DISTINCT_WEIGHTS`. Sorting makes every duplicate pair adjacent, so the scan is both necessary and sufficient for this specific predicate.

Do not report that repeated weights prove an MST is non-unique. They do not: repeated edges that never compete across a relevant cut can still leave a unique MST. Conversely, pairwise-distinct weights are sufficient for MST uniqueness under the connected undirected graph assumption. The exercise intentionally asks only for the distinct-weight condition. The empty edge set is vacuously pairwise distinct and should return `DISTINCT_WEIGHTS` when `m=0` is accepted. Preserve signed weight comparisons if the input domain includes negative values; the stated constraint does not specify a non-negative-only range.

**Boundary review.** Test zero edges, one edge, all unique weights, two repeated equal weights, multiple duplicate groups, repeated weights on unrelated edges, negative values if permitted by the parser, and maximum `m`. Confirm output has exactly one of the two specified tokens.

**Complexity.** Sorting the `m` weights takes `O(E log E)` time and `O(E)` storage for a copied array; an in-place sort uses only its implementation-dependent sorting workspace.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
