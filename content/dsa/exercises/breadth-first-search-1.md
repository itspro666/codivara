<!-- status: DRAFT | topic: breadth-first-search | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Shortest path in an unweighted graph

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given an undirected graph and a source, compute the minimum number of edges from the source to every vertex.

## Input format

First line n m; next m lines contain u v; last line contains source. Vertices are 0-indexed.

## Output format

Print distances for vertices 0..n-1, using -1 when unreachable.

## Constraints

1 ≤ n ≤ 10^5; 0 ≤ m ≤ 2×10^5.

## Sample input

```text
5 4
0 1
0 2
1 3
2 4
0
```

## Expected sample output

```text
0 1 1 2 2

```

## Hints

1. Initialize all distances to -1.
2. Assign a distance when a vertex is first discovered and enqueued.

## Guided solution (DRAFT)

Build adjacency lists and run BFS from the source. Set the source distance to zero. When processing u, each unseen neighbor v receives dist[u]+1 and enters the queue. Discovery-time marking prevents duplicate enqueues and establishes the shortest unweighted distance.

**Time complexity:** O(V + E).  
**Auxiliary space:** O(V + E) including adjacency storage.


## Correctness, proof, and edge-case walkthrough (V28)

BFS explores vertices in non-decreasing distance from the source because it processes a FIFO queue: all vertices at distance `d` are removed before any vertex at distance `d+1`. Mark a vertex discovered when it is enqueued, not when it is later dequeued. The first discovery of `v` therefore comes from a shortest path: if a shorter path existed, its predecessor would have been processed in an earlier BFS layer and would already have discovered `v`. Recording `dist[v] = dist[u] + 1` at that moment gives the minimum edge count.

The graph is undirected, so every input edge must be represented in both endpoint adjacency lists. Initialize all distances to `-1`; this both marks unvisited vertices and becomes the required unreachable output. The source receives distance zero even when it has no incident edges. Duplicate edges do not change shortest distances but may create redundant neighbor scans; they remain within `O(V+E)` when counted as input edges. Validate vertex indices before indexing adjacency arrays.

**Boundary review.** Check a single vertex, no edges, a disconnected graph, multiple shortest paths, a cycle, a self-loop if allowed, and duplicate edges. The source must have distance zero and isolated non-source vertices must remain `-1`.

**Complexity.** Each vertex is enqueued at most once and each adjacency entry is examined once: `O(V+E)` time and `O(V+E)` space including adjacency lists and the queue/distance arrays.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
