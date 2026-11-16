<!-- status: DRAFT | topic: depth-first-search | difficulty: ADVANCED | machine_io_candidate: true -->

# Detect a cycle in a directed graph

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Determine whether a directed graph contains a directed cycle.

## Input format

First line n m; next m lines contain directed edges u v.

## Output format

Print CYCLE or ACYCLIC.

## Constraints

1 ≤ n ≤ 10^5; 0 ≤ m ≤ 2×10^5.

## Sample input

```text
4 4
0 1
1 2
2 0
2 3
```

## Expected sample output

```text
CYCLE

```

## Hints

1. Use three states: unvisited, active, finished.
2. An edge to an active vertex is a back edge and proves a cycle.

## Guided solution (DRAFT)

Run DFS from each unvisited vertex. Mark a vertex active on entry and finished after all outgoing edges are processed. Encountering an active neighbor indicates a back edge on the current DFS path. A finished neighbor does not by itself prove a cycle. An iterative implementation must preserve exit events to model the same states.

**Time complexity:** O(V + E).  
**Auxiliary space:** O(V + E) including graph and visitation state.


## Correctness, proof, and edge-case walkthrough (V29)

Use three colors for directed DFS: WHITE means not entered, GRAY means active on the current DFS path, and BLACK means fully processed. Mark a vertex GRAY before exploring its outgoing edges. An edge to a GRAY vertex closes a path back to an ancestor (or to the current vertex itself), so it proves a directed cycle. An edge to BLACK does not prove a cycle: that vertex belongs to a path already completed and need not be an ancestor. When all outgoing edges are processed, change the vertex to BLACK. Starting DFS from every remaining WHITE vertex is necessary because a cycle may lie in a disconnected component.

For up to 100,000 vertices, recursive depth can exceed a language's safe call stack. An iterative DFS must preserve entry and exit events: push an enter marker when descending, and mark a vertex BLACK only after all of its outgoing edges have been examined. Marking a vertex complete immediately when it is pushed is incorrect because it loses the distinction between an active ancestor and a finished node. Parallel edges are harmless; a self-loop is a cycle.

**Boundary review.** Test no edges, one isolated vertex, a self-loop, a two-vertex cycle, a directed acyclic chain, a DAG with a cross edge to a BLACK vertex, a cycle in a disconnected component, and parallel edges without a return path. Validate all endpoints in `[0,n)`.

**Complexity.** Every vertex changes color at most twice and every directed edge is inspected once, giving `O(V+E)` time and `O(V+E)` storage for adjacency and traversal state.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
