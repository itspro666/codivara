<!-- status: DRAFT | topic: problem-solving-patterns -->

# How do constraints help you choose an algorithmic pattern?

**Status:** DRAFT

## Short answer

Constraints estimate the maximum feasible amount of work and memory. Input properties such as sorted order, contiguity, non-negative values or a small key domain determine whether patterns such as two pointers, sliding windows, prefix sums or direct counters are valid.

## Detailed discussion

Constraints estimate the maximum feasible amount of work and memory. Input properties such as sorted order, contiguity, non-negative values or a small key domain determine whether patterns such as two pointers, sliding windows, prefix sums or direct counters are valid.

Core reasoning: A useful problem-solving process converts a natural-language prompt into a precise model: inputs, outputs, constraints, and edge cases. Then compare candidate approaches. A hash map may turn repeated membership checks into expected constant-time lookups; two pointers exploit sorted order; sliding windows exploit a contiguous interval and a valid monotonic condition; prefix sums transform range aggregates. The pattern is justified by its preconditions, not by a keyword match.

Trade-offs and limits: A recognizable pattern is a hypothesis. Validate the required precondition (such as sorted input or non-negative values for a shrinking sum window) and prove the move safe.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

What assumptions must be proved before using a shrinking sliding window? How do you include sorting preprocessing in complexity?
