<!-- status: DRAFT | topic: frequency-counting -->

# When should you use a fixed counter array instead of a hash map?

**Status:** DRAFT

## Short answer

A counter array is attractive when the key domain is small, known and can be mapped to a bounded index. It offers deterministic O(1) updates and predictable memory. A hash map is more flexible when keys are sparse, large or arbitrary.

## Detailed discussion

A counter array is attractive when the key domain is small, known and can be mapped to a bounded index. It offers deterministic O(1) updates and predictable memory. A hash map is more flexible when keys are sparse, large or arbitrary.

Core reasoning: Frequency counting maps each distinct value to the number of times it occurs. If the value domain is small and known, an array of counters can be faster and more compact than a hash map. For a large or unknown domain, a map provides flexible keys. A count map can support duplicate detection, majority checks, grouping, anagram signatures and streaming statistics.

Trade-offs and limits: A map-based frequency pass is expected linear time under suitable hashing. Deterministic ordered maps may add a log u factor. The chosen iteration strategy determines whether output order is stable or deterministic.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How do you preserve first-occurrence order? What assumptions are needed for expected O(1) map updates?
