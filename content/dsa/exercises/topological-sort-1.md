<!-- status: DRAFT | topic: topological-sort | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Course schedule feasibility

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

There are n courses and prerequisite pairs u v meaning u must be completed before v. Determine whether all courses can be completed.

## Input format

First line n m; next m lines contain u v.

## Output format

Print POSSIBLE if the dependency graph is acyclic, otherwise IMPOSSIBLE.

## Constraints

1 ≤ n ≤ 2×10^5; 0 ≤ m ≤ 3×10^5.

## Sample input

```text
4 4
0 1
1 2
2 3
3 1
```

## Expected sample output

```text
IMPOSSIBLE

```

## Hints

1. Create a directed edge u→v for each prerequisite.
2. Kahn's algorithm processes every vertex only if the graph has no cycle.

## Guided solution (DRAFT)

Compute indegrees, enqueue all zero-indegree vertices, and process them while reducing neighbors. If processed count equals n, a topological ordering exists; otherwise some cycle remains. Direction matters: the problem states u before v, so edge orientation is u→v.

**Time complexity:** O(V + E).  
**Auxiliary space:** O(V + E).


## Correctness, proof, and edge-case walkthrough (V31)

Represent each prerequisite `u v` as a directed edge `u → v`, and count each vertex's incoming edges. Every vertex with indegree zero has no unfinished prerequisite, so it can be processed next. Removing it from the graph decreases the indegree of each outgoing neighbor; a neighbor becomes eligible exactly when all of its prerequisites have been removed. If all `n` vertices are processed, their removal order is a topological ordering and every prerequisite is placed before its dependent course. If fewer than `n` vertices are processed, the remaining finite directed graph has every vertex with positive indegree, which implies a directed cycle; the courses in that cycle cannot all be completed.

Initialize the queue with every zero-indegree vertex, not just one. Include isolated courses so they are counted as processed. Duplicate prerequisite edges must either be rejected or counted consistently in both indegree initialization and decrementing; the input contract should state its duplicate policy. The result is feasibility only, so any queue order is acceptable.

**Boundary review.** Test one course with no edges, no prerequisites, a simple chain, multiple independent courses, a self-loop, a two-node cycle, a disconnected cycle, and duplicate prerequisites under the documented rule. Verify the processed count, not merely whether the queue became empty at some intermediate point.

**Complexity.** Each vertex is enqueued/dequeued at most once and each edge is processed once: `O(V+E)` time and `O(V+E)` graph/indegree/queue storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
