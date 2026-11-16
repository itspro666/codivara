<!-- status: DRAFT | topic: arrays | level: BEGINNER -->

# Arrays and Dynamic Arrays — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [Open Data Structures](https://opendatastructures.org/)  
**Section to verify:** Sequences, array-based lists, and array implementations

# Arrays and dynamic arrays

## Mental model
An array stores a sequence whose elements are addressed by position. In a conventional contiguous array, the address of an element can be calculated from the base address and its index, which is why indexed access is constant time. A dynamic array adds a size and capacity policy so it can grow when needed.

## Core operations
- Read or write at a valid index: O(1).
- Scan for a value: O(n).
- Insert or remove in the middle: O(n), because later elements may need to shift.
- Append to a dynamic array: amortized O(1), although an individual resize can copy O(n) elements.

The word **amortized** matters: it describes the average cost over a sequence of operations, not a guarantee that every append takes constant time. Implementations differ in capacity growth policy.

## When arrays fit
Use arrays when indexing, iteration, compact storage, or cache-friendly scans are important. Consider a linked structure when frequent insertion near a known node matters more than random access.

## Boundary conditions
Check empty arrays, a single element, first and last indices, duplicate values, and invalid indices. In languages with bounds checks, invalid indexing may throw; in lower-level languages, invalid access can be undefined behavior.

## Practice prompt
Given a list of integers, return the largest value. Decide what the function should do for an empty input before writing the loop.

## Advanced reasoning workshop (V23)

### Why dynamic-array append is amortized constant time

Assume a dynamic array doubles its capacity whenever it becomes full. Most appends write one element. When a resize occurs, the implementation copies all existing elements into a larger buffer. Across n appends, the copied-element counts are bounded by a geometric series such as 1 + 2 + 4 + … + n, which is less than 2n for a power-of-two capacity sequence. The total work across n appends is therefore Θ(n), giving amortized Θ(1) work per append. One particular append can still cost Θ(n); amortized analysis is a sequence guarantee, not a per-operation worst-case guarantee.

### Choosing the operation model

Indexed access is Θ(1) under the usual array-address model. Searching an unsorted array is Θ(n). Inserting at position i generally shifts n−i elements, so it is Θ(n−i), with Θ(n) worst case. Removing an item has the same suffix-shifting issue. A linked list can change links in Θ(1) once the node is known, but finding that node is still Θ(n), and each node adds allocation and pointer overhead.

Before implementing an array algorithm, decide how empty input is handled, whether indices are zero-based, whether duplicates matter, and whether sums can overflow the chosen numeric type. For repeated range queries, prefix sums can reduce each static range-sum query to Θ(1) after Θ(n) preprocessing; frequent updates usually need a different structure.
