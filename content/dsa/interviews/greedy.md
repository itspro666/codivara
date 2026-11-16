<!-- status: DRAFT | topic: greedy -->

# Why is choosing the locally best option not enough to prove a greedy algorithm correct?

**Status:** DRAFT

## Short answer

A local rule can make a choice that blocks a globally optimal solution. A proof such as an exchange argument or stays-ahead argument must show that some optimal solution can be transformed to include the greedy choice without worsening the objective.

## Detailed discussion

A local rule can make a choice that blocks a globally optimal solution. A proof such as an exchange argument or stays-ahead argument must show that some optimal solution can be transformed to include the greedy choice without worsening the objective.

Core reasoning: A greedy algorithm commits to a locally best-looking choice and continues without revisiting earlier decisions. Its speed can be attractive, but a plausible local rule is not a proof. Correct greedy methods commonly rely on an exchange argument, a cut property, or a stays-ahead invariant. The proof must connect each local choice to the existence of an optimal solution that contains that choice.

Trade-offs and limits: The interval-scheduling rule is not a universal rule for weighted interval selection. Weighted variants require dynamic programming. A greedy algorithm must include its assumptions and proof, not only an example.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why does earliest-finish-time solve unweighted interval scheduling but not its weighted version?
