<!-- status: DRAFT | topic: breadth-first-search | level: INTERMEDIATE | source_review: PENDING -->

# Breadth-First Search — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Breadth-First Search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 9: Breadth-First Search (verify exact note sections)

# Breadth-First Search

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Breadth-first search (BFS) visits a start vertex, then all vertices one edge away, then all vertices two edges away, and so on. A FIFO queue preserves this layer order. Mark a vertex discovered when it is enqueued, not when it is later removed; this prevents duplicate enqueues and ensures the first discovered distance is shortest in an unweighted graph.

## Algorithm or data-structure workflow

Initialize all distances as unknown, set distance[start] to zero, and enqueue start. While the queue is non-empty, remove the front vertex and inspect every outgoing neighbor. For each undiscovered neighbor, mark it, set its distance to distance[current] + 1, record its parent if a path is needed, and enqueue it.

## Correctness invariant

When a vertex is removed from the queue, its distance is the minimum number of edges from the start in an unweighted graph. Queue order is non-decreasing by distance.

## Worked trace

For edges A-B, A-C, B-D, and C-E, BFS from A discovers A first, then B and C, then D and E. Both D and E have distance 2.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) if the start is the only reachable vertex and adjacency access is constant |
| Average / expected time | O(V + E) with adjacency lists |
| Worst-case time | O(V + E) with adjacency lists; O(V²) with an adjacency matrix |
| Auxiliary space | O(V) for visited/distance/parent arrays and the queue, excluding the graph |

BFS gives shortest paths by edge count when every edge has equal cost. It does not solve general weighted shortest paths. For disconnected graphs, one run only visits the start component.

## Common mistakes and edge cases

Marking visited only after dequeue; using BFS for arbitrary positive edge weights; forgetting disconnected components; traversing an undirected edge twice without a visited check.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Mark a vertex when it enters the queue

In an unweighted graph, BFS explores vertices in nondecreasing distance from the source. When a vertex v is first discovered from u, set `dist[v] = dist[u] + 1` and mark it visited before enqueueing it. Marking at dequeue time permits several predecessors to enqueue v, wasting memory and complicating parent selection. Because the queue is FIFO, the first discovery has minimum edge-count distance; later paths cannot improve it in an unweighted graph.

With adjacency lists, BFS takes O(V+E) time and O(V) auxiliary space, assuming each vertex and edge is processed a bounded number of times. To find distances from the nearest of several starting points, enqueue all sources at distance zero before processing. To reconstruct a shortest path, record the predecessor when a vertex is first discovered. For a grid, convert each legal movement into an implicit edge and validate row/column bounds before indexing.

### Know when BFS is the wrong tool

BFS minimizes the number of edges, not total weight. Different positive edge weights require Dijkstra's algorithm (or another algorithm matched to the weight assumptions). A weighted graph treated as unweighted can return a path with fewer edges but higher cost. For disconnected graphs, unreachable vertices should retain an explicit sentinel such as -1. Test source equals target, isolated vertices, multiple shortest paths, disconnected components, cycles, self-loops and grid boundaries.
