<!-- status: DRAFT | topic: minimum-spanning-trees -->

# How is a minimum spanning tree different from a shortest-path tree?

**Status:** DRAFT

## Short answer

An MST minimizes the sum of weights of the selected edges connecting all vertices. A shortest-path tree preserves shortest path distances from one chosen source. The globally minimum connecting tree need not give shortest paths from a particular source.

## Detailed discussion

An MST minimizes the sum of weights of the selected edges connecting all vertices. A shortest-path tree preserves shortest path distances from one chosen source. The globally minimum connecting tree need not give shortest paths from a particular source.

Core reasoning: A spanning tree of a connected undirected graph includes every vertex, is connected and has no cycle; it therefore has V−1 edges. A minimum spanning tree (MST) minimizes total edge weight. Kruskal's algorithm sorts edges by weight and accepts an edge only when it joins two different components. A disjoint-set union structure supports the component checks and merges.

Trade-offs and limits: If the graph is disconnected, the same process constructs a minimum spanning forest. With equal edge weights, an MST need not be unique. MST is not the same problem as single-source shortest paths.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why does Kruskal need cycle detection? When can an MST be non-unique?
