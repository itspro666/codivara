<!-- status: DRAFT | topic: depth-first-search | level: INTERMEDIATE | source_review: PENDING -->

# Depth-First Search — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Depth-First Search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 10: Depth-First Search (verify exact note sections)

# Depth-First Search

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Depth-first search (DFS) explores as far as possible along one route before backtracking. It can be written recursively or with an explicit stack. A visited marker prevents repeatedly exploring cycles. DFS supports connected-component discovery, reachability, cycle detection, topological sorting and many structural analyses of graphs.

## Algorithm or data-structure workflow

For each vertex that should start a component, if it is unvisited, begin DFS. Mark the current vertex before descending. For every neighbor, recurse or push it only when the relevant visitation state permits. For directed-cycle detection, distinguish unvisited, active/on-stack, and finished vertices; an edge to an active vertex is a back edge.

## Correctness invariant

Every vertex is marked before its outgoing edges are explored. In recursive DFS, the active call stack is exactly the current exploration path plus ancestor calls that have not yet finished.

## Worked trace

With adjacency order B then C from A, DFS may visit A → B → D, return to A, then visit C. The exact order depends on the adjacency ordering, but every reachable vertex is visited once.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) when only the start is reachable |
| Average / expected time | O(V + E) with adjacency lists |
| Worst-case time | O(V + E) with adjacency lists; O(V²) with an adjacency matrix |
| Auxiliary space | O(V) for visited state and recursion/explicit stack, excluding graph storage |

DFS traversal order depends on neighbor ordering. Recursive depth can reach V, so an explicit stack may be safer for very deep graphs or constrained language stacks.

## Common mistakes and edge cases

Using one boolean to detect directed cycles when recursion-state distinction is required; forgetting to start DFS from each unvisited vertex for full-graph coverage; marking nodes too late; assuming DFS gives shortest paths.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### The meaning of a visited state depends on the problem

For connected components in an undirected graph, start DFS from every unvisited vertex; each new start identifies one component. For reachability from a single source, one traversal is sufficient. For directed-cycle detection, a single boolean visited flag is not enough: use three states—unvisited, active on the current recursion path, and fully processed. An edge to an active vertex is a back edge and proves a directed cycle; an edge to a fully processed vertex does not by itself prove one.

With adjacency lists, DFS is O(V+E) because each vertex is entered once and each adjacency entry is examined once. Recursive DFS uses O(h) call-stack depth, which can become O(V) on a long chain. An iterative stack avoids call-stack exhaustion, but reproducing recursive finishing order may require explicit iterator/frame state rather than simply pushing all neighbors. For undirected cycle detection, the parent edge must be distinguished from a genuine back edge; parallel edges may require edge identifiers rather than only parent vertex identifiers.

### State the graph assumptions

A DFS traversal does not find shortest paths in an unweighted graph; BFS is the appropriate method for that objective. Directed and undirected graphs also have different component and cycle definitions. Test an empty graph, isolated vertices, self-loops, parallel edges, disconnected components, a long chain and cross edges between already completed branches.
