<!-- status: DRAFT | topic: union-find -->

# What do path compression and union by size each contribute?

**Status:** DRAFT

## Short answer

Path compression shortens parent chains encountered by find. Union by size attaches the smaller component tree beneath the larger one, limiting tree height before compression. Together they yield nearly constant amortized operations, commonly described with the inverse Ackermann function.

## Detailed discussion

Path compression shortens parent chains encountered by find. Union by size attaches the smaller component tree beneath the larger one, limiting tree height before compression. Together they yield nearly constant amortized operations, commonly described with the inverse Ackermann function.

Core reasoning: Disjoint Set Union (DSU), also called Union-Find, stores a partition of elements into non-overlapping components. find(x) returns the representative of x's set; union(a,b) merges two sets if they are different. Parents form rooted trees. Path compression shortens future find paths, while union by size or rank attaches the smaller/rank-lower tree under the larger one.

Trade-offs and limits: The inverse Ackermann function α(n) grows so slowly that it is effectively constant for practical input sizes, but it is an amortized bound across a sequence of operations. DSU does not support arbitrary deletions or return a path between vertices.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why can't DSU answer arbitrary path queries or support deletions easily? How is DSU used in Kruskal's algorithm?
