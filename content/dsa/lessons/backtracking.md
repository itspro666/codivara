<!-- status: DRAFT | topic: backtracking | level: INTERMEDIATE | source_review: PENDING -->

# Backtracking — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — recursive algorithms and problem-solving paradigms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 1: How to solve an algorithmic problem; Lecture 15: Recursive Algorithms (verify exact note sections)

# Backtracking

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Backtracking is a systematic depth-first search over decisions. A recursive call represents a partial solution. At each level, the algorithm enumerates choices that are legal from the current state, applies one choice, explores the resulting state, and then restores the state before trying another choice. The central distinction from plain brute force is pruning: a partial state that cannot lead to a valid complete answer is rejected before exploring its descendants.

## Algorithm or data-structure workflow

1. Define the state that describes the decisions already made. 2. Define the next set of candidate choices. 3. Reject choices that immediately violate a constraint. 4. Apply a legal choice and recurse. 5. Undo the exact state changes before examining the next choice. 6. Recognize a complete state and either record it or stop when only one answer is needed.

## Correctness invariant

At the entry to every recursive call, the mutable state must describe exactly the decisions on the current root-to-node search path. After a branch returns, the state must be restored to the value it had before that branch.

## Worked trace

For subsets of [A, B], the first decision branches into include A and exclude A. Each branch then makes the corresponding decision for B. The four leaves represent {}, {B}, {A}, and {A, B}; no leaf is duplicated because every input position has exactly one include/exclude decision.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for an immediately accepted or rejected state (excluding input setup) |
| Average / expected time | Depends on branching and pruning effectiveness; no general distribution-free bound |
| Worst-case time | O(b^d) search nodes for branching factor b and depth d; often exponential |
| Auxiliary space | O(d) recursion/state space excluding stored answers; O(number of answers × answer size) when all solutions are retained |

The complexity is problem-specific. Pruning reduces explored nodes but does not change the worst-case exponential bound unless additional structure is proved.

## Common mistakes and edge cases

Forgetting to undo a mutation; returning after the first solution when all solutions are required; pruning with a condition that is not logically safe; overlooking duplicate choices when input values repeat.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Model the search tree before writing recursion

A backtracking state should contain only the decisions needed to determine which choices remain legal. For a permutation builder, the state can be the current prefix plus a used-position set. At depth k, the prefix has k distinct input positions; choosing an unused position extends it to depth k+1. When the call returns, remove that exact choice and restore the used flag. This apply–recurse–undo sequence is the implementation of the path invariant, not optional cleanup. A `try/finally`-style restoration pattern is useful when a branch can exit early or raise an error.

For subsets, every position has two decisions, include or exclude, so n input positions produce 2ⁿ leaves. For permutations of n distinct items, the leaves number n!, before accounting for the cost of copying each output. Pruning can reduce the visited portion of the tree, but unless a bound proves stronger, the worst-case search remains exponential. If only one solution is needed, stop only after the result is propagated deliberately; if all solutions are required, an early return silently loses valid answers.

### Safe pruning and duplicate handling

A branch may be pruned only when its partial state cannot lead to a valid solution. In a sum-search problem with all remaining values nonnegative, a partial sum already above the target cannot recover; that argument is invalid when negative values remain possible. For repeated values, sorting and skipping an equal value at the same recursion depth can avoid duplicate combinations, but skipping across different depths can remove legitimate solutions. Test no choices, one choice, repeated values, no solution, multiple solutions and constraints near the recursion-depth limit.
