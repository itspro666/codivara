<!-- status: DRAFT | topic: shortest-paths -->

# Why does Dijkstra's algorithm require non-negative edge weights?

**Status:** DRAFT

## Short answer

The greedy step finalizes the vertex with the smallest tentative distance. With non-negative edge weights, any path reaching that vertex later cannot improve its distance through a not-yet-finalized vertex. A negative edge can violate that reasoning.

## Detailed discussion

The greedy step finalizes the vertex with the smallest tentative distance. With non-negative edge weights, any path reaching that vertex later cannot improve its distance through a not-yet-finalized vertex. A negative edge can violate that reasoning.

Core reasoning: A shortest-path problem asks for a minimum-cost path between a source and other vertices or between all pairs. BFS is appropriate for unweighted or equal-weight edges. Dijkstra uses a priority queue and assumes non-negative edge weights. Bellman-Ford supports negative edges and can detect a source-reachable negative cycle. Floyd-Warshall solves all-pairs shortest paths for smaller dense graphs using a dynamic-programming recurrence.

Trade-offs and limits: Do not run ordinary Dijkstra on negative edges. A negative cycle reachable from the source means finite shortest distances are undefined for affected reachable vertices. Unreachable negative cycles are not detected by a source-only Bellman-Ford unless the algorithm is adapted.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

When do you choose BFS, Dijkstra or Bellman-Ford? How do negative cycles affect shortest paths?
