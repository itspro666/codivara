<!-- status: DRAFT | topic: binary-search | level: BEGINNER -->

# Binary Search and Bounds — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Algorithm analysis and searching

# Binary search and bounds

Binary search works on a sorted sequence with efficient random access. Each comparison determines which half of the current interval can still contain the target. The interval size is halved each iteration, producing O(log n) worst-case comparisons and O(1) auxiliary space for the iterative form.

## Use a clear interval convention
A half-open interval `[low, high)` is often convenient: `low` is included and `high` is excluded. While `low < high`, compute a midpoint, compare the middle value, and move one boundary so the remaining interval is strictly smaller. Avoid midpoint overflow in fixed-width integer languages by using `low + (high - low) / 2`.

## Search vs lower bound
A regular search may return any matching duplicate. A lower-bound search finds the first position whose value is not less than the target. State which behavior the problem requires.

## Preconditions
The sequence must be sorted under the same comparison relation used by the search. Binary search on a linked list does not generally deliver O(log n) time because reaching the middle is not constant time.

## Practice prompt
Find the first occurrence of a target in a sorted array that may contain duplicates. Test empty input, all-equal values, and targets below or above the range.

## Advanced reasoning workshop (V23)

### Make the interval invariant explicit

A safe lower-bound search can use a half-open interval [lo, hi). At every iteration, the first possible answer is inside this interval; positions before lo are known to be too small, and positions at or after hi are known to satisfy the lower-bound condition or lie beyond the search domain. Choose mid = lo + (hi - lo) // 2. If a[mid] is smaller than the target, set lo = mid + 1. Otherwise set hi = mid. The interval strictly shrinks, so the loop terminates. When lo == hi, that position is the first index whose value is at least the target, or n if no such position exists.

This formulation handles an empty array naturally: [0,0) is already finished. It also handles duplicates because the equality branch continues searching left rather than returning an arbitrary matching position. Ordinary membership search and lower bound are related but different contracts; the caller must decide whether it needs any match, the first match, or an insertion position.

### Correctness and implementation checks

The sorted-order precondition is essential. Test an empty sequence, one item, target below the minimum, target above the maximum, all-equal values, and a duplicate run spanning the midpoint. Avoid computing (lo+hi)//2 in fixed-width integer environments if the sum might overflow. A loop using hi=mid instead of hi=mid−1 must use the half-open invariant consistently; mixing interval conventions is a common source of infinite loops.
