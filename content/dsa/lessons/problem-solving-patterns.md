<!-- status: DRAFT | topic: problem-solving-patterns | level: INTERMEDIATE | source_review: PENDING -->

# Problem-Solving Patterns — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — How to solve an algorithmic problem](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 1: How to Solve an Algorithms Problem; course problem-solving sessions (verify exact note sections)

# Problem-Solving Patterns

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A useful problem-solving process converts a natural-language prompt into a precise model: inputs, outputs, constraints, and edge cases. Then compare candidate approaches. A hash map may turn repeated membership checks into expected constant-time lookups; two pointers exploit sorted order; sliding windows exploit a contiguous interval and a valid monotonic condition; prefix sums transform range aggregates. The pattern is justified by its preconditions, not by a keyword match.

## Algorithm or data-structure workflow

1. Restate the input and required output. 2. Write the smallest and largest valid cases. 3. Estimate the required complexity from constraints. 4. Identify structure such as sorted order, contiguity, repeated keys, or graph relationships. 5. Propose a pattern and state why its invariant holds. 6. Test duplicates, negative values, empty data and boundary positions before coding.

## Correctness invariant

The chosen pattern's invariant must remain true after each update and must imply that no valid candidate is lost or counted incorrectly.

## Worked trace

For a sorted array and target sum, two pointers begin at the endpoints. If the sum is too small, moving the left pointer is the only move that can increase the sum without revisiting discarded pairs; if too large, move the right pointer.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | Depends on the problem; selecting a pattern itself is not an algorithmic complexity |
| Average / expected time | Depends on the chosen data structure, input model and assumptions |
| Worst-case time | Must be derived from the final algorithm, including sorting/preprocessing |
| Auxiliary space | Depends on whether the pattern stores a map, prefix array, recursion state or auxiliary structure |

A recognizable pattern is a hypothesis. Validate the required precondition (such as sorted input or non-negative values for a shrinking sum window) and prove the move safe.

## Common mistakes and edge cases

Applying a sliding window to negative values without proof; forgetting sorting cost; optimizing before understanding the constraints; testing only the sample input; confusing an expected hash-map bound with a deterministic worst-case guarantee.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### Select a pattern from the constraint, not the label

Common patterns include two pointers, sliding windows, prefix sums, hash maps, sorting plus scanning, binary search on an answer, and monotonic stacks. The same statement may fit several patterns; compare their preconditions and total cost. A fixed-width window has a known number of elements. A variable sliding window usually relies on a monotone condition—such as nonnegative values for a sum threshold—so that moving the left boundary cannot make a previously invalid window valid in an uncontrolled way. With negative values, prefix-sum/hash-map methods may be necessary.

For binary search on an answer, the feasibility predicate must be monotone: once a candidate is feasible, all candidates on one side must also be feasible (or the reverse). Prove this property before searching. Sorting may simplify a scan but costs O(n log n) and can destroy original index order; preserve original indices when the output depends on them. A hash map often trades O(n) additional space for expected O(n) time.

### Turn pattern recognition into a proof

Write down the invariant maintained by the moving pointers, window, map or stack. State which condition causes each update and why no valid solution is discarded. Then analyze sorting, preprocessing, query processing and output construction together. Test the smallest input, duplicates, all-equal values, sorted/reverse order, negative values, boundary target and adversarial cases that violate an unstated precondition.
