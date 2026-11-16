<!-- status: DRAFT | topic: breadth-first-search -->

# Why does BFS find shortest paths in an unweighted graph?

**Status:** DRAFT

## Short answer

BFS processes vertices in non-decreasing distance layers. A vertex is first discovered from a vertex one layer closer to the source, so its first assigned distance is the minimum number of edges. This argument depends on equal edge costs.

## Detailed discussion

BFS processes vertices in non-decreasing distance layers. A vertex is first discovered from a vertex one layer closer to the source, so its first assigned distance is the minimum number of edges. This argument depends on equal edge costs.

Core reasoning: Breadth-first search (BFS) visits a start vertex, then all vertices one edge away, then all vertices two edges away, and so on. A FIFO queue preserves this layer order. Mark a vertex discovered when it is enqueued, not when it is later removed; this prevents duplicate enqueues and ensures the first discovered distance is shortest in an unweighted graph.

Trade-offs and limits: BFS gives shortest paths by edge count when every edge has equal cost. It does not solve general weighted shortest paths. For disconnected graphs, one run only visits the start component.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why mark a vertex when it is enqueued? How would weighted edges change the algorithm?
