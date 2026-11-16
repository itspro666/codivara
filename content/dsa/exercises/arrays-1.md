<!-- status: DRAFT | machine_io_candidate: true | topic: arrays | difficulty: BEGINNER -->

# Find the maximum

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return the largest integer in a non-empty array. Define the behavior for an empty array rather than silently returning an arbitrary value.

## Constraints

1 <= length <= 100000; values are signed 32-bit integers.

## Example description

Input [8, 3, 11, 5] returns 11.


## Input format

Read n followed by n signed 32-bit integers.

## Output format

Print the maximum value.

## Sample input

```text
5
8 3 11 5 -2
```

## Expected sample output

```text
11
```


## Correctness, proof, and edge-case walkthrough (V27)

**Loop invariant.** Immediately before processing position `i`, `best` is the maximum of the already-processed non-empty prefix `a[0..i)`. Initialize `best = a[0]`; this makes the invariant true before the scan starts and avoids inventing a sentinel that might be smaller than every legal signed 32-bit value. For each remaining value, replacing `best` exactly when the new value is greater preserves the invariant. After the last position, the processed prefix is the whole array, so `best` is the required maximum.

**Why common alternatives fail.** Initializing to zero is wrong when every element is negative. Sorting first changes the task from a linear scan to an unnecessary `O(n log n)` operation. Converting to a set is unnecessary and can obscure the fact that duplicates are harmless: equal values simply leave `best` unchanged.

**Trace.** For `[-9, -4, -7, -12]`, the candidate changes `-9 → -4` and then remains `-4`; no zero sentinel is involved.

**Boundary review.** Verify one element, all-negative values, repeated maxima, values at both signed 32-bit limits, and the largest permitted `n`. The non-empty input constraint is essential; an empty input needs a separately specified result rather than an arbitrary number. Use an integer type that represents the full input domain.

**Complexity proof.** Each element is inspected once, so time is `O(n)`; only the current candidate and loop index are stored, so auxiliary space is `O(1)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Initialize the candidate from the first element.
2. Scan the remaining elements and replace the candidate when a larger value appears.

## Guided solution (DRAFT)

A single pass is sufficient. Time is O(n), and the scan uses O(1) auxiliary space.
