<!-- status: DRAFT | topic: dynamic-programming | level: ADVANCED | source_review: PENDING -->

# Dynamic Programming — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Dynamic Programming; CP-Algorithms — Introduction to Dynamic Programming](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)  
**Section to verify:** State definition, transitions, memoization and bottom-up tabulation; cross-check with MIT Lectures 15–18

# Dynamic Programming

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Dynamic programming (DP) is useful when a problem has optimal substructure and overlapping subproblems. The design starts with a precise state: what information is sufficient to describe a smaller problem? A recurrence expresses a state's answer using smaller states. Memoization evaluates states on demand; tabulation evaluates them in an order where dependencies are already available.

## Algorithm or data-structure workflow

1. Define the state and what its value means. 2. Write a recurrence from valid choices. 3. State base cases. 4. Establish a dependency order. 5. Compute each reachable state once. 6. Recover a solution separately if the problem asks for the actual decisions, not only the optimal value.

## Correctness invariant

When a state is computed, every state it depends on has already been computed correctly. The state definition must include every piece of information that can affect future choices.

## Worked trace

For ways to climb n steps using 1 or 2 steps, dp[0]=1, dp[1]=1, and dp[n]=dp[n-1]+dp[n-2]. For n=4, the values are 1, 1, 2, 3, 5.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for a base state |
| Average / expected time | O(number of reachable states × transition work per state) |
| Worst-case time | O(S × T), where S is the number of states and T is the transition work |
| Auxiliary space | O(S) for a full table; can be reduced when only a bounded set of previous states is needed |

DP is not automatically polynomial: the number of states may be exponential, and a numeric capacity dimension can make a pseudo-polynomial algorithm. Document state count, transitions and memory separately.

## Common mistakes and edge cases

Defining an incomplete state; missing base cases; iterating in an order that reads uncomputed states; mixing 0-based and 1-based interpretations; assuming a greedy choice is equivalent to DP without proof.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Derive a DP from a state definition

A dynamic-programming solution starts by defining exactly what a state means. For example, `dp[i]` might be the minimum cost to reach position i, while `dp[i][j]` might be the best result using prefixes of lengths i and j. Write the transition in words first: which smaller states can produce this state, and what decision is being considered? Then state base cases, valid index ranges and the order in which dependencies are computed. Every transition must refer to a state that is already known when it is evaluated.

For a prefix DP, an invariant might be “after processing the first i items, dp[i] stores the optimum for precisely that prefix.” This tells you whether the iteration should move forward or backward. In 0/1 knapsack, updating capacity from high to low prevents the same item from being reused during one iteration; an ascending update changes the problem into unbounded knapsack. That loop direction is part of the mathematical recurrence, not a micro-optimization.

### Analyze storage and reconstruction separately

A two-dimensional DP may use O(nm) time and space. If each row depends only on the previous row, rolling arrays can reduce memory to O(m), but the update order must preserve old values. Returning the optimum value is easier than reconstructing the chosen decisions; reconstruction may need parent choices or the full table. DP is useful when subproblems overlap and an optimal solution has optimal substructure, but it is not automatically faster than a greedy or graph algorithm. Test zero-sized dimensions, impossible states, repeated choices, negative values where allowed, and arithmetic overflow in accumulated costs.
