<!-- status: DRAFT | topic: union-find | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Dynamic connectivity

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Process a sequence of edge additions and connectivity queries on n initially isolated vertices.

## Input format

First line n q; next q lines are UNION u v or SAME u v.

## Output format

For each SAME query, print YES or NO.

## Constraints

1 ≤ n,q ≤ 2×10^5.

## Sample input

```text
5 5
SAME 0 1
UNION 0 1
SAME 0 1
UNION 1 2
SAME 0 2
```

## Expected sample output

```text
NO
YES
YES

```

## Hints

1. Use parent and size arrays.
2. Only connect roots; find both representatives before changing parents.

## Guided solution (DRAFT)

Initialize each vertex as a singleton. For UNION, find each root and attach the smaller component under the larger, updating the root size. For SAME, compare representatives. The structure supports merges but does not support edge deletions.

**Time complexity:** Amortized O(α(n)) per operation with path compression and union by size.  
**Auxiliary space:** O(n).


## Correctness, proof, and edge-case walkthrough (V31)

Initially, each vertex is in its own component, so `parent[v]=v`. `find(v)` returns the representative of the component containing `v`; path compression redirects visited nodes toward that representative without changing component membership. For UNION, find both roots. If they differ, attaching one root under the other merges exactly the two requested components; union by size attaches the smaller tree below the larger and updates the new root's size. If the roots already match, the operation changes nothing. Thus SAME returns YES exactly when the two vertices are connected by the edges added so far.

The structure supports edge additions but not deletions: removing an edge may split a component, and DSU has no information to reconstruct that split. Validate vertices before calling find. Repeated UNION operations and self-unions are idempotent. A size field is meaningful only at roots; stale sizes on non-roots must not be used for comparisons.

**Boundary review.** Test initially disconnected vertices, union of two singletons, repeated union, union within one component, transitive connectivity, multiple disjoint components, self-union, and maximum `n`/`q`. Compare random small sequences against a simple adjacency-graph reference that recomputes connectivity after each update.

**Complexity.** With path compression and union by size, each operation costs amortized `O(α(n))`; arrays use `O(n)` space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
