<!-- status: DRAFT | topic: counting-radix-sort -->

# Why must each digit pass in LSD radix sort be stable?

**Status:** DRAFT

## Short answer

After sorting by lower-order digits, a later pass must order by the next digit while preserving the order already established among equal current digits. Stability retains the lower-digit ordering and makes the final result correctly ordered by the full key.

## Detailed discussion

After sorting by lower-order digits, a later pass must order by the next digit while preserving the order already established among equal current digits. Stability retains the lower-digit ordering and makes the final result correctly ordered by the full key.

Core reasoning: Comparison sorting has an Ω(n log n) lower bound in the general comparison model. Counting sort avoids pairwise comparisons when keys are integers in a manageable range: it counts occurrences, computes cumulative positions, and places records into output. Radix sort processes keys digit by digit; each digit pass must be stable so earlier, less-significant digit ordering is preserved.

Trade-offs and limits: k is the key-range size, d the number of digits, and b the digit base. If k is much larger than n, counting sort can be wasteful. Negative values and variable-length strings need explicit normalization or a suitable digit/key mapping.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

When is counting sort inefficient? How do negative keys change radix-sort preprocessing?
