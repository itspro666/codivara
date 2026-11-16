<!-- status: DRAFT | topic: backtracking | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Generate unique subsets

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a list of integers that may contain duplicates, return every distinct subset exactly once. Each distinct subset must appear exactly once. Sort the values inside every subset in non-decreasing order, then print subset lines in lexicographic order by their value sequences. Print a single hyphen (`-`) for the empty subset. This canonical output order makes automated comparison deterministic.

## Input format

One line containing n followed by n integers.

## Output format

Print each unique subset on its own line. Sort the values within each subset and order lines lexicographically by their value sequences. Print `-` for the empty subset.

## Constraints

0 ≤ n ≤ 12; values may repeat and may be negative.

## Sample input

```text
4
1 2 2 3
```

## Expected sample output

```text
-
1
1 2
1 2 2
1 2 2 3
1 2 3
1 3
2
2 2
2 2 3
2 3
3
```

## Hints

1. Sort the input first.
2. At one recursion depth, skip a value equal to the previous candidate after the first use.

## Guided solution (DRAFT)

Sort the input, compress equal values into value/count pairs, and recurse over how many copies of each distinct value (from zero through its frequency) to include. This generates every multiset subset once. Emit the empty selection as `-`; because choices are made in ascending value order, the output is deterministic. Alternatively, generate all subsets into a set, canonicalize them, and sort before printing, but that uses additional output-sized memory. Keep the path state local or backtrack every append. For n ≤ 12, exponential output is expected.

**Time complexity:** O(2^n × n) including output construction in the worst case.  
**Auxiliary space:** O(n) recursion and path state, excluding output.


## Correctness, proof, and edge-case walkthrough (V28)

Sorting the input lets equal values be handled as one decision group. Compress the sorted values into pairs `(value, frequency)`. At each distinct value, choose a multiplicity from zero through its frequency, append that many copies to the current path, recurse to the next distinct value, and then remove those copies before exploring the next choice. Every subset corresponds to exactly one multiplicity choice for each distinct value, so no subset is omitted. Two different choice vectors cannot produce the same value sequence because the count of at least one distinct value differs; therefore no output is duplicated. The empty choice vector produces the required `-` line.

Because values are selected in ascending order and copies of each value are appended together, each path is internally non-decreasing. The problem additionally requires the subset lines themselves to be lexicographically ordered. A traversal order over multiplicity counts must be proved to match that exact comparator; the safest implementation is to collect canonical sequences and sort them with the specified lexicographic ordering before printing. Do not assume DFS order is automatically identical to the required output ordering.

**Boundary review.** For `n=0`, emit only `-`. For all-equal input of length `n`, emit exactly `n+1` subsets. For all-distinct input, there are `2^n` subsets. Include negative values and a duplicate group at the beginning and end. Be careful that an empty subset sorts before every non-empty sequence under the stated convention.

**Complexity.** There can be `2^n` distinct subsets in the worst case and each output line may contain `O(n)` values, so worst-case time including output construction is `O(n·2^n)`; working recursion/path state is `O(n)`, excluding stored output.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
