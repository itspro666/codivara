<!-- status: DRAFT | topic: greedy | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Maximum non-overlapping intervals

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Select the maximum number of pairwise non-overlapping intervals. An interval ending at t is compatible with one starting at t.

## Input format

First line n; next n lines contain start finish.

## Output format

Print the maximum number that can be selected.

## Constraints

0 ≤ n ≤ 2×10^5; start < finish.

## Sample input

```text
4
1 4
3 5
5 7
6 9
```

## Expected sample output

```text
2

```

## Hints

1. Sort by finishing time.
2. Take an interval only when its start is at least the finish of the last selected interval.

## Guided solution (DRAFT)

Sort intervals by ascending finish time, then repeatedly take the earliest-finishing interval that is compatible with the last selection. The exchange argument says an optimal solution can be transformed to use the earliest-finishing compatible interval without reducing the number of selected intervals. This proof is for the unweighted maximum-cardinality problem.

**Time complexity:** O(n log n).  
**Auxiliary space:** O(n) if intervals are copied for sorting; O(1) additional state after in-place sorting.


## Correctness, proof, and edge-case walkthrough (V27)

Sort intervals by non-decreasing finish time (use start time as a deterministic tie-breaker if desired). Select the first interval, then select each subsequent interval whose start is at least the finish of the last selected interval. The compatibility rule in this problem permits touching endpoints: an interval starting exactly when the previous one finishes is compatible.

**Exchange argument.** Let `g` be an earliest-finishing interval and let an optimal maximum-cardinality solution begin with interval `o`. Since `finish(g) <= finish(o)`, replacing `o` with `g` cannot make any later interval in that optimal solution incompatible: every later selected interval starts at or after `finish(o)`, which is at or after `finish(g)`. Thus there exists an optimal solution containing the greedy first choice. Apply the same argument to the remaining intervals after the chosen finish time; by induction, the entire greedy schedule is optimal. This proof relies on maximizing the number of unweighted intervals, not total profit or weighted value.

**Boundary review.** Empty input selects zero intervals; one interval selects one; intervals that touch at endpoints may both be selected; nested intervals should not be double-counted; same-finish intervals need only one choice when they overlap; and zero or negative start times are valid if permitted by constraints. Treat each interval as the stated half-open scheduling convention `[start, finish)` implied by endpoint compatibility.

**Complexity.** Sorting dominates at `O(n log n)`; the greedy scan is `O(n)`. Storage is `O(n)` when a separate sorted copy is used.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
