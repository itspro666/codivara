<!-- status: DRAFT | topic: graph-representations | level: INTERMEDIATE | source_review: PENDING -->

# Graph Representations — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Graph Search and Data Structures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 9: Breadth-First Search; Lecture 10: Depth-First Search (graph representations; verify exact note sections)

# Graph Representations

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A graph consists of vertices and edges. An adjacency list stores the outgoing neighbors of each vertex and uses O(V+E) space. An adjacency matrix stores whether each pair is connected and uses O(V²) space; testing a particular edge is O(1), but iterating all neighbors of one vertex costs O(V). Weighted graphs attach a weight to each edge, while directed graphs distinguish u→v from v→u.

## Algorithm or data-structure workflow

Choose stable vertex identifiers and map external labels to indices if needed. For each edge (u,v), append v to u's adjacency list; for an undirected edge also append u to v. For a matrix, set matrix[u][v], and also matrix[v][u] for undirected graphs. Preserve edge multiplicity or deduplicate deliberately according to the problem contract.

## Correctness invariant

Every stored adjacency entry must correspond to an edge in the declared graph direction. For an undirected graph, each logical edge is represented consistently from both endpoints unless the chosen structure stores edges centrally.

## Worked trace

For undirected edges A-B, A-C and B-D, adjacency lists are A:[B,C], B:[A,D], C:[A], D:[B]. The matrix has symmetric entries for each edge.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) to check one edge in a matrix; O(degree(v)) to scan adjacency-list neighbors |
| Average / expected time | O(V + E) storage/build for adjacency lists; O(V²) storage for a matrix |
| Worst-case time | O(V²) for a dense matrix; adjacency lists remain O(V + E) |
| Auxiliary space | O(V + E) list; O(V²) matrix |

A multigraph may contain parallel edges; a set-based adjacency list removes duplicates. Self-loops need explicit consideration. Sparse graphs usually favor adjacency lists; dense graphs or constant-time edge queries may favor matrices.

## Common mistakes and edge cases

Forgetting reverse entries for an undirected graph; treating a directed graph as symmetric; confusing edge count with adjacency-entry count; not validating vertex identifiers.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Choose a representation by the operations you need

An adjacency list is usually efficient for sparse graphs: it stores O(V+E) entries and iterates a vertex's neighbors in O(degree(v)). An adjacency matrix uses O(V²) space and tests an edge in O(1), but scanning all neighbors takes O(V). An edge list stores O(E) edges and is convenient for sorting or processing every edge once, as in Kruskal's algorithm. There is no universally best representation; choose based on graph density and the dominant operations.

For an undirected graph, each edge is normally recorded in both endpoint lists, so total adjacency entries are 2E (except conventions for self-loops). A directed edge u→v appears only in u's outgoing list. Parallel edges may be preserved in a list or collapsed in a set; a matrix may store only presence, a count or a weight. Self-loop handling and duplicate-edge policy should be explicit. Weighted graphs need a consistent representation for edge weight and direction.

### Validate identifiers and space arithmetic

If external labels are mapped to array indices, build and validate that mapping before indexing. A matrix with V rows and V columns can overflow memory long before an algorithm starts; estimate V² storage using the actual bytes per cell. For adjacency-list traversals, remember that isolated vertices still need entries in the outer list. Test V=0 where permitted, isolated vertices, self-loops, parallel edges, one-way edges, and a dense graph near the documented size limit.
