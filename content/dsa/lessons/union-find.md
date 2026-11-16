<!-- status: DRAFT | topic: union-find | level: ADVANCED | source_review: PENDING -->

# Disjoint Set Union — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Disjoint Set Union](https://cp-algorithms.com/data_structures/disjoint_set_union.html)  
**Section to verify:** Path compression; union by size/rank; time complexity

# Disjoint Set Union

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Disjoint Set Union (DSU), also called Union-Find, stores a partition of elements into non-overlapping components. find(x) returns the representative of x's set; union(a,b) merges two sets if they are different. Parents form rooted trees. Path compression shortens future find paths, while union by size or rank attaches the smaller/rank-lower tree under the larger one.

## Algorithm or data-structure workflow

Initialize each element as its own parent and size 1. find(x) recursively finds the root and rewrites each visited parent to that root. union(a,b) finds both roots, returns false if equal, otherwise attaches the smaller tree below the larger and updates the size.

## Correctness invariant

Every element's parent chain ends at exactly one root; all elements with the same root belong to the same component. A root is its own parent. Size metadata is maintained only at roots.

## Worked trace

Initially {0},{1},{2},{3}. Union(0,1) makes {0,1}; union(2,3) makes {2,3}; union(1,2) merges the two components. find(3) and find(0) then return the same representative.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for initialization of a single element |
| Average / expected time | Amortized O(α(n)) per operation with path compression and union by size/rank |
| Worst-case time | A single operation can traverse O(log n) with union by size before compression; the aggregate amortized bound is nearly constant |
| Auxiliary space | O(n) parent and size/rank arrays |

The inverse Ackermann function α(n) grows so slowly that it is effectively constant for practical input sizes, but it is an amortized bound across a sequence of operations. DSU does not support arbitrary deletions or return a path between vertices.

## Common mistakes and edge cases

Unioning original vertices without finding roots; updating size on a non-root; assuming DSU supports edge deletion; using DSU for directed reachability or shortest paths.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### The partition invariant

Disjoint-set union (DSU) maintains a partition of elements into non-overlapping connected components. `find(x)` returns the representative of x's set; `union(a,b)` merges the two sets only if their representatives differ. With path compression, a find operation rewrites traversed parent pointers toward the root. Union by size or rank attaches the smaller/shallow tree below the larger/shallower one. The combination has inverse-Ackermann amortized complexity, effectively constant for practical input sizes, but it is not literally O(1) in the formal analysis.

DSU is useful for incremental undirected connectivity, Kruskal's MST, cycle detection in an undirected edge stream, and grouping equivalent items. It does not directly support deleting arbitrary edges or answering shortest-path distances. If deletions are required, offline techniques such as reverse processing or more advanced dynamic-connectivity structures may be needed. A DSU parent tree is not the original graph and should not be used as a route reconstruction structure.

### Components and indexing

Initialize every element as its own parent and size one. When unioning roots, update the component count only if the roots were different. If IDs are arbitrary labels, compress them to dense indices and validate them before array access. Test repeated union of the same pair, self-union, isolated elements, chains, multiple components and the first/last valid identifier. For a graph with n vertices, n−1 successful unions are necessary to connect all vertices.
