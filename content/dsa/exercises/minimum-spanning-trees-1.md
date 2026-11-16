<!-- status: DRAFT | topic: minimum-spanning-trees | difficulty: ADVANCED | machine_io_candidate: true -->

# MST total weight

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Find the total weight of a minimum spanning tree of a connected undirected weighted graph using Kruskal's algorithm.

## Input format

First line n m; next m lines contain u v w.

## Output format

Print the minimum total weight.

## Constraints

1 ≤ n ≤ 2×10^5; 0 ≤ m ≤ 3×10^5; weights are non-negative 64-bit integers.

## Sample input

```text
4 5
0 1 1
1 2 2
0 2 4
2 3 3
1 3 6
```

## Expected sample output

```text
6

```

## Hints

1. Sort edges by weight.
2. Use DSU to reject an edge when its endpoints are already connected.

## Guided solution (DRAFT)

Sort edges by ascending weight. For each edge, if find(u) differs from find(v), add its weight and union the components. Stop after n-1 selected edges. Use a wide integer for the sum. If fewer than n-1 edges are selected, report that the graph is disconnected according to the chosen output contract.

**Time complexity:** O(E log E + E α(V)).  
**Auxiliary space:** O(V + E).


## Correctness, proof, and edge-case walkthrough (V29)

Kruskal's algorithm processes edges in non-decreasing weight order and adds an edge only when its endpoints are in different disjoint-set components. The accepted edge therefore joins two previously disconnected forest components and cannot create a cycle. The cut property says that a lightest edge crossing a cut is safe for some minimum spanning tree; at each step, the next edge Kruskal accepts is a minimum-weight edge connecting two current components, so adding it preserves the possibility of extending the forest to an MST. Once `n-1` edges have been accepted, the forest is a spanning tree and its total weight is minimum.

The graph is guaranteed connected, but a defensive implementation can still verify that exactly `n-1` edges were accepted; otherwise the input violates the precondition. Use path compression and union by rank/size. Weights are non-negative 64-bit values and the sum may exceed a signed 32-bit range; promote before addition and choose a result type proven sufficient by the maximum `n` and edge weight. Self-loops and cycle-forming parallel edges are naturally rejected by DSU.

**Boundary review.** Test `n=1,m=0` (total zero), a tree input with exactly `n-1` edges, multiple equal-weight alternatives, parallel edges, self-loops, a very large edge weight, and a dense graph with many rejected edges. Confirm the algorithm does not stop after seeing `n-1` input edges—only after accepting `n-1` edges.

**Complexity.** Sorting costs `O(E log E)`; DSU operations add `O(E α(V))`. Storage is `O(V+E)` for vertices and edges.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
