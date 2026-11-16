<!-- status: DRAFT | topic: dynamic-programming -->

# How do you design a DP state rather than just write a recurrence?

**Status:** DRAFT

## Short answer

Define exactly what the state represents and which information is needed to make future choices independent of earlier history. Then derive transitions from legal choices, add base cases and choose an evaluation order that computes dependencies first.

## Detailed discussion

Define exactly what the state represents and which information is needed to make future choices independent of earlier history. Then derive transitions from legal choices, add base cases and choose an evaluation order that computes dependencies first.

Core reasoning: Dynamic programming (DP) is useful when a problem has optimal substructure and overlapping subproblems. The design starts with a precise state: what information is sufficient to describe a smaller problem? A recurrence expresses a state's answer using smaller states. Memoization evaluates states on demand; tabulation evaluates them in an order where dependencies are already available.

Trade-offs and limits: DP is not automatically polynomial: the number of states may be exponential, and a numeric capacity dimension can make a pseudo-polynomial algorithm. Document state count, transitions and memory separately.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

What is pseudo-polynomial time? When can a DP table be compressed to fewer dimensions?
