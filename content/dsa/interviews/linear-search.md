<!-- status: DRAFT | topic: linear-search -->

# When is linear search preferable to sorting and binary search?

**Status:** DRAFT

## Short answer

Linear search is often best for a small or one-off unsorted collection, a streaming input, or data where preserving order and avoiding preprocessing matter. Sorting only pays off when its cost can be reused across enough searches or is otherwise required.

## Detailed discussion

Linear search is often best for a small or one-off unsorted collection, a streaming input, or data where preserving order and avoiding preprocessing matter. Sorting only pays off when its cost can be reused across enough searches or is otherwise required.

Core reasoning: Linear search checks each element until it finds a match or reaches the end. It works on unsorted collections and can preserve the first occurrence by scanning from left to right and returning immediately. If the target is absent, every element must be examined in the comparison model because an unseen position could contain it.

Trade-offs and limits: Linear search is often the correct choice for small, unsorted data or one-off searches. If many searches will be performed, sorting or an index may amortize its preprocessing cost.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

What are best-, average- and worst-case comparisons? How do duplicate policies affect first-match search?
