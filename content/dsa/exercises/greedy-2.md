<!-- status: DRAFT | topic: greedy | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Minimum number of platforms

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given train arrival and departure times, find the minimum number of platforms required so no train waits. A departure at time t frees a platform for an arrival at t.

## Input format

First line n; second line n arrival times; third line n departure times, all HHMM integers.

## Output format

Print the required platform count.

## Constraints

1 ≤ n ≤ 2×10^5.

## Sample input

```text
6
900 940 950 1100 1500 1800
910 1200 1120 1130 1900 2000
```

## Expected sample output

```text
3

```

## Hints

1. Sort arrival and departure arrays separately.
2. At equal times, process departure before arrival because the statement frees a platform at t.

## Guided solution (DRAFT)

Sort both arrays. Walk through them with i and j. If the next arrival occurs before the next departure, allocate a platform and advance i; otherwise release a platform and advance j. Track the maximum active count. The equality rule follows the problem's explicit boundary semantics.

**Time complexity:** O(n log n).  
**Auxiliary space:** O(n) for the sorted arrays; O(1) sweep state.


## Correctness, proof, and edge-case walkthrough (V29)

Sort arrival times and departure times independently. Maintain `i` for the next arrival, `j` for the next departure, and `active` for trains currently occupying platforms. If the next arrival is strictly earlier than the next departure, a train arrives before any platform is released, so increment `active`, update the maximum, and advance `i`. Otherwise process the departure first: decrement `active` and advance `j`. The `otherwise` branch deliberately includes equality because the statement says a departure at time `t` frees a platform for an arrival at time `t`. The maximum active count is exactly the minimum number of platforms needed: it is a lower bound at the busiest instant, and allocating that many platforms always accommodates the sweep.

Parse HHMM as a comparable time-of-day integer only under the same-day convention in the prompt. The exercise does not define overnight departures; do not invent wrap-around semantics. For valid train intervals, a departure should not precede its own arrival. Equal-time arrivals and departures require the stated departure-first ordering. If all trains share a time boundary, the event order prevents counting a just-freed platform twice.

**Boundary review.** Test one train, all non-overlapping trains, all simultaneous arrivals, departure equal to a later arrival, multiple trains with identical arrival/departure times, sorted and reverse-sorted arrays, and the maximum `n`. Confirm the running count never becomes negative for valid intervals.

**Complexity.** Sorting both arrays costs `O(n log n)` time; the two-pointer sweep is `O(n)`. The sorted arrays use `O(n)` storage, or can be sorted in place if the parser already provides mutable arrays.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
