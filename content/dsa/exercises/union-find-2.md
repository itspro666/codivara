<!-- status: DRAFT | topic: union-find | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Redundant connection

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Edges are added to an initially disconnected undirected graph. Return the first edge that creates a cycle.

## Input format

First line n m; next m lines contain u v in insertion order.

## Output format

Print the first redundant edge, or NONE if no cycle is created.

## Constraints

1 ≤ n ≤ 2×10^5; 0 ≤ m ≤ 3×10^5.

## Sample input

```text
4 4
0 1
1 2
2 3
0 3
```

## Expected sample output

```text
0 3

```

## Hints

1. Before adding an edge, test whether its endpoints already share a representative.
2. The first edge joining vertices in the same component creates a cycle.

## Guided solution (DRAFT)

Process edges in input order. If find(u)==find(v), report this edge and stop; otherwise union their components. This assumes the graph is undirected and that repeated parallel edges count as a cycle of length two according to the problem's graph model; the prompt should be clarified if a simple graph is required.

**Time complexity:** Amortized O(m α(n)).  
**Auxiliary space:** O(n).


## Correctness, proof, and edge-case walkthrough (V31)

Process undirected edges in their original input order. Before adding edge `(u,v)`, compute both representatives. If they are already equal, a path connecting `u` and `v` exists using earlier edges; adding this edge closes a cycle, so it is the first redundant edge and must be reported immediately. If the representatives differ, union the components. Inductively, before each edge is processed, the DSU components are exactly the connected components of the graph formed by all earlier edges, so the first same-root edge is precisely the first edge that creates a cycle.

Do not sort edges by weight or reorder them; “first” is defined by input order. A self-loop has identical endpoints and is immediately redundant. Whether parallel edges form a length-two cycle depends on the graph model; the current guided solution assumes parallel edges count as a cycle, so the contract should explicitly preserve that interpretation or disallow parallel edges. If no edge joins vertices already connected, print `NONE`.

**Boundary review.** Test no edges, a tree, one self-loop, a cycle completed by the last edge, two parallel edges, multiple later cycle edges, disconnected components, and maximum input size. Verify the reported endpoints match the original orientation/order of the first redundant input edge.

**Complexity.** Each edge performs two finds and at most one union: amortized `O(m α(n))` time and `O(n)` DSU space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
