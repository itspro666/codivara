<!-- status: DRAFT | topic: minimum-spanning-trees | level: ADVANCED | source_review: PENDING -->

# Minimum Spanning Trees — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Minimum Spanning Tree: Kruskal and Prim](https://cp-algorithms.com/graph/mst_kruskal.html)  
**Section to verify:** Definition and properties of a minimum spanning tree; Kruskal algorithm (cross-check Prim at https://cp-algorithms.com/graph/mst_prim.html)

# Minimum Spanning Trees

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A spanning tree of a connected undirected graph includes every vertex, is connected and has no cycle; it therefore has V−1 edges. A minimum spanning tree (MST) minimizes total edge weight. Kruskal's algorithm sorts edges by weight and accepts an edge only when it joins two different components. A disjoint-set union structure supports the component checks and merges.

## Algorithm or data-structure workflow

Sort edges by non-decreasing weight. Initialize each vertex in its own component. For each edge (u,v), test whether their representatives differ. If they do, add the edge to the MST and union the components. Stop after V−1 edges. If fewer than V−1 edges are selected, the graph is disconnected and no spanning tree exists.

## Correctness invariant

The selected edges are acyclic and form a minimum-weight forest for the components they connect. The cut property justifies accepting a lightest safe edge under the algorithm's ordering.

## Worked trace

With edges A-B:1, B-C:2, A-C:4, C-D:3, Kruskal selects weights 1, 2 and 3. The edge A-C is skipped because A and C are already connected.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(E log E) dominated by sorting edges |
| Average / expected time | O(E log E + E α(V)) with DSU |
| Worst-case time | O(E log E + E α(V)) with path compression and union by size/rank |
| Auxiliary space | O(V + E) for edge storage and DSU |

If the graph is disconnected, the same process constructs a minimum spanning forest. With equal edge weights, an MST need not be unique. MST is not the same problem as single-source shortest paths.

## Common mistakes and edge cases

Applying MST logic to directed graphs; selecting an edge that creates a cycle; stopping before V−1 edges in a connected graph; confusing total MST weight with shortest route distances.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### A spanning tree connects without cycles

For a connected, undirected, weighted graph, a spanning tree contains all V vertices and exactly V−1 edges. A minimum spanning tree (MST) minimizes the sum of selected edge weights; it is not necessarily a shortest-path tree from a chosen source. Kruskal sorts edges by weight and adds an edge only when its endpoints currently belong to different components. A disjoint-set union structure supports those connectivity checks. Prim grows one tree by repeatedly adding the cheapest edge crossing from the selected set to an unselected vertex.

Kruskal's usual complexity is O(E log E) for sorting plus near-constant amortized DSU operations. Prim with an adjacency list and binary heap is commonly O(E log V); the representation and priority-queue implementation matter. A cut-property argument explains why a minimum-weight edge crossing a cut is safe. With equal weights, multiple different MSTs can exist; the total weight can still be identical. Do not claim unique edges without a uniqueness proof.

### Disconnected inputs and negative weights

If the graph is disconnected, Kruskal produces a minimum spanning forest, not a spanning tree. Return a clear disconnected result if the contract requires one tree. Negative edge weights are allowed for MST algorithms; negative cycles are not a special concern because a tree contains no cycles. Test parallel edges, self-loops, equal weights, negative weights, isolated vertices and a graph with multiple components.
