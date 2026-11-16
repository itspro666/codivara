<!-- status: DRAFT | topic: bit-manipulation | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Single number among pairs

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Every integer in the input appears exactly twice except one integer that appears once. Find the unique value.

## Input format

First line n; second line contains n integers.

## Output format

Print the value that appears once.

## Constraints

1 ≤ n ≤ 2×10^5; n is odd; values are signed 32-bit integers.

## Sample input

```text
5
4 1 2 1 2
```

## Expected sample output

```text
4

```

## Hints

1. XOR is associative and commutative.
2. x XOR x is zero; x XOR 0 is x.

## Guided solution (DRAFT)

XOR all values. Every paired value cancels and the unpaired value remains. The algorithm needs no map and uses constant auxiliary storage. The input guarantee is essential; otherwise XOR alone cannot identify arbitrary frequency patterns.

**Time complexity:** O(n).  
**Auxiliary space:** O(1) auxiliary.


## Correctness, proof, and edge-case walkthrough (V28)

XOR is associative and commutative, `x XOR x = 0`, and `x XOR 0 = x`. Reordering the XOR of the full array groups each repeated pair together; each pair cancels to zero, leaving only the value that appears once. The result does not depend on input order and no sorting or frequency map is required. This proof relies completely on the input promise that every other integer appears exactly twice and exactly one appears once; XOR does not solve arbitrary frequency distributions.

The operands are signed 32-bit integers. Bitwise XOR preserves the bit pattern, including the sign bit, so the final bit pattern represents the unique signed integer under the language's documented two's-complement integer representation. Use a type with at least 32 bits and avoid converting through floating point. The `n` constraint says it is odd, consistent with one singleton plus an even number of paired elements.

**Boundary review.** Check a one-element input, a negative singleton, a zero singleton, a repeated pair of negative values, and values containing the top bit. Include a permuted ordering to ensure the result does not depend on adjacent pairs. The problem's validity guarantee should be treated as an input assumption, not as something XOR verifies.

**Complexity.** One pass XORs `n` values, giving `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
