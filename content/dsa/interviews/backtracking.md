<!-- status: DRAFT | topic: backtracking -->

# How is backtracking different from brute-force enumeration?

**Status:** DRAFT

## Short answer

Both can explore a search space, but backtracking maintains partial state and rejects a branch as soon as a constraint proves that no completion of that branch can be valid. This pruning can save substantial work, while the worst-case search may remain exponential.

## Detailed discussion

Both can explore a search space, but backtracking maintains partial state and rejects a branch as soon as a constraint proves that no completion of that branch can be valid. This pruning can save substantial work, while the worst-case search may remain exponential.

Core reasoning: Backtracking is a systematic depth-first search over decisions. A recursive call represents a partial solution. At each level, the algorithm enumerates choices that are legal from the current state, applies one choice, explores the resulting state, and then restores the state before trying another choice. The central distinction from plain brute force is pruning: a partial state that cannot lead to a valid complete answer is rejected before exploring its descendants.

Trade-offs and limits: The complexity is problem-specific. Pruning reduces explored nodes but does not change the worst-case exponential bound unless additional structure is proved.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

What must be restored after a recursive branch? How do you prove a pruning condition is safe?
