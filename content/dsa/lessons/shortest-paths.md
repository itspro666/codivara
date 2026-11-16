<!-- status: DRAFT | topic: shortest-paths | level: ADVANCED | source_review: PENDING -->

# Shortest Path Algorithms — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 and CP-Algorithms shortest-path articles](https://cp-algorithms.com/graph/dijkstra.html)  
**Section to verify:** Dijkstra requires non-negative edge weights; compare Bellman-Ford at https://cp-algorithms.com/graph/bellman_ford.html and MIT Lectures 11–14

# Shortest Path Algorithms

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A shortest-path problem asks for a minimum-cost path between a source and other vertices or between all pairs. BFS is appropriate for unweighted or equal-weight edges. Dijkstra uses a priority queue and assumes non-negative edge weights. Bellman-Ford supports negative edges and can detect a source-reachable negative cycle. Floyd-Warshall solves all-pairs shortest paths for smaller dense graphs using a dynamic-programming recurrence.

## Algorithm or data-structure workflow

First inspect weight constraints. For unweighted graphs, run BFS. For non-negative weights, initialize distance[source]=0 and use Dijkstra; whenever an edge improves a neighbor's tentative distance, relax it and push the new pair. For negative edges, use Bellman-Ford and perform one additional pass to detect a reachable negative cycle. Reconstruct paths using predecessor links.

## Correctness invariant

A relaxation lowers a tentative upper bound on a shortest distance. Dijkstra finalizes the smallest tentative distance because no not-yet-processed path can improve it when all edge weights are non-negative.

## Worked trace

With S→A weight 2, S→B weight 5, A→B weight 1, Dijkstra first sets A=2 and B=5, then relaxing A→B improves B to 3.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | BFS O(V + E); Dijkstra O((V + E) log V) with a binary heap; Bellman-Ford O(VE) |
| Average / expected time | Depends on graph density and chosen algorithm |
| Worst-case time | Dijkstra O((V + E) log V) with a binary heap; Bellman-Ford O(VE); Floyd-Warshall O(V³) |
| Auxiliary space | O(V + E) for graph and O(V) distance/parent/heap state; Floyd-Warshall O(V²) |

Do not run ordinary Dijkstra on negative edges. A negative cycle reachable from the source means finite shortest distances are undefined for affected reachable vertices. Unreachable negative cycles are not detected by a source-only Bellman-Ford unless the algorithm is adapted.

## Common mistakes and edge cases

Applying Dijkstra to negative weights; not skipping stale priority-queue entries; integer overflow in distance addition; confusing an unreachable distance with a very large but finite distance; ignoring path reconstruction state.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### Match the algorithm to the edge-weight assumptions

BFS finds shortest paths by edge count when all edges have equal weight. Dijkstra's algorithm handles nonnegative edge weights by repeatedly finalizing the unsettled vertex with the smallest tentative distance; once the minimum is removed from the priority queue, no later nonnegative path can improve it. Relax an edge u→v when `dist[u]+w(u,v)` is smaller than the current distance. With a binary heap, stale queue entries are commonly skipped when their stored distance no longer equals the best known distance.

Negative edges invalidate Dijkstra's finalization argument. Bellman–Ford permits negative edges and can detect a reachable negative cycle by checking for a further relaxation after V−1 passes. A negative cycle makes the shortest-path value unbounded below for destinations reachable from it. Floyd–Warshall solves all-pairs shortest paths in O(V³) time and O(V²) space and can also reveal negative cycles on the diagonal.

### Infinity, overflow and reachability

Represent an unreachable distance explicitly; adding a weight to an arbitrary large sentinel can overflow. A source-to-itself distance is zero, but another vertex may remain unreachable. Directed edges must be relaxed in their correct direction. Test zero-weight edges, parallel edges, disconnected vertices, a negative edge without a negative cycle, a reachable negative cycle, and path sums near numeric limits. A shortest-path tree is not the same object as an MST.
