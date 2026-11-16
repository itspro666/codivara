<!-- status: DRAFT | topic: topological-sort | difficulty: ADVANCED | machine_io_candidate: true -->

# Lexicographically smallest topological order

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Return the lexicographically smallest topological ordering of a DAG. If the graph has a cycle, print CYCLE.

## Input format

First line n m; next m lines contain directed edges u v.

## Output format

Print the ordering on one line, or CYCLE.

## Constraints

1 ≤ n ≤ 2×10^5; 0 ≤ m ≤ 3×10^5.

## Sample input

```text
4 3
0 2
1 2
2 3
```

## Expected sample output

```text
0 1 2 3

```

## Hints

1. Use a min-heap instead of a FIFO queue for currently available vertices.
2. Still verify that exactly n vertices were emitted.

## Guided solution (DRAFT)

Compute indegrees and push all zero-indegree vertices into a min-heap. Repeatedly remove the smallest eligible vertex, append it, and decrease its outgoing neighbors' indegrees; newly zero neighbors enter the heap. The min-heap ensures the smallest currently valid choice is selected at each step, giving the lexicographically smallest order among valid topological orders.

**Time complexity:** O((V + E) log V).  
**Auxiliary space:** O(V + E).


## Correctness, proof, and edge-case walkthrough (V31)

Kahn's algorithm maintains the set of vertices whose remaining indegree is zero. Any valid topological order must choose one of these eligible vertices next because every other vertex still has an unprocessed prerequisite. Choosing the smallest eligible vertex therefore makes the earliest position lexicographically minimal. After removing it and updating neighbors, the same argument applies to the remaining graph; induction proves the complete emitted order is the lexicographically smallest topological order. A min-heap implements this smallest-eligible choice. If fewer than `n` vertices are emitted, the graph contains a cycle and the required output is `CYCLE`.

A FIFO queue is enough to find some topological order, but it does not guarantee the lexicographically smallest one. Vertices should enter the heap precisely when their indegree becomes zero; do not insert a vertex twice when duplicate edges are present. Clarify whether duplicate edges are allowed and count/decrement them consistently. Isolated vertices begin in the heap and participate in lexicographic ordering.

**Boundary review.** Test an empty-edge graph, a chain, several initial zero-indegree vertices, a case where a newly eligible smaller vertex must precede a larger already eligible vertex, an isolated vertex, self-loops and a directed cycle. Compare small graphs against brute-force enumeration of all topological orders.

**Complexity.** Each vertex enters and leaves the min-heap once and each edge is processed once: `O((V+E) log V)` time and `O(V+E)` storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
