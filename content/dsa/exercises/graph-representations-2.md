<!-- status: DRAFT | topic: graph-representations | difficulty: BEGINNER | machine_io_candidate: true -->

# Compare list and matrix storage

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

For a graph with n vertices and m edges, compute the number of adjacency entries stored by an undirected adjacency list when each logical edge is represented in both endpoint lists, and the number of cells in an adjacency matrix.

## Input format

One line: n m.

## Output format

Print adjacency-list entries and matrix cells on separate lines.

## Constraints

1 ≤ n ≤ 10^9; 0 ≤ m ≤ n(n-1)/2; use 64-bit arithmetic.

## Sample input

```text
5 4
```

## Expected sample output

```text
8
25

```

## Hints

1. Each undirected edge contributes two adjacency entries.
2. An n×n matrix contains n squared cells.

## Guided solution (DRAFT)

The list-entry count is 2m under the stated representation, while matrix cell count is n². Use a 64-bit integer to avoid overflow for large n. The exercise compares representation size; it does not claim every matrix cell stores a distinct edge.

**Time complexity:** O(1).  
**Auxiliary space:** O(1).


## Correctness, proof, and edge-case walkthrough (V27)

The exercise compares two explicit storage conventions rather than constructing a graph. Under the stated undirected adjacency-list convention, each logical edge `(u,v)` is recorded once in `u`'s list and once in `v`'s list; summing list lengths therefore gives `2m`. An adjacency matrix allocates one cell for every ordered pair of vertices, including diagonal positions, so it has `n × n = n²` cells. These are counts of allocated entries/cells, not counts of non-zero values: isolated vertices still contribute rows and columns to the matrix.

The formula depends on the representation definition. A directed adjacency list would store one entry per edge, and a triangular matrix could use a different number of cells; neither convention is used here. For a simple undirected graph, self-loops and duplicate logical edges are outside the usual constraints; if those were permitted, the statement would need to say whether a self-loop contributes one or two list entries. Keep the formula tied to the explicit convention rather than guessing from an implementation.

**Boundary review.** Test `m=0` (zero list entries), one edge (two entries), `n=1,m=0`, sparse and dense legal graph sizes, and large `n`. Compute `n*n` using a 64-bit type after promoting `n`; multiplying in 32-bit and widening afterward is too late to prevent overflow.

**Complexity.** Both counts are closed-form arithmetic expressions, so time and auxiliary space are `O(1)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
