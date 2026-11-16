<!-- status: DRAFT | topic: shortest-paths | difficulty: ADVANCED | machine_io_candidate: true -->

# Bellman-Ford negative cycle

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a directed weighted graph and a source, determine whether a negative-weight cycle is reachable from the source.

## Input format

First line n m; next m lines contain u v w; final line source.

## Output format

Print NEGATIVE CYCLE or NO REACHABLE NEGATIVE CYCLE.

## Constraints

1 ≤ n ≤ 5000; 0 ≤ m ≤ 2×10^5; weights are signed integers.

## Sample input

```text
3 3
0 1 1
1 2 -3
2 1 1
0
```

## Expected sample output

```text
NEGATIVE CYCLE

```

## Hints

1. Relax all edges at most n-1 times, stopping early if no value changes.
2. A further successful relaxation means a reachable negative cycle exists.

## Guided solution (DRAFT)

Initialize source distance to zero and others to infinity. Repeat edge relaxation n-1 times; never add to infinity. Then scan once more: if any reachable edge can still improve its destination, a negative cycle is reachable from the source. Do not report cycles in disconnected components that the source cannot reach unless the problem asks for any cycle in the whole graph.

**Time complexity:** O(VE).  
**Auxiliary space:** O(V).


## Correctness, proof, and edge-case walkthrough (V30)

After at most `n-1` full relaxation passes, every shortest simple path from the source has had all its edges propagated: a simple path contains at most `n-1` edges. If no update occurs during a pass, all reachable shortest distances are already stable and the algorithm can stop early. A further successful relaxation on an edge `u → v` with finite `dist[u]` indicates that a cheaper walk still exists after all simple-path lengths have been considered; the improvement must be caused by a negative-weight cycle reachable from the source. Requiring `dist[u]` to be finite is essential: a negative cycle in a disconnected component must not be reported.

Never add a weight to the infinity sentinel. Use a sufficiently wide distance representation and guard additions against overflow for the stated integer bounds. The final scan is read-only; it reports whether any reachable negative cycle exists, not how many cycles there are or which vertices belong to them. Self-loops with negative weight are detected; zero- or positive-weight cycles are not negative cycles.

**Boundary review.** Test no edges, a reachable negative self-loop, a reachable multi-vertex negative cycle, a disconnected negative cycle, a graph with negative edges but no negative cycle, a zero-weight cycle, and a shortest path that improves on every early pass. Include a source with no outgoing edges.

**Complexity.** Up to `n-1` passes and one final scan inspect all `m` edges: `O(VE)` time and `O(V)` auxiliary distance storage, excluding edge storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
