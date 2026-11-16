<!-- status: DRAFT | topic: shortest-paths | difficulty: ADVANCED | machine_io_candidate: true -->

# Dijkstra distances

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a directed graph with non-negative edge weights, compute shortest distances from a source using Dijkstra's algorithm.

## Input format

First line n m; next m lines contain u v w; final line contains source.

## Output format

Print one distance per vertex, using INF when unreachable.

## Constraints

1 ≤ n ≤ 10^5; 0 ≤ m ≤ 2×10^5; weights are non-negative.

## Sample input

```text
4 5
0 1 2
0 2 5
1 2 1
1 3 6
2 3 2
0
```

## Expected sample output

```text
0 2 3 5

```

## Hints

1. Use a min-priority queue of (distance,vertex).
2. Skip a popped entry if its distance no longer matches the best-known value.

## Guided solution (DRAFT)

Initialize distances to infinity except source zero. Pop the smallest tentative distance; if it is stale, skip it. Relax outgoing edges using candidate=dist[u]+weight. Push each improvement. Non-negative weights are required for the finalize-minimum argument. Use a sufficiently wide distance type and check overflow before addition if constraints require it.

**Time complexity:** O((V+E) log V) with a binary heap.  
**Auxiliary space:** O(V + E) including graph and heap.


## Correctness, proof, and edge-case walkthrough (V30)

Dijkstra's algorithm repeatedly finalizes the not-yet-finalized vertex with the smallest tentative distance. Because all edge weights are non-negative, no path that reaches this vertex later through another unsettled vertex can improve its distance: that alternative path would have to add a non-negative edge to a prefix whose tentative distance is already at least as large. Therefore the popped minimum is the true shortest distance. Relaxing each outgoing edge updates a neighbor when the path through the current vertex is better. A min-heap may contain stale entries, so skip an entry when its popped distance differs from the current best-known distance.

The graph is directed; store only the supplied `u → v` edge. Initialize the source to zero and every other vertex to infinity. A vertex that remains infinite after the heap empties prints `INF`. Check addition overflow before computing `distance[u] + weight`; even non-negative weights can produce a path sum beyond the chosen integer type. Zero-weight edges are allowed and do not break the non-negative-weight proof. A negative edge invalidates the algorithm's finalization guarantee.

**Boundary review.** Test one vertex, no edges, unreachable vertices, a zero-weight edge, equal shortest routes, a longer route discovered first then improved, parallel edges, large weights, and a directed edge whose reverse is absent. Check the source distance remains zero.

**Complexity.** With an adjacency list and binary heap, time is `O((V+E) log V)` (or `O(E log V)` under common heap accounting) and graph/heap storage is `O(V+E)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
