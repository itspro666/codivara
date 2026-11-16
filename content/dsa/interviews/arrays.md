<!-- status: DRAFT | topic: arrays -->

# Why is indexed access O(1) in an array but insertion in the middle O(n)?

**Status:** DRAFT

## Short answer

An array-backed sequence computes an element address from its base and index, but middle insertion generally shifts the suffix to preserve order.

## Detailed discussion

For a contiguous array with element width w and base address b, the address of index i is computed as b + i·w. The calculation does not depend on the number of elements, which explains O(1) indexed access under the usual fixed-width memory model. Inserting at index i while preserving order shifts each later element one position, so the work is proportional to n-i and is O(n) in the worst case.

A dynamic array usually reserves spare capacity. Appending into unused capacity is O(1); when capacity is exhausted, a resize allocates a larger block and copies the old elements. With geometric growth, the total copies across m appends form a geometric series, giving O(m) total work and O(1) amortized cost per append.

**When to choose another structure:** A linked list can insert or delete in O(1) once the relevant node/link is known, but locating an index remains O(n), and pointer chasing has poorer locality.

**Common mistake:** Quoting O(1) append as a worst-case guarantee or ignoring the cost of finding the insertion position.


## Follow-up prompts

What does amortized append mean? When would a linked list be preferable?
