<!-- status: DRAFT | topic: sorting-fundamentals | level: BEGINNER -->

# Sorting Fundamentals — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Lecture calendar: mergesort, heaps, linear-time sorting and lower bounds

# Sorting fundamentals

Sorting rearranges values according to a comparison or key. Before choosing an algorithm, define the ordering, whether equal keys must retain their relative order, whether the input may be modified, and how much extra memory is available.

## Important properties
- **Stable:** equal-key elements keep their original relative order.
- **In-place:** uses a small amount of auxiliary storage, under a stated definition.
- **Adaptive:** can take advantage of existing order in the input.
- **Comparison-based:** learns ordering through comparisons; general comparison sorting has an Ω(n log n) lower bound in the worst case.

## Common algorithms
- Insertion sort: O(n²) average/worst, O(n) best on already sorted input; stable and in-place.
- Merge sort: O(n log n) in all cases; stable; array implementations typically need O(n) auxiliary storage.
- Quicksort: expected O(n log n) with good pivot behavior; worst O(n²); commonly in-place apart from recursion stack and partition details.
- Counting and radix sorts use assumptions about key ranges or digit representation and can run in linear time relative to input plus key-range parameters.

## Production guidance
Prefer the standard library sort unless a measured constraint or specialized key structure justifies a custom algorithm. Standard libraries often combine techniques to handle real-world input patterns.

## Practice prompt
For a list of records sorted by score, explain when stability matters and choose an algorithm that preserves the order of equal-score records.

## Advanced reasoning workshop (V23)

### Properties are part of the sort contract

Stability means that records with equal keys retain their original relative order. In-place describes auxiliary storage, not whether the algorithm mutates the caller's object under every API. Adaptive algorithms can exploit existing order. A comparison sort on arbitrary distinct keys has an Ω(n log n) worst-case comparison lower bound in the comparison model; counting and radix methods avoid that model by using assumptions about key representation or range.

### Select by constraints, not by name recognition

Insertion sort can be useful for small or nearly sorted inputs. Merge sort offers Θ(n log n) worst-case time and stability with a typical Θ(n) auxiliary buffer. Quicksort is often fast in practice, but pivot selection and partition strategy determine behavior; poor partitions can produce Θ(n²) worst-case work. Heap sort gives Θ(n log n) worst-case time with in-place array storage but is not stable in its usual form. Counting sort can be Θ(n+k) for n keys in a bounded range of size k, at the cost of range-dependent storage.

Check whether the records themselves or only keys should be moved, whether stability matters, how duplicates are handled, and whether comparator consistency is guaranteed. Benchmark only after selecting a correct algorithm for the actual key distribution and memory budget.
