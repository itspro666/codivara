<!-- status: DRAFT | topic: topological-sort -->

# What does a topological ordering tell you, and when does one exist?

**Status:** DRAFT

## Short answer

It is a linear order of a directed graph's vertices in which every edge points forward. Such an order exists exactly when the directed graph is acyclic. A graph can have more than one valid order.

## Detailed discussion

It is a linear order of a directed graph's vertices in which every edge points forward. Such an order exists exactly when the directed graph is acyclic. A graph can have more than one valid order.

Core reasoning: A topological ordering exists only for a directed acyclic graph (DAG). For every edge u→v, u must appear before v. Kahn's algorithm repeatedly removes a vertex with indegree zero and decreases the indegree of its outgoing neighbors. If fewer than V vertices are output, at least one directed cycle remains. A DFS alternative appends each vertex after all descendants have finished and reverses the finishing order.

Trade-offs and limits: The ordering is not necessarily unique. If a deterministic order is required, a priority queue can choose the smallest eligible vertex, changing the time bound to O((V+E) log V).

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How does Kahn's algorithm detect a cycle? Why might a min-heap be used instead of a queue?
