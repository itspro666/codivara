<!-- status: DRAFT | topic: prefix-sums | difficulty: ADVANCED | machine_io_candidate: true -->

# Count subarrays with sum K

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Count the number of contiguous subarrays whose sum equals K. Values may be negative, zero or positive.

## Input format

First line n K; second line contains n integers.

## Output format

Print the number of matching subarrays.

## Constraints

0 ≤ n ≤ 2×10^5; answer fits signed 64-bit.

## Sample input

```text
5 3
1 2 -1 2 -1
```

## Expected sample output

```text
3

```

## Hints

1. Maintain a running prefix sum.
2. For current prefix p, prior prefixes equal to p-K form valid starting positions.

## Guided solution (DRAFT)

Start with frequency[0]=1 and prefix=0. For each value x, update prefix+=x, add frequency[prefix-K] to the answer, then increment frequency[prefix]. The order matters: count prior prefixes before inserting the current prefix so an empty subarray is not counted. Negative values make the simple positive-only sliding window invalid.

**Time complexity:** O(n) expected with a hash map.  
**Auxiliary space:** O(n).


## Correctness, proof, and edge-case walkthrough (V30)

Let `prefix[0]=0` and let `prefix[i]` be the sum of the first `i` values. A subarray ending immediately before position `i` has sum `K` exactly when an earlier prefix has value `prefix[i]-K`, because subtracting that earlier prefix removes all preceding elements. Maintain a frequency map of prefix sums already seen. At each position, first add the current prefix to the answer using the frequency of `prefix-K`, then insert the current prefix. Initializing `frequency[0]=1` accounts for subarrays beginning at index zero. Querying before inserting prevents the current prefix from matching itself as a zero-length subarray when `K=0`.

Negative and zero values make a two-pointer sliding window invalid because the running sum is not monotonic. Multiple equal prefix sums represent different start positions, so store counts rather than only the most recent index. Use signed 64-bit prefix sums and answer counts as promised; do not silently narrow intermediate additions or `prefix-K` if the stated value bounds could exceed the chosen type.

**Boundary review.** Test `n=0`, `K=0` with zeros, all-negative values, mixed signs, repeated prefix sums, no matches, all subarrays matching, and a subarray that starts at index zero. Compare with a quadratic brute-force oracle on small random arrays during local verification.

**Complexity.** The scan performs expected constant-time map operations per element: `O(n)` expected time and `O(n)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
