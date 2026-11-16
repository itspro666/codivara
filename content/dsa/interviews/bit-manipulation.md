<!-- status: DRAFT | topic: bit-manipulation -->

# When is a bit mask a better representation than a boolean array?

**Status:** DRAFT

## Short answer

A fixed-width mask is compact and allows several flags to be combined or tested with word-level bitwise operations. It is especially useful when the number of flags fits in a machine word. For large sets, use a bitset or multiple words and account for operations across those words.

## Detailed discussion

A fixed-width mask is compact and allows several flags to be combined or tested with word-level bitwise operations. It is especially useful when the number of flags fits in a machine word. For large sets, use a bitset or multiple words and account for operations across those words.

Core reasoning: An integer can encode a set of boolean flags by assigning one bit to each item. Bitwise AND tests whether selected bits are set, OR sets bits, XOR toggles bits, and AND with a complemented mask clears bits. For a zero-based bit index k, the mask 1 shifted left by k selects that position. This representation is compact and makes many set operations constant-time when the bit width is fixed.

Trade-offs and limits: The constant-time claim assumes a fixed machine-word width. Large arbitrary-precision integers may require work proportional to the number of stored machine words. Shifts by a negative or out-of-range count are invalid or language-dependent.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Explain x & (x-1). What signed-shift issues vary across programming languages?
