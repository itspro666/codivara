<!-- status: DRAFT | topic: bit-manipulation | level: INTERMEDIATE | source_review: PENDING -->

# Bit Manipulation — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Bit manipulation](https://cp-algorithms.com/algebra/bit-manipulation.html)  
**Section to verify:** Binary numbers; bitwise operations; bit masks (verify operator and language-specific semantics)

# Bit Manipulation

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

An integer can encode a set of boolean flags by assigning one bit to each item. Bitwise AND tests whether selected bits are set, OR sets bits, XOR toggles bits, and AND with a complemented mask clears bits. For a zero-based bit index k, the mask 1 shifted left by k selects that position. This representation is compact and makes many set operations constant-time when the bit width is fixed.

## Algorithm or data-structure workflow

To test bit k, evaluate value & (1 << k). To set it, use value | (1 << k). To clear it, use value & ~(1 << k). To toggle it, use value ^ (1 << k). To isolate the lowest set bit in an unsigned two's-complement integer, use x & -x; to clear it, use x & (x - 1). Confirm operand width and signedness in the target language.

## Correctness invariant

A set bit at position k represents exactly the documented flag or set element k. Every operation must preserve the interpretation of all unrelated bits.

## Worked trace

For mask 0101₂, bit 2 and bit 0 are set. Setting bit 1 with OR 0010₂ produces 0111₂. Clearing bit 2 with AND 1011₂ produces 0011₂.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) per fixed-width bit operation |
| Average / expected time | O(1) per fixed-width bit operation |
| Worst-case time | O(1) per fixed-width bit operation; scanning all w bits costs O(w) |
| Auxiliary space | O(1) words for a fixed-width mask; O(n / w) words for a large bitset |

The constant-time claim assumes a fixed machine-word width. Large arbitrary-precision integers may require work proportional to the number of stored machine words. Shifts by a negative or out-of-range count are invalid or language-dependent.

## Common mistakes and edge cases

Using signed shifts without checking language rules; confusing logical and arithmetic right shift; shifting by the type width; assuming integer width is identical across languages; using bit tricks without a stated domain such as non-negative integers.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Masks describe sets of bit positions

For a nonnegative integer x, bit i is set when `(x & (1 << i)) != 0`. Setting a bit uses OR; clearing it uses AND with the complemented mask; toggling it uses XOR. The expression `x & (x - 1)` clears the least significant set bit, so repeated application counts set bits in O(number of set bits) iterations. The least significant set bit can be isolated with `x & -x` under the usual two's-complement integer model.

Bit tricks are bounded by the chosen integer representation. Java `int` is signed 32-bit; Java shifts mask the shift distance, and `>>>` is an unsigned right shift. C++ signed overflow is undefined, and shifting a signed negative value or shifting by an amount at least the width needs special care. JavaScript bitwise operators coerce values to signed 32-bit integers, so they do not directly preserve arbitrary 53-bit safe integers or BigInts; BigInt bitwise operations require BigInt operands. Python integers have arbitrary precision and negative values behave as though they have infinitely many sign-extension bits. State the width and signedness before using complement or high-bit tricks.

### Validate the algebraic precondition

XOR is associative and commutative, and `a XOR a = 0`; this supports finding the unpaired value only when every other value occurs an even number of times and values share the same representation. A bitmask for a subset is compact when the universe is small enough for the machine word or arbitrary-precision type. Test zero, powers of two, all bits set within the stated width, the sign bit, duplicate parity and out-of-range shift positions.
