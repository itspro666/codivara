<!-- status: DRAFT | machine_io_candidate: true | topic: recursion | difficulty: INTERMEDIATE -->

# Generate all subsets

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Generate every subset of a list of n distinct values. The order of subsets does not matter.

## Constraints

n is small enough for exponential output.

## Example description

Input [1, 2] produces [], [1], [2], [1, 2].


## Input format

Read n followed by n distinct integers in input order. n is small enough for 2^n output lines.

## Output format

Print all subsets in increasing bitmask order, using input order within each subset. Print - for the empty subset; otherwise print members separated by spaces.

## Sample input

```text
2
1 2
```

## Expected sample output

```text
-
1
2
1 2
```


## Correctness, proof, and edge-case walkthrough (V30)

Process the `n` input positions in a fixed order and make one binary decision at each position: exclude the value or include it in the current path. After the final position, emit the path. Every subset has exactly one decision vector of length `n`, so every subset is generated. Two different decision vectors differ at some position and therefore represent different subsets because all input values are distinct. The number of complete decision vectors is `2^n`, including the all-exclude vector that emits `-` for the empty subset.

The required order is increasing bitmask order, where input position `i` corresponds to bit `i`. A recursive include/exclude traversal should not assume its natural DFS order matches that bitmask order; either enumerate masks from zero upward or map recursion decisions to the specified bit order and prove the traversal order. Emit members in original input order by scanning bit positions from low to high. Because the output is exponential, enforce the small-`n` constraint and use a sufficiently wide integer for the mask; shifting by the type width is undefined or invalid in several languages.

**Boundary review.** Test `n=0` (one `-` line), `n=1`, negative and zero elements, a list with distinct values, and the largest permitted `n`. Confirm exactly `2^n` lines and the first/last masks are empty/full.

**Complexity.** There are `2^n` subsets and up to `n` values emitted per subset, so total output time is `O(n·2^n)` and recursion/path state is `O(n)`, excluding output storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. At each index, branch into include and exclude choices.
2. A complete path through n decisions identifies one subset.

## Guided solution (DRAFT)

There are 2^n subsets, so output size and time are at least O(2^n). Recursive depth is O(n).
