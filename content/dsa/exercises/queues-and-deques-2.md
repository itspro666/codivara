<!-- status: DRAFT | machine_io_candidate: true | topic: queues-and-deques | difficulty: INTERMEDIATE -->

# First in a stream that is not repeated

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

After each incoming lowercase letter, report the earliest character seen exactly once, or # if none exists.

## Constraints

The stream contains lowercase English letters.

## Example description

Stream 'aabc' produces 'a#bb'.


## Input format

Read one non-empty line containing lowercase English letters.

## Output format

After each incoming character, print the earliest character whose frequency in the prefix is exactly one, or # if none exists. Separate answers with one space.

## Sample input

```text
aabc
```

## Expected sample output

```text
a # b b
```


## Correctness, proof, and edge-case walkthrough (V30)

Keep a FIFO queue of characters that have appeared but may still be the first unique character, plus a frequency count for each of the 26 lowercase letters. When a character arrives, increment its count and append it to the queue. While the queue front has a count greater than one, remove it: it can never become unique again because frequencies only increase. After this cleanup, the queue front, if present, is exactly the earliest character in arrival order whose frequency is one; otherwise output `#`. This invariant is preserved after every prefix of the stream.

Do not remove a character merely because it is not currently at the front; a later character may become the first unique character after earlier candidates repeat. A frequency table alone cannot preserve arrival order. The stream is lowercase English and non-empty according to the contract, so a 26-entry array is sufficient; reject other characters rather than indexing outside it. Output contains one answer per input character, separated by single spaces.

**Boundary review.** Test one character, all distinct, all identical, the first character repeating, no unique character at several consecutive steps, a later character becoming first unique, and a long stream with repeated letters. For `aabc`, the per-prefix answers are `a`, `#`, `b`, `b`.

**Complexity.** Each character is inserted once and removed at most once: `O(n)` time and `O(min(n,26))` queue/frequency space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Keep a frequency count and a queue of candidate characters.
2. Remove queue-front characters while their count is greater than one.

## Guided solution (DRAFT)

Each character enters and leaves the queue at most once. Time is O(n) and auxiliary space is O(alphabet size).
