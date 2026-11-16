<!-- status: DRAFT | topic: graph-representations | difficulty: BEGINNER | machine_io_candidate: true -->

# Build adjacency lists

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a directed graph, output each vertex's outgoing neighbors in ascending order.

## Input format

First line n m; next m lines are directed edges u v. Vertices are 0-indexed.

## Output format

Print one line per vertex: u followed by its sorted neighbors (or '-' when none).

## Constraints

1 ≤ n ≤ 10^5; 0 ≤ m ≤ 2×10^5.

## Sample input

```text
4 4
0 2
0 1
2 3
1 3
```

## Expected sample output

```text
0: 1 2
1: 3
2: 3
3: -

```

## Hints

1. Store outgoing neighbors only for a directed graph.
2. Sort each adjacency list before printing.

## Guided solution (DRAFT)

Create one list per vertex, append v to adjacency[u] for every directed edge u→v, then sort each list. Do not insert the reverse edge unless the input graph is undirected. Decide how duplicate edges are represented; this task preserves them if present.

**Time complexity:** O(V + E + Σ deg(v)log deg(v)).  
**Auxiliary space:** O(V + E).


## Correctness, proof, and edge-case walkthrough (V29)

Create exactly `n` adjacency lists, one for each vertex. For every directed input edge `u → v`, append `v` to the list for `u` and do not append `u` to the list for `v`; direction is part of the graph. Sorting each list after input guarantees the output order is ascending without changing which edges are represented. The outer output loop must visit all vertices from `0` through `n-1`, including vertices with no outgoing edges, and print `-` for an empty list. This makes the output deterministic even when the input edges arrive in arbitrary order.

The stated duplicate policy preserves repeated edge records. Therefore do not silently convert each adjacency list to a set: two identical input edges must appear twice in the output. A self-loop appears in its own vertex list. Validate both endpoints before indexing; malformed endpoints should be rejected rather than ignored or used to corrupt another row. If the graph were undirected, each logical edge would be inserted twice, but that is a different contract.

**Boundary review.** Test `m=0`, one isolated vertex, all vertices isolated, a self-loop, parallel edges, edges in descending input order, a vertex with many outgoing neighbors, and the maximum vertex label `n-1`. Confirm there is exactly one output line for every vertex.

**Complexity.** Building the lists is `O(V+E)`. Sorting costs `Σ O(deg(v) log deg(v))`; storage is `O(V+E)`, including empty vertex lists and all preserved edge entries.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
