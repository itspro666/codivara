<!-- status: DRAFT | topic: greedy | level: INTERMEDIATE | source_review: PENDING -->

# Greedy Algorithms — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — algorithmic paradigms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 1: How to solve an algorithmic problem; greedy/incremental approaches (verify exact note sections)

# Greedy Algorithms

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A greedy algorithm commits to a locally best-looking choice and continues without revisiting earlier decisions. Its speed can be attractive, but a plausible local rule is not a proof. Correct greedy methods commonly rely on an exchange argument, a cut property, or a stays-ahead invariant. The proof must connect each local choice to the existence of an optimal solution that contains that choice.

## Algorithm or data-structure workflow

Define the objective and feasibility constraints. State the candidate ordering or local selection rule. Sort or use a priority structure if necessary. Select a candidate only when it remains feasible. Then prove that replacing the first differing choice in an optimal solution with the greedy choice does not make the solution worse.

## Correctness invariant

After each committed choice, the partial greedy solution remains feasible and can be extended to an optimal full solution (as established by the problem-specific proof).

## Worked trace

For maximum non-overlapping intervals, sort by finish time and repeatedly choose the next interval whose start is at or after the last selected finish. The earliest-finishing available interval leaves the most remaining time for later choices.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | Depends on preprocessing; an already ordered single pass can be O(n) |
| Average / expected time | Often O(n log n) when sorting dominates |
| Worst-case time | Often O(n log n) with comparison sorting; the proof and data structure determine the actual bound |
| Auxiliary space | O(1) to O(n), depending on sorting stability, output and auxiliary data |

The interval-scheduling rule is not a universal rule for weighted interval selection. Weighted variants require dynamic programming. A greedy algorithm must include its assumptions and proof, not only an example.

## Common mistakes and edge cases

Choosing a locally largest value without proof; using earliest start instead of earliest finish for unweighted interval scheduling; confusing weighted and unweighted variants; not proving feasibility after each choice.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Turn the greedy claim into an exchange proof

A greedy algorithm needs more than a locally attractive rule. For unweighted interval scheduling, sort by finish time and choose the first interval that does not overlap the last selected one. To justify the choice, take an optimal schedule and compare its first interval with the greedy interval. Since the greedy interval finishes no later, replacing the optimal schedule's first interval with the greedy one leaves at least as much time for every later selected interval. Repeating this exchange yields an optimal schedule that begins with the greedy choice.

A different problem can invalidate the same-looking rule. If intervals have weights/profits, choosing the earliest-finishing interval may sacrifice a high-value compatible interval; weighted interval scheduling is typically solved with dynamic programming. For minimum spanning trees, the cut property provides a different proof: a minimum-weight edge crossing a cut is safe under the theorem's assumptions. Proof techniques are problem-specific.

### Check ties and feasibility

The selection loop must enforce the actual compatibility condition, including whether touching endpoints overlap. Sorting ties should be deterministic if the output must be reproducible, although any tie order may still be optimal for a proven rule. Negative weights, zero-length intervals, equal finish times and infeasible choices can change the details. A useful review method is to search for a tiny counterexample before accepting a greedy heuristic, then state the theorem or exchange argument that rules such counterexamples out.
