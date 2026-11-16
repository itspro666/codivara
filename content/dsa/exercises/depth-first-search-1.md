<!-- status: DRAFT | topic: depth-first-search | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Count connected components

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given an undirected graph, count its connected components, including isolated vertices.

## Input format

First line n m; next m lines contain undirected edges u v. Vertices are 0-indexed.

## Output format

Print the number of connected components.

## Constraints

1 ≤ n ≤ 10^5; 0 ≤ m ≤ 2×10^5.

## Sample input

```text
6 3
0 1
1 2
4 5
```

## Expected sample output

```text
3

```

## Hints

1. Start a traversal from every vertex that is still unvisited.
2. Each new start identifies one new component.

## Guided solution (DRAFT)

Initialize a visited array. For each vertex, if unvisited, increment the component count and run DFS from it, marking every reachable neighbor. Use an explicit stack if recursive depth may reach n. Isolated vertices are counted because the outer loop visits every vertex.

**Time complexity:** O(V + E).  
**Auxiliary space:** O(V + E) including adjacency storage.


## Correctness, proof, and edge-case walkthrough (V28)

Scan vertices in index order. Whenever an unvisited vertex is found, increment the component count and start a traversal from it, marking every vertex reachable from that start. The traversal reaches exactly the connected component containing the start: every reached vertex is connected by a path from the start, and every vertex in that component must eventually be reached by exploring each incident adjacency entry. After the traversal finishes, no vertex in that component remains unvisited. Thus each outer-loop start counts one previously uncounted component, and every component is counted exactly once.

The outer loop must inspect all `n` vertices. Starting DFS only from vertex zero misses disconnected components and isolated vertices. For an undirected edge, add both directions to the adjacency lists. Mark a neighbor visited when it is pushed, rather than waiting until it is popped, to prevent many duplicate stack entries in dense graphs. A recursive DFS can reach depth `n` on a chain; an explicit stack avoids depending on the language call-stack limit.

**Boundary review.** With `n=1,m=0`, the answer is one. With `m=0`, every vertex is its own component. A connected graph yields one; two disjoint paths yield two; duplicate edges do not create new components. Validate every endpoint against `[0,n)`.

**Complexity.** Every vertex is visited once and every undirected edge contributes two adjacency entries that are examined a bounded number of times: `O(V+E)` time and `O(V+E)` storage including graph and visited state.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
