<!-- status: DRAFT | topic: graph-representations -->

# How do adjacency lists and adjacency matrices differ?

**Status:** DRAFT

## Short answer

An adjacency list uses O(V+E) space and iterates the neighbors of a vertex in O(degree). An adjacency matrix uses O(V²) space and tests one edge in O(1), but scanning neighbors takes O(V). Sparse graphs usually favor lists; dense graphs or constant-time pair checks may favor matrices.

## Detailed discussion

An adjacency list uses O(V+E) space and iterates the neighbors of a vertex in O(degree). An adjacency matrix uses O(V²) space and tests one edge in O(1), but scanning neighbors takes O(V). Sparse graphs usually favor lists; dense graphs or constant-time pair checks may favor matrices.

Core reasoning: A graph consists of vertices and edges. An adjacency list stores the outgoing neighbors of each vertex and uses O(V+E) space. An adjacency matrix stores whether each pair is connected and uses O(V²) space; testing a particular edge is O(1), but iterating all neighbors of one vertex costs O(V). Weighted graphs attach a weight to each edge, while directed graphs distinguish u→v from v→u.

Trade-offs and limits: A multigraph may contain parallel edges; a set-based adjacency list removes duplicates. Self-loops need explicit consideration. Sparse graphs usually favor adjacency lists; dense graphs or constant-time edge queries may favor matrices.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How do you represent parallel edges and weighted directed edges?
