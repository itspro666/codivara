<!-- status: DRAFT | topic: topological-sort | level: ADVANCED | source_review: PENDING -->

# Topological Sorting — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Topological Sorting](https://cp-algorithms.com/graph/topological-sort.html)  
**Section to verify:** DFS postorder and topological ordering; Kahn's algorithm is an alternative approach to verify

# Topological Sorting

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A topological ordering exists only for a directed acyclic graph (DAG). For every edge u→v, u must appear before v. Kahn's algorithm repeatedly removes a vertex with indegree zero and decreases the indegree of its outgoing neighbors. If fewer than V vertices are output, at least one directed cycle remains. A DFS alternative appends each vertex after all descendants have finished and reverses the finishing order.

## Algorithm or data-structure workflow

Compute indegree for every vertex. Put every zero-indegree vertex into a queue. Repeatedly remove one, append it to the result, and decrement each outgoing neighbor's indegree; enqueue a neighbor when it becomes zero. Compare result length with V to detect a cycle.

## Correctness invariant

Every vertex in the result has had all incoming edges' sources processed before it is appended. The remaining graph's indegree values count incoming edges from remaining vertices.

## Worked trace

For A→C, B→C and C→D, A and B initially have indegree zero. Process them in either order, then C becomes zero, followed by D. Both A,B,C,D and B,A,C,D are valid.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(V + E) |
| Average / expected time | O(V + E) |
| Worst-case time | O(V + E) |
| Auxiliary space | O(V) for indegrees, queue and output; O(V + E) including adjacency list |

The ordering is not necessarily unique. If a deterministic order is required, a priority queue can choose the smallest eligible vertex, changing the time bound to O((V+E) log V).

## Common mistakes and edge cases

Applying topological order to an undirected graph; forgetting parallel edges when computing indegree; treating a partial output as valid when a cycle remains; assuming a single valid ordering exists.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### A topological order exists only for a DAG

A topological ordering of a directed graph places every vertex before all vertices it points to. Kahn's algorithm computes indegrees, enqueues all zero-indegree vertices, then repeatedly removes one, appends it to the order and decreases the indegree of each outgoing neighbor. When a neighbor's indegree becomes zero, enqueue it. If fewer than V vertices are emitted, at least one directed cycle remains, so no topological ordering exists.

DFS offers another method: append a vertex after all descendants finish, then reverse the finishing order. The DFS color-state technique can detect a back edge to an active recursion-path vertex; encountering one establishes a cycle. Kahn's algorithm uses O(V+E) time and O(V) extra storage with adjacency lists. A graph may have multiple valid topological orders, so do not assert one exact ordering unless the tie-breaking rule is part of the contract.

### Indegree bookkeeping must match edge multiplicity

If parallel edges are preserved in adjacency lists, increment and decrement indegree once for each copy. If duplicate edges are collapsed, do so consistently in both structures. Self-loops form cycles. An empty graph has an empty valid order. Test disconnected DAGs, multiple zero-indegree choices, duplicate edges, self-loops, a long chain and a graph with a cycle in only one component.
