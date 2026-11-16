<!-- status: DRAFT | topic: prefix-sums | difficulty: BEGINNER | machine_io_candidate: true -->

# Static range sum queries

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Answer q range-sum queries on a fixed integer array. Queries use inclusive zero-based endpoints l and r.

## Input format

First line n q; second line n integers; next q lines contain l r.

## Output format

Print the sum for each query.

## Constraints

1 ≤ n,q ≤ 2×10^5; signed 64-bit sums are sufficient.

## Sample input

```text
5 3
3 -1 4 2 5
0 2
1 3
2 4
```

## Expected sample output

```text
6
5
11

```

## Hints

1. Build prefix[0]=0 and prefix[i+1]=prefix[i]+a[i].
2. Answer inclusive [l,r] as prefix[r+1]-prefix[l].

## Guided solution (DRAFT)

Build the prefix array once. Each query is answered by subtracting the cumulative sum before l from the cumulative sum through r. Validate 0≤l≤r<n. This is appropriate for static data; updates would require a different structure.

**Time complexity:** O(n + q).  
**Auxiliary space:** O(n).


## Correctness, proof, and edge-case walkthrough (V27)

Define `prefix[0] = 0` and `prefix[i+1] = prefix[i] + a[i]`. By induction, `prefix[k]` is the sum of exactly the first `k` array elements. For an inclusive query `[l,r]`, `prefix[r+1]` contains the sum through `r`, while `prefix[l]` contains the sum strictly before `l`; subtracting cancels that shared prefix and leaves exactly `a[l] + ... + a[r]`. This also explains why the right endpoint uses `r+1` and why the query formula is not `prefix[r] - prefix[l]`.

The array is static, so preprocessing once is appropriate. If values changed between queries, the prefix array would become stale; a Fenwick tree or segment tree would be a different problem. Validate each query with `0 <= l <= r < n` before indexing. Since negative values are allowed, prefix sums are not monotonic and binary search over them is not generally valid.

**Boundary review.** Check a full-array query, a single-element query, a query starting at index zero, a query ending at `n-1`, negative and mixed values, and the smallest legal `n`. Use signed 64-bit storage for the prefix array and output as guaranteed by the stated constraints.

**Complexity.** Building the prefix array takes `O(n)` time; every query is answered with one subtraction in `O(1)`, for `O(n+q)` total time and `O(n)` additional storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
