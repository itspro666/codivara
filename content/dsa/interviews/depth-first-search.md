<!-- status: DRAFT | topic: depth-first-search -->

# How do you detect a directed cycle using DFS?

**Status:** DRAFT

## Short answer

Use three states: unvisited, active in the current recursion path, and finished. An edge to an active vertex is a back edge and proves a directed cycle. An edge to a finished vertex is not sufficient on its own.

## Detailed discussion

Use three states: unvisited, active in the current recursion path, and finished. An edge to an active vertex is a back edge and proves a directed cycle. An edge to a finished vertex is not sufficient on its own.

Core reasoning: Depth-first search (DFS) explores as far as possible along one route before backtracking. It can be written recursively or with an explicit stack. A visited marker prevents repeatedly exploring cycles. DFS supports connected-component discovery, reachability, cycle detection, topological sorting and many structural analyses of graphs.

Trade-offs and limits: DFS traversal order depends on neighbor ordering. Recursive depth can reach V, so an explicit stack may be safer for very deep graphs or constrained language stacks.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why is a single visited boolean insufficient for this cycle test? How can you avoid recursion-depth limits?
