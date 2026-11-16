<!-- status: DRAFT | topic: binary-search -->

# What invariant does binary search maintain?

**Status:** DRAFT

## Short answer

The target, if present, remains within the active sorted interval. Every iteration shrinks that interval while preserving the possibility of finding the target.

## Detailed discussion

Binary search is correct because the input is sorted and each comparison lets the algorithm discard a region that cannot contain the answer. With a half-open interval [low, high), the loop invariant is that any valid target occurrence not yet ruled out lies inside that interval. The midpoint is chosen without overflowing the sum in fixed-width languages, commonly as low + (high-low)/2.

For an exact search, equality may return immediately. To find the first occurrence, use a lower-bound variant: when a[mid] is at least the target, move high to mid; otherwise move low to mid+1. At termination, low is the first position whose value is not less than the target, and a final bounds/equality check determines whether it is present.

The time is O(log n) and auxiliary space is O(1) for an iterative implementation. The structure must support efficient indexed access; binary search over a linked list loses its usual efficiency because reaching each midpoint is not O(1).

**Common mistake:** Updating bounds inconsistently and causing an infinite loop, or applying binary search when the required monotonic ordering is absent.


## Follow-up prompts

How do you modify binary search to find the first occurrence? Why is sorted random-access input important?
