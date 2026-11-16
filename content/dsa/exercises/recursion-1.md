<!-- status: DRAFT | machine_io_candidate: true | topic: recursion | difficulty: BEGINNER -->

# Recursive array sum

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Compute the sum of an integer array recursively without changing the input.

## Constraints

An empty array sums to zero.

## Example description

Input [4, 2, 7] returns 13.


## Input format

Read n followed by n signed 32-bit integers. n may be zero.

## Output format

Print the recursive sum.

## Sample input

```text
5
1 -2 3 4 5
```

## Expected sample output

```text
11
```


## Correctness, proof, and edge-case walkthrough (V27)

Choose a clear recursive state: `sumFrom(i)` returns the sum of the suffix beginning at index `i`. The base case is `i == n`, which returns zero for the empty suffix. For `i < n`, return `a[i] + sumFrom(i+1)`. Correctness follows by induction on the suffix length. The empty suffix has the correct sum zero. Assuming `sumFrom(i+1)` returns the sum of all values after position `i`, adding `a[i]` returns the sum of the entire suffix from `i`. Therefore `sumFrom(0)` is the array sum.

The base case must be reached before indexing `a[i]`; otherwise an empty array reads past the end. Avoid changing the input or advancing a shared global index in ways that make repeated calls hard to reason about. If the language has a relatively small call stack, a recursive solution at very large `n` may overflow even though its mathematical complexity is linear; this exercise explicitly asks for recursion, so document the runtime's stack limitation and keep the accepted constraint consistent with it. Use a 64-bit result if the maximum possible sum exceeds 32-bit range.

**Boundary review.** Test `n=0` (result zero), one positive value, one negative value, mixed signs that cancel, repeated values, and large magnitudes. Ensure the sum uses every element exactly once.

**Complexity.** There is one recursive call per element plus the base call, so time is `O(n)` and recursion-stack space is `O(n)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use the empty suffix as the base case.
2. Add the first value to the recursive sum of the remaining suffix.

## Guided solution (DRAFT)

There is one call per element, so time is O(n) and call-stack space is O(n).
