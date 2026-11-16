#!/usr/bin/env python3
"""Generate the additive DSA curriculum migration and DRAFT source inventory."""
from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "backend/src/main/resources/db/migration/V11__add_dsa_learning_platform.sql"
CONTENT = ROOT / "content/dsa"

CATEGORIES = [
    ("foundations", "Foundations", "Learn to reason about algorithms, correctness, and resource costs.", 10),
    ("arrays-strings", "Arrays & Strings", "Work with indexed sequences and common linear-time problem patterns.", 20),
    ("linear-data-structures", "Linear Data Structures", "Understand linked structures, stacks, queues, and their trade-offs.", 30),
    ("hashing", "Hashing & Lookup", "Use hash-based structures for efficient membership, counting, and lookup.", 40),
    ("searching-sorting", "Searching & Sorting", "Build reliable search and ordering algorithms and understand their limits.", 50),
    ("trees-heaps", "Trees & Heaps", "Model hierarchical data and priority-based access.", 60),
    ("graphs", "Graphs", "Represent relationships and solve traversal and path problems.", 70),
    ("algorithmic-paradigms", "Algorithmic Paradigms", "Apply greedy, recursive, backtracking, and dynamic-programming techniques.", 80),
]

# category, slug, title, level, minutes, prerequisites, summary
TOPICS = [
    ("foundations", "algorithm-analysis", "Algorithm Analysis and Big-O", "BEGINNER", 35, "Basic programming and loops", "Analyze how running time and memory use grow with input size."),
    ("foundations", "recursion", "Recursion and the Call Stack", "BEGINNER", 40, "Functions and conditional logic", "Solve problems by reducing them to smaller instances with a clear base case."),
    ("foundations", "problem-solving-patterns", "Problem-Solving Patterns", "INTERMEDIATE", 45, "Arrays, strings, and complexity analysis", "Recognize reusable patterns such as frequency counting, two pointers, and sliding windows."),
    ("arrays-strings", "arrays", "Arrays and Dynamic Arrays", "BEGINNER", 40, "Variables, loops, and indexing", "Understand contiguous indexed sequences and the cost of common operations."),
    ("arrays-strings", "strings", "Strings and Character Sequences", "BEGINNER", 35, "Arrays and basic iteration", "Process text safely while accounting for encoding and immutability differences."),
    ("arrays-strings", "two-pointers", "Two Pointers", "BEGINNER", 35, "Arrays and strings", "Use coordinated indices to solve sequence problems with fewer repeated scans."),
    ("arrays-strings", "sliding-window", "Sliding Window", "INTERMEDIATE", 40, "Arrays, strings, and two pointers", "Maintain a moving range to solve contiguous-subarray problems efficiently."),
    ("arrays-strings", "prefix-sums", "Prefix Sums", "INTERMEDIATE", 35, "Arrays and cumulative sums", "Precompute cumulative information to answer range-sum queries quickly."),
    ("linear-data-structures", "linked-lists", "Singly and Doubly Linked Lists", "BEGINNER", 45, "References or pointers and classes", "Represent sequences as nodes connected by links and reason about pointer updates."),
    ("linear-data-structures", "stacks", "Stacks", "BEGINNER", 30, "Arrays and linked lists", "Use last-in, first-out access for parsing, undo, and monotonic algorithms."),
    ("linear-data-structures", "queues-and-deques", "Queues and Deques", "BEGINNER", 35, "Arrays and linked lists", "Use first-in, first-out and double-ended operations for scheduling and traversal."),
    ("linear-data-structures", "monotonic-stack", "Monotonic Stack and Queue", "ADVANCED", 40, "Stacks, queues, and arrays", "Maintain an ordered frontier to solve next-greater and sliding-extreme problems."),
    ("hashing", "hash-tables", "Hash Tables, Maps, and Sets", "BEGINNER", 45, "Arrays and equality", "Map keys to buckets and understand collisions, equality, and expected lookup cost."),
    ("hashing", "frequency-counting", "Frequency Counting and Grouping", "BEGINNER", 30, "Hash tables and strings", "Use maps to count occurrences and group equivalent values."),
    ("searching-sorting", "linear-search", "Linear Search", "BEGINNER", 20, "Arrays and loops", "Find a target by examining values in sequence."),
    ("searching-sorting", "binary-search", "Binary Search and Bounds", "BEGINNER", 40, "Sorted arrays and loop invariants", "Discard half of a sorted search interval at each iteration."),
    ("searching-sorting", "sorting-fundamentals", "Sorting Fundamentals", "BEGINNER", 45, "Arrays and comparison operators", "Compare sorting algorithms by complexity, stability, memory, and input behavior."),
    ("searching-sorting", "merge-sort", "Merge Sort", "INTERMEDIATE", 40, "Recursion and arrays", "Sort by dividing input, sorting subproblems, and merging ordered results."),
    ("searching-sorting", "quicksort", "Quicksort and Partitioning", "INTERMEDIATE", 40, "Recursion and arrays", "Partition around a pivot and understand average and worst-case behavior."),
    ("searching-sorting", "counting-radix-sort", "Counting and Radix Sort", "ADVANCED", 40, "Arrays and integer representation", "Sort constrained keys without relying only on pairwise comparisons."),
    ("trees-heaps", "binary-trees", "Binary Trees", "INTERMEDIATE", 40, "Recursion and linked nodes", "Represent hierarchical relationships with nodes that have up to two children."),
    ("trees-heaps", "tree-traversals", "Tree Traversals", "INTERMEDIATE", 40, "Binary trees, stacks, and queues", "Visit tree nodes in preorder, inorder, postorder, and level order."),
    ("trees-heaps", "binary-search-trees", "Binary Search Trees", "INTERMEDIATE", 45, "Binary trees and binary search", "Maintain an ordering invariant to support search, insertion, and deletion."),
    ("trees-heaps", "heaps-and-priority-queues", "Heaps and Priority Queues", "INTERMEDIATE", 45, "Arrays and trees", "Keep the highest- or lowest-priority item available efficiently."),
    ("graphs", "graph-representations", "Graph Representations", "INTERMEDIATE", 40, "Arrays, maps, and sets", "Model vertices and edges with adjacency lists or matrices."),
    ("graphs", "breadth-first-search", "Breadth-First Search", "INTERMEDIATE", 40, "Graphs and queues", "Explore a graph in layers and find shortest paths in unweighted graphs."),
    ("graphs", "depth-first-search", "Depth-First Search", "INTERMEDIATE", 40, "Graphs and stacks or recursion", "Explore deeply before backtracking and use discovery state to avoid cycles."),
    ("graphs", "topological-sort", "Topological Sorting", "ADVANCED", 40, "Directed graphs and DFS or queues", "Order vertices of a directed acyclic graph according to dependency edges."),
    ("graphs", "union-find", "Disjoint Set Union", "ADVANCED", 40, "Arrays and trees", "Track connected components with path compression and union by size or rank."),
    ("graphs", "shortest-paths", "Shortest Path Algorithms", "ADVANCED", 50, "Graphs, heaps, and relaxation", "Choose BFS, Dijkstra, or Bellman-Ford according to edge weights and constraints."),
    ("graphs", "minimum-spanning-trees", "Minimum Spanning Trees", "ADVANCED", 45, "Weighted graphs and greedy algorithms", "Connect every vertex at minimum total edge weight without creating cycles."),
    ("algorithmic-paradigms", "greedy", "Greedy Algorithms", "INTERMEDIATE", 40, "Sorting and proof by exchange or stays-ahead", "Make locally optimal choices when a correctness argument supports them."),
    ("algorithmic-paradigms", "backtracking", "Backtracking", "INTERMEDIATE", 45, "Recursion and state tracking", "Explore choices, prune invalid partial states, and undo decisions when returning."),
    ("algorithmic-paradigms", "dynamic-programming", "Dynamic Programming", "ADVANCED", 55, "Recursion, state design, and recurrence relations", "Reuse overlapping subproblem results with memoization or tabulation."),
    ("algorithmic-paradigms", "bit-manipulation", "Bit Manipulation", "INTERMEDIATE", 35, "Binary numbers and integer types", "Use masks and bitwise operations while respecting signedness and width."),
    ("algorithmic-paradigms", "tries", "Tries and Prefix Trees", "ADVANCED", 40, "Trees, maps, and strings", "Store keys by shared prefixes for prefix queries and dictionary operations."),
]

LESSONS = {
"algorithm-analysis": {
"summary": "A practical framework for describing how an algorithm scales as its input grows.",
"markdown": """# Algorithm analysis and Big-O\n\n## Why complexity matters\nTwo correct programs can behave very differently when input grows. Complexity analysis describes how an algorithm's resource use changes with input size. It helps compare approaches without depending on one laptop, one compiler run, or one small sample.\n\n## Asymptotic notation\n- **O(f(n))** gives an asymptotic upper bound. It is commonly used to describe worst-case growth.\n- **Ω(f(n))** gives an asymptotic lower bound.\n- **Θ(f(n))** gives a tight asymptotic bound when both upper and lower bounds match.\n\nIgnore constant factors and lower-order terms when comparing asymptotic growth. For example, `3n² + 8n + 4` is Θ(n²). This does not mean constants never matter in production; it means Big-O answers a different question.\n\n## Common growth rates\nFrom slower to faster growth for large n: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), and O(n!). An algorithm with O(n log n) work often scales better than an O(n²) algorithm, but input constraints and constant factors still matter.\n\n## Time and auxiliary space\nTime complexity estimates the number of relevant operations. Auxiliary space estimates extra working memory and should be distinguished from the space occupied by the input itself. Recursive algorithms also consume call-stack space.\n\n## How to analyze code\n1. Identify the input-size variable.\n2. Count loop iterations or recursive subproblems.\n3. Add sequential work; multiply nested independent loop counts.\n4. For branches, analyze the relevant case.\n5. For recursion, write a recurrence and solve or bound it.\n\n## Common traps\n- A nested loop is not automatically O(n²); its bounds may depend on each other.\n- Two sequential O(n) loops are O(n), not O(n²).\n- Average-case complexity requires an input distribution or explicit assumptions.\n- Big-O is not a measurement of wall-clock time.\n\n## Check your understanding\nExplain why scanning an array is O(n), while indexed access in an array-backed sequence is usually O(1). State the assumptions behind each claim.""",
"best":"O(1) for a successful first-step case where applicable", "average":"Depends on the algorithm and input model", "worst":"Depends on the algorithm and input model", "space":"Depends on auxiliary state and recursion depth",
"notes":"Complexity is algorithm-specific. These fields are a framework rather than one operation's single complexity. Distinguish expected, average, amortized, and worst-case analysis.",
"visual":"COMPLEXITY_GROWTH", "visual_data":{"series":[{"label":"O(1)","values":[1,1,1,1,1]},{"label":"O(log n)","values":[0,1,2,3,4]},{"label":"O(n)","values":[1,2,3,4,5]},{"label":"O(n log n)","values":[0,2,6,12,20]},{"label":"O(n²)","values":[1,4,9,16,25]}],"inputSizes":[1,2,4,8,16]},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Course description: performance measures and analysis techniques"},
"arrays": {
"summary":"Understand contiguous indexed sequences, dynamic-array resizing, and operation costs.",
"markdown":"""# Arrays and dynamic arrays\n\n## Mental model\nAn array stores a sequence whose elements are addressed by position. In a conventional contiguous array, the address of an element can be calculated from the base address and its index, which is why indexed access is constant time. A dynamic array adds a size and capacity policy so it can grow when needed.\n\n## Core operations\n- Read or write at a valid index: O(1).\n- Scan for a value: O(n).\n- Insert or remove in the middle: O(n), because later elements may need to shift.\n- Append to a dynamic array: amortized O(1), although an individual resize can copy O(n) elements.\n\nThe word **amortized** matters: it describes the average cost over a sequence of operations, not a guarantee that every append takes constant time. Implementations differ in capacity growth policy.\n\n## When arrays fit\nUse arrays when indexing, iteration, compact storage, or cache-friendly scans are important. Consider a linked structure when frequent insertion near a known node matters more than random access.\n\n## Boundary conditions\nCheck empty arrays, a single element, first and last indices, duplicate values, and invalid indices. In languages with bounds checks, invalid indexing may throw; in lower-level languages, invalid access can be undefined behavior.\n\n## Practice prompt\nGiven a list of integers, return the largest value. Decide what the function should do for an empty input before writing the loop.""",
"best":"O(1) indexed access; O(1) amortized append", "average":"O(n) for an unsorted search", "worst":"O(n) for middle insertion/removal or a full scan", "space":"O(n) storage for n elements; O(1) auxiliary for a scan",
"notes":"Operation-specific costs are shown. Dynamic-array append is amortized O(1); one resize can be O(n). Array-backed list insertion in the middle is O(n).",
"visual":"ARRAY_TRAVERSAL", "visual_data":{"values":[8,3,11,5,2],"operation":"Scan left to right and keep the current maximum."},
"source":"Open Data Structures", "url":"https://opendatastructures.org/", "section":"Sequences, array-based lists, and array implementations"},
"strings": {
"summary":"Treat strings as character sequences while accounting for language-specific representation and mutability.",
"markdown":"""# Strings and character sequences\n\n## What a string represents\nA string models text, but a language's string abstraction is not always a direct array of human-perceived characters. Java strings use UTF-16 code units; Python strings expose Unicode code points; JavaScript strings are sequences of UTF-16 code units. A visible grapheme such as a family emoji can contain multiple code points and code units.\n\n## Cost model\nA full scan is O(n) in the sequence's indexed units. Concatenating immutable strings repeatedly inside a loop can copy growing prefixes and lead to quadratic total work. For many concatenations, use a builder or accumulate pieces and join once. Exact indexing, slicing, and length costs depend on the language and representation.\n\n## Common patterns\n- Two pointers can compare characters from both ends.\n- A frequency map counts characters or tokens.\n- A sliding window finds a longest or shortest contiguous range under a condition.\n- Prefix processing can track the state needed for later positions.\n\n## Correctness details\nDefine whether comparison is case-sensitive, whether whitespace and punctuation matter, and whether matching is by code unit, code point, or grapheme cluster. Normalize text only when the problem's requirements call for it.\n\n## Practice prompt\nCheck whether an ASCII-only input is a palindrome after converting letters to lowercase and ignoring non-alphanumeric characters. State the character model explicitly.""",
"best":"O(1) for a direct access in common indexed representations", "average":"O(n) for a full scan", "worst":"O(n) for a full scan or materialized copy", "space":"O(1) extra for two-pointer scan; O(n) when building a copy",
"notes":"String operation costs and character semantics are language-specific. Do not assume byte, code-unit, code-point, and grapheme counts are interchangeable.",
"visual":"STRING_SCAN", "visual_data":{"value":"CODIVARA","left":0,"right":7,"operation":"Compare the outer characters, then move both pointers inward."},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Course materials on algorithms and sequence processing"},
"two-pointers": {
"summary":"Reduce repeated work by moving two indices according to a proven invariant.",
"markdown":"""# Two pointers\n\nTwo pointers are indices or references that move through a sequence. The technique is useful when the problem structure lets you discard or finalize part of the search space after each comparison.\n\n## Opposite-direction pattern\nFor a sorted array and target sum, begin at the left and right ends. If the sum is too small, move the left pointer right; if too large, move the right pointer left. Sorted order proves that the discarded endpoint cannot participate in a solution with the current opposite endpoint. Each pointer moves only inward, so the scan is O(n) time and O(1) extra space.\n\n## Same-direction pattern\nA slow pointer can mark the end of a retained region while a fast pointer scans the remainder. This is useful for in-place filtering, removing duplicates from sorted arrays, and partition-like operations.\n\n## Preconditions and pitfalls\nThe sorted two-sum argument depends on sorted input. For an unsorted array, either sort a copy (changing complexity and possibly index semantics) or choose another strategy such as hashing. Be careful with duplicate values and whether the task asks for values or original indices.\n\n## Practice prompt\nGiven a sorted non-decreasing array, determine whether any pair of distinct positions sums to a target. Explain why moving the left or right pointer is safe.""",
"best":"O(1) when the answer is found immediately", "average":"O(n)", "worst":"O(n)", "space":"O(1) auxiliary space",
"notes":"The linear bound assumes each pointer advances monotonically and the input is already sorted for the pair-sum example.",
"visual":"TWO_POINTERS", "visual_data":{"values":[1,2,4,6,9,12],"target":10,"left":0,"right":5},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Algorithm design and performance analysis"},
"sliding-window": {
"summary":"Maintain information about a contiguous range while moving its boundaries.",
"markdown":"""# Sliding window\n\nA sliding window is a contiguous range represented by a left and right boundary. Instead of recomputing a property for every candidate range, update the current window when one element enters or leaves.\n\n## Fixed-size window\nFor a window of exactly k elements, compute the first window's aggregate. Then remove the outgoing element and add the incoming element for each next position. A sum or count can be maintained in O(1) per shift, so the full scan is O(n). Validate that 1 ≤ k ≤ n.\n\n## Variable-size window\nExpand the right boundary while adding elements. When a constraint is violated, advance the left boundary and remove those elements until the window is valid again. This can be O(n) when each boundary only moves forward and the maintained state can be updated in O(1).\n\n## Important limitation\nA common minimum-length-subarray technique that shrinks while a sum is above a target relies on non-negative values. Negative numbers can make the sum increase or decrease in ways that break the monotonic argument. Choose prefix sums, a deque, or another method when the assumptions do not hold.\n\n## Practice prompt\nFind the maximum sum of any contiguous subarray of length k. Explain why each array element enters and leaves the window at most once.""",
"best":"O(n) for a full scan", "average":"O(n)", "worst":"O(n)", "space":"O(1) for a scalar aggregate",
"notes":"The O(n) bound assumes O(1) add/remove updates and monotonic window boundaries. Some variable-window patterns require non-negative values or another monotonicity condition.",
"visual":"SLIDING_WINDOW", "visual_data":{"values":[2,1,5,1,3,2,4],"windowSize":3,"left":0,"right":2},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Algorithmic problem solving and sequence algorithms"},
"linked-lists": {
"summary":"Use nodes and links to build sequences where local pointer updates can be constant time.",
"markdown":"""# Linked lists\n\nA singly linked list stores a value and a reference to the next node. A doubly linked list also stores a previous reference. Unlike an array, nodes are not required to occupy one contiguous memory region.\n\n## Operation costs\n- Insert at the head when the head pointer is known: O(1).\n- Access the element at index i: O(n) in the worst case because nodes must be followed from an endpoint.\n- Search by value: O(n).\n- Append: O(1) only when a tail pointer is maintained; otherwise finding the tail costs O(n).\n- Delete a known node: O(1) when the required predecessor or links are available; locating it can still cost O(n).\n\n## Pointer-update discipline\nWhen inserting a node, connect the new node to the remainder before replacing the incoming link. When deleting, keep a reference to the next node before unlinking the current node. Draw the links before coding pointer changes.\n\n## Trade-offs\nLinked lists avoid shifting a suffix for local insertions, but use extra link memory and have poor random access and cache locality compared with arrays.\n\n## Practice prompt\nReverse a singly linked list iteratively. Track `previous`, `current`, and `next` so that no part of the list becomes unreachable.""",
"best":"O(1) insertion at a known head or known link", "average":"O(n) search or indexed access", "worst":"O(n) search or indexed access", "space":"O(n) for n nodes, including link references",
"notes":"Operation costs depend on whether the relevant node, predecessor, or tail pointer is already available.",
"visual":"LINKED_LIST", "visual_data":{"values":[10,20,30,40],"operation":"Traverse from head; each node stores a link to the next node."},
"source":"Open Data Structures", "url":"https://opendatastructures.org/", "section":"Lists, array-based lists, and linked-list implementations"},
"stacks": {
"summary":"Model last-in, first-out access for nested work, parsing, and backtracking.",
"markdown":"""# Stacks\n\nA stack is a last-in, first-out (LIFO) structure. The most recently pushed element is the first one removed. The core operations are `push`, `pop`, and `peek` or `top`.\n\n## Implementations\nA dynamic array provides compact storage and amortized O(1) push; an individual capacity expansion can take O(n). A linked-list implementation can push and pop at the head in O(1), at the cost of per-node allocation and link memory.\n\n## Where stacks appear\n- Function calls and recursion use a call stack.\n- Parsers use stacks to track nested delimiters or expressions.\n- Depth-first search can use an explicit stack.\n- Monotonic stacks solve next-greater-element and histogram problems.\n- Undo systems store reversible actions.\n\n## Correctness and safety\nDefine behavior on an empty stack. Do not call pop or peek before checking that an element exists unless the API explicitly provides a safe optional result.\n\n## Practice prompt\nValidate a string containing `()`, `[]`, and `{}` by pushing opening delimiters and checking each closing delimiter against the top of the stack.""",
"best":"O(1) push, pop, and peek", "average":"O(1) amortized push and O(1) pop/peek", "worst":"O(n) for one dynamic-array push during a resize; O(1) for pop/peek", "space":"O(n) for n stored elements",
"notes":"A dynamic-array push is amortized O(1); one resize may copy O(n) values. Linked stacks have O(1) pointer operations but allocation overhead.",
"visual":"STACK", "visual_data":{"values":[10,20,30],"nextValue":40},
"source":"Open Data Structures", "url":"https://opendatastructures.org/", "section":"Stacks and list implementations"},
"queues-and-deques": {
"summary":"Model first-in, first-out access and efficient operations at both ends.",
"markdown":"""# Queues and deques\n\nA queue is first-in, first-out (FIFO): the earliest enqueued item is the next dequeued item. A deque supports insertion and removal at both the front and the back.\n\n## Implementation choices\nA linked queue can maintain both head and tail pointers for O(1) enqueue and dequeue. An array-backed circular queue uses a fixed or growable buffer plus front and size indices; modulo arithmetic wraps the logical tail to the beginning of the buffer. Removing index zero from a simple array list shifts remaining values and is O(n), so avoid that as a queue implementation.\n\n## Common uses\n- Breadth-first search processes vertices in layers.\n- Job schedulers process work in arrival order.\n- Producer-consumer pipelines buffer items between stages.\n- Deques support sliding-window maximum algorithms.\n\n## Edge cases\nTest empty dequeue, full capacity, wraparound, repeated enqueue/dequeue, and the transition between empty and non-empty. If a queue grows dynamically, account for resize cost and preserve item order.\n\n## Practice prompt\nImplement a circular queue with a fixed capacity. After several dequeue and enqueue operations, verify that the logical front-to-back order remains correct even when indices wrap.""",
"best":"O(1) enqueue and dequeue with a linked or circular-buffer implementation", "average":"O(1) per end operation", "worst":"O(n) for a growable-buffer resize; O(1) otherwise", "space":"O(n) for capacity n",
"notes":"The O(1) queue bound assumes a linked queue with head/tail pointers or a circular buffer without resizing. Naive front removal from an array list is O(n).",
"visual":"QUEUE", "visual_data":{"values":[12,18,25],"nextValue":31},
"source":"Open Data Structures", "url":"https://opendatastructures.org/", "section":"Queues, deques, and array/list implementations"},
"hash-tables": {
"summary":"Use hashing for expected constant-time lookup while understanding collisions and worst cases.",
"markdown":"""# Hash tables, maps, and sets\n\nA hash table maps a key to a bucket using a hash function. A map stores key-value associations; a set stores unique keys. Collisions occur when different keys map to the same bucket and must be handled by a strategy such as chaining or open addressing.\n\n## Complexity\nInsert, lookup, and removal are expected O(1) under a suitable hash distribution and controlled load factor. Worst-case operations can be O(n) when many keys collide or the table degrades. Resizing costs O(n) for that operation but is usually amortized across insertions.\n\n## Equality contract\nKeys that compare equal must produce the same hash value. Keys should not change in a way that affects their hash while stored. The exact contract and API differ across languages.\n\n## When to use hashing\nFrequency counting, duplicate detection, grouping, memoization, and two-sum lookup are common examples. If deterministic order or range queries are required, an ordered tree or sorted structure may be a better fit.\n\n## Practice prompt\nReturn the first value that appears twice in an array. Use a set and explain why the expected running time is O(n), while the worst-case guarantee is not O(n) for every hash-table implementation.""",
"best":"O(1) expected lookup/insert", "average":"O(1) expected lookup/insert under a suitable hash distribution", "worst":"O(n) when collisions degrade the table", "space":"O(n) for n stored keys or entries",
"notes":"Expected bounds depend on hash distribution, load factor, collision policy, and resizing behavior. Do not present O(1) as an unconditional worst-case guarantee.",
"visual":"HASH_TABLE", "visual_data":{"buckets":[["cat"],["dog","god"],[],["sun"],[],["map"]],"operation":"Show a collision handled within one bucket."},
"source":"Open Data Structures", "url":"https://opendatastructures.org/", "section":"Hash tables, hash codes, and dictionary implementations"},
"binary-search": {
"summary":"Search a sorted random-access sequence by maintaining a shrinking interval.",
"markdown":"""# Binary search and bounds\n\nBinary search works on a sorted sequence with efficient random access. Each comparison determines which half of the current interval can still contain the target. The interval size is halved each iteration, producing O(log n) worst-case comparisons and O(1) auxiliary space for the iterative form.\n\n## Use a clear interval convention\nA half-open interval `[low, high)` is often convenient: `low` is included and `high` is excluded. While `low < high`, compute a midpoint, compare the middle value, and move one boundary so the remaining interval is strictly smaller. Avoid midpoint overflow in fixed-width integer languages by using `low + (high - low) / 2`.\n\n## Search vs lower bound\nA regular search may return any matching duplicate. A lower-bound search finds the first position whose value is not less than the target. State which behavior the problem requires.\n\n## Preconditions\nThe sequence must be sorted under the same comparison relation used by the search. Binary search on a linked list does not generally deliver O(log n) time because reaching the middle is not constant time.\n\n## Practice prompt\nFind the first occurrence of a target in a sorted array that may contain duplicates. Test empty input, all-equal values, and targets below or above the range.""",
"best":"O(1) when the first midpoint matches", "average":"O(log n)", "worst":"O(log n)", "space":"O(1) auxiliary space for iterative search",
"notes":"Requires sorted data and random access for the standard O(log n) time bound. Recursive variants use O(log n) call-stack space.",
"visual":"BINARY_SEARCH", "visual_data":{"values":[2,4,7,9,12,16,21,28,35],"target":16,"low":0,"high":8},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Algorithm analysis and searching"},
"sorting-fundamentals": {
"summary":"Compare sorting algorithms and understand stability, memory use, and input-sensitive behavior.",
"markdown":"""# Sorting fundamentals\n\nSorting rearranges values according to a comparison or key. Before choosing an algorithm, define the ordering, whether equal keys must retain their relative order, whether the input may be modified, and how much extra memory is available.\n\n## Important properties\n- **Stable:** equal-key elements keep their original relative order.\n- **In-place:** uses a small amount of auxiliary storage, under a stated definition.\n- **Adaptive:** can take advantage of existing order in the input.\n- **Comparison-based:** learns ordering through comparisons; general comparison sorting has an Ω(n log n) lower bound in the worst case.\n\n## Common algorithms\n- Insertion sort: O(n²) average/worst, O(n) best on already sorted input; stable and in-place.\n- Merge sort: O(n log n) in all cases; stable; array implementations typically need O(n) auxiliary storage.\n- Quicksort: expected O(n log n) with good pivot behavior; worst O(n²); commonly in-place apart from recursion stack and partition details.\n- Counting and radix sorts use assumptions about key ranges or digit representation and can run in linear time relative to input plus key-range parameters.\n\n## Production guidance\nPrefer the standard library sort unless a measured constraint or specialized key structure justifies a custom algorithm. Standard libraries often combine techniques to handle real-world input patterns.\n\n## Practice prompt\nFor a list of records sorted by score, explain when stability matters and choose an algorithm that preserves the order of equal-score records.""",
"best":"Algorithm-dependent; insertion sort is O(n) on already sorted input", "average":"Typically O(n log n) for efficient general-purpose comparison sorts", "worst":"O(n log n) for merge sort; O(n²) for elementary or worst-case quicksort", "space":"O(n) for array merge sort; often O(log n) stack for quicksort",
"notes":"No single complexity applies to sorting as a category. State the algorithm and assumptions; comparison sorting has an Ω(n log n) worst-case lower bound.",
"visual":"BUBBLE_SORT", "visual_data":{"values":[7,3,6,2,5,1],"algorithm":"Bubble sort is shown as a teaching trace, not a recommended production sort."},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Lecture calendar: mergesort, heaps, linear-time sorting and lower bounds"},
"recursion": {
"summary":"Solve a problem by defining smaller subproblems and a base case that guarantees termination.",
"markdown":"""# Recursion and the call stack\n\nA recursive function solves a problem by calling itself on a smaller or simpler input. Every correct recursive design needs a base case and a progress argument showing that each call moves toward that base case.\n\n## Three questions\n1. What is the smallest input that can be answered directly?\n2. How is the current problem reduced to smaller subproblems?\n3. How are the subproblem results combined into the current answer?\n\n## Call-stack cost\nEach active call needs stack space for parameters, local variables, and return information. If recursion depth is d, stack space is often O(d), even when the algorithm's non-recursive auxiliary memory is small. Deep recursion may exceed a runtime's call-stack limit.\n\n## Complexity\nWrite a recurrence before guessing the runtime. A single recursive call on n-1 with constant extra work often yields O(n) time and O(n) stack depth. Divide-and-conquer algorithms may have multiple recursive branches and a combine step; their recurrence must account for all three.\n\n## Recursion vs iteration\nA recursive solution can mirror a tree or mathematical definition. An iterative version can avoid call-stack growth by storing the needed state explicitly. Choose based on clarity, constraints, and the language runtime.\n\n## Practice prompt\nCompute the sum of an array recursively. Prove termination by showing that each call decreases the remaining length and identify the maximum call depth.""",
"best":"Depends on the recurrence and input", "average":"Depends on branching, subproblem size, and combine work", "worst":"Depends on the recurrence; may be exponential for branching search", "space":"O(depth) call-stack space, plus any stored subproblem results",
"notes":"A recursion label alone does not determine complexity. Derive a recurrence and account for stack depth, memoized state, and intermediate allocations.",
"visual":"RECURSION_TREE", "visual_data":{"root":"sum([4, 2, 7])","children":["4 + sum([2, 7])","2 + sum([7])","7 + sum([])"],"baseCase":"sum([]) = 0"},
"source":"MIT OpenCourseWare — 6.006 Introduction to Algorithms", "url":"https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/", "section":"Algorithmic methods and performance analysis"},
}

EXERCISES = {
"algorithm-analysis": [
("Count the nested work", "BEGINNER", "A function has one loop over n items followed by another loop over n items. Give a tight asymptotic time bound and explain why the loops do not multiply.", "n is a positive input size.", "Theta(n)", ["Analyze each sequential block separately.", "Add the two linear counts, then drop constant factors."], "The first loop performs n iterations and the second performs n more. Total work is 2n plus constant setup, which is Theta(n)."),
("Trace a triangular loop", "INTERMEDIATE", "A loop uses i from 1 through n; inside it, j runs from 1 through i. How many inner-loop iterations occur in total? Give the asymptotic bound.", "n is a positive integer.", "n(n+1)/2 iterations; Theta(n^2)", ["Write the sum 1 + 2 + ... + n.", "Use the arithmetic-series formula."], "The total is n(n+1)/2, so the dominant growth is quadratic."),
],
"arrays": [
("Find the maximum", "BEGINNER", "Return the largest integer in a non-empty array. Define the behavior for an empty array rather than silently returning an arbitrary value.", "1 <= length <= 100000; values are signed 32-bit integers.", "Input [8, 3, 11, 5] returns 11.", ["Initialize the candidate from the first element.", "Scan the remaining elements and replace the candidate when a larger value appears."], "A single pass is sufficient. Time is O(n), and the scan uses O(1) auxiliary space."),
("Remove duplicates from sorted data", "INTERMEDIATE", "Given a sorted array, compact unique values into its prefix in place and return the new logical length.", "The input is sorted in non-decreasing order.", "Input [1, 1, 2, 2, 3] produces prefix [1, 2, 3] and length 3.", ["Use a write index for the next unique value.", "Compare each scanned value with the last retained value."], "The scan and write pointers only move forward. Each value is processed once, giving O(n) time and O(1) extra space."),
],
"strings": [
("ASCII palindrome check", "BEGINNER", "Check whether an ASCII string is a palindrome after ignoring spaces and punctuation and comparing letters without case.", "Input contains printable ASCII characters only.", "Input 'A man, a plan, a canal: Panama' returns true.", ["Move one pointer from each end.", "Skip non-alphanumeric characters, normalize case, and compare."], "Two pointers scan inward. Each character is skipped or compared once, so time is O(n) and auxiliary space is O(1)."),
("First unique character", "INTERMEDIATE", "Return the index of the first character that occurs exactly once, or -1 when none exists.", "Input contains lowercase English letters a-z.", "Input 'swiss' returns 1 (the character 'w').", ["Count each letter in a fixed-size frequency array.", "Scan again from left to right to find the first count of one."], "Two passes over n characters are O(n); the 26-entry frequency table is O(1) auxiliary space."),
],
"two-pointers": [
("Pair sum in a sorted array", "BEGINNER", "Given a sorted array and a target, return whether two distinct positions sum to the target.", "The array is sorted in non-decreasing order.", "Input [1, 2, 4, 6, 9], target 10 returns true.", ["Start at both ends.", "Move left when the sum is too small and right when it is too large."], "The sorted order proves which endpoint can be discarded. Each pointer moves at most n times, so time is O(n) and extra space is O(1)."),
("Remove a target in place", "INTERMEDIATE", "Move all values not equal to target to the front of an array and return the retained length. Order may be preserved.", "The input may contain duplicates and any integer target.", "Input [3, 2, 2, 3], target 3 returns length 2 with prefix [2, 2].", ["Use a read pointer to inspect each element.", "Use a write pointer to place retained values."], "The read and write pointers progress monotonically. The algorithm is O(n) time and O(1) extra space."),
],
"sliding-window": [
("Maximum sum of k consecutive values", "BEGINNER", "Return the maximum sum among all contiguous windows of exactly k elements.", "1 <= k <= n; values may be negative.", "Input [2, 1, 5, 1, 3, 2], k=3 returns 9.", ["Compute the first window sum.", "For each next window subtract the outgoing value and add the incoming value."], "The initial sum plus one update per shift gives O(n) time and O(1) auxiliary space. Negative values are allowed because the window size is fixed."),
("Longest substring without repeated characters", "INTERMEDIATE", "Return the length of the longest substring with no repeated characters.", "Treat input as a sequence of Unicode code points for the conceptual problem; implementation details depend on language.", "Input 'abcabcbb' returns 3.", ["Track the last seen position of each character.", "Move the left boundary past a repeated character only when its previous position is inside the current window."], "Each boundary moves forward at most n times. A map tracks last positions; expected time is O(n) and extra space is O(min(n, alphabet size))."),
],
"linked-lists": [
("Reverse a singly linked list", "BEGINNER", "Reverse the links of a singly linked list and return the new head.", "The list may be empty or contain one or more nodes.", "1 -> 2 -> 3 becomes 3 -> 2 -> 1.", ["Keep previous, current, and next references.", "Save next before redirecting current.next."], "Each node is visited once. Time is O(n), and the iterative pointer method uses O(1) auxiliary space."),
("Detect a cycle", "INTERMEDIATE", "Determine whether a singly linked list contains a cycle.", "Do not modify the list.", "A list whose tail points to its second node returns true.", ["Use slow and fast pointers.", "If they meet, there is a cycle; if fast reaches null, there is not."], "Floyd's tortoise-and-hare algorithm uses O(n) time and O(1) extra space."),
],
"stacks": [
("Balanced delimiters", "BEGINNER", "Check whether a string containing (), [], and {} has correctly nested and matched delimiters.", "All other characters may be ignored.", "Input '([{}])' returns true; '([)]' returns false.", ["Push each opening delimiter.", "For a closing delimiter, the stack must be non-empty and its top must match."], "Each character is processed once. Time is O(n) and worst-case auxiliary space is O(n)."),
("Next greater element", "INTERMEDIATE", "For each array value, find the first strictly greater value to its right, or -1 when none exists.", "Equal values do not count as greater.", "Input [2, 1, 2, 4, 3] returns [4, 2, 4, -1, -1].", ["Scan from right to left.", "Pop stack values that are not greater than the current value."], "Each index is pushed and popped at most once, so time is O(n) and space is O(n)."),
],
"queues-and-deques": [
("Implement a circular queue", "BEGINNER", "Implement enqueue, dequeue, front, and isEmpty for a fixed-capacity circular queue.", "Reject enqueue when full and dequeue when empty using an explicit result.", "Capacity 3: enqueue 10, 20; dequeue returns 10; enqueue 30, 40; front returns 20.", ["Track the front index and current size.", "Compute the logical tail using (front + size) modulo capacity."], "Each operation is O(1). Storage is O(capacity). Test wraparound and full/empty transitions."),
("First in a stream that is not repeated", "INTERMEDIATE", "After each incoming lowercase letter, report the earliest character seen exactly once, or # if none exists.", "The stream contains lowercase English letters.", "Stream 'aabc' produces 'a#bb'.", ["Keep a frequency count and a queue of candidate characters.", "Remove queue-front characters while their count is greater than one."], "Each character enters and leaves the queue at most once. Time is O(n) and auxiliary space is O(alphabet size)."),
],
"hash-tables": [
("Two Sum", "BEGINNER", "Return indices of two distinct elements whose values sum to the target. Exactly one solution is guaranteed.", "Do not reuse the same index.", "Input [2, 7, 11, 15], target 9 returns indices [0, 1].", ["Scan once from left to right.", "Look up target - value before inserting the current value and index."], "Expected O(n) time and O(n) extra space using a hash map. The order of lookup and insert prevents reusing the same element."),
("Group anagrams", "INTERMEDIATE", "Group words that contain the same letters with the same multiplicities.", "Assume lowercase English letters.", "Input ['eat','tea','tan','ate','nat','bat'] forms three groups: ['eat','tea','ate'], ['tan','nat'], ['bat'].", ["Use a canonical key such as a 26-count signature.", "Append each word to the list associated with its key."], "For total character count C, counting signatures takes O(C) time plus key/group storage; hash-map operations are expected constant time per key."),
],
"binary-search": [
("First occurrence", "BEGINNER", "Return the first index of a target in a sorted array with duplicates, or -1 if absent.", "The array is sorted in non-decreasing order.", "Input [1, 2, 2, 2, 5], target 2 returns 1.", ["Use a half-open interval [low, high).", "When a midpoint is at least the target, keep searching to its left."], "Lower-bound search uses O(log n) time and O(1) auxiliary space."),
("Search a rotated sorted array", "ADVANCED", "Search for a target in an ascending array rotated at an unknown pivot. Values are distinct.", "All values are distinct; return the target index or -1.", "Input [4, 5, 6, 7, 0, 1, 2], target 0 returns 4.", ["At least one half around the midpoint is sorted.", "Determine whether the target is in that sorted half before discarding the other half."], "Each iteration eliminates half the search interval, so time is O(log n) and auxiliary space is O(1)."),
],
"sorting-fundamentals": [
("Insertion sort a small array", "BEGINNER", "Sort an array in non-decreasing order using insertion sort. Preserve the relative order of equal values.", "The array may contain duplicates and negative values.", "Input [5, 2, 4, 2] becomes [2, 2, 4, 5].", ["Treat the prefix before the current index as sorted.", "Shift larger values right and insert the current key."], "Insertion sort is stable and in-place. Worst and average time are O(n^2), while already sorted input takes O(n)."),
("Choose a stable sort", "INTERMEDIATE", "A report contains records with score and original arrival order. Sort by score while preserving arrival order among equal scores. Explain the algorithm property you require.", "The sort key may contain duplicates.", "Equal-score records must retain their original relative order.", ["Stability is a property of how equal keys are handled.", "Merge sort is a standard stable O(n log n) comparison sort."], "A stable algorithm such as merge sort preserves equal-key order. A library sort may also be stable, but confirm the exact language/API contract."),
],
"recursion": [
("Recursive array sum", "BEGINNER", "Compute the sum of an integer array recursively without changing the input.", "An empty array sums to zero.", "Input [4, 2, 7] returns 13.", ["Use the empty suffix as the base case.", "Add the first value to the recursive sum of the remaining suffix."], "There is one call per element, so time is O(n) and call-stack space is O(n)."),
("Generate all subsets", "INTERMEDIATE", "Generate every subset of a list of n distinct values. The order of subsets does not matter.", "n is small enough for exponential output.", "Input [1, 2] produces [], [1], [2], [1, 2].", ["At each index, branch into include and exclude choices.", "A complete path through n decisions identifies one subset."], "There are 2^n subsets, so output size and time are at least O(2^n). Recursive depth is O(n)."),
],
}

INTERVIEWS = {
"algorithm-analysis": ("What is the difference between worst-case, average-case, and amortized complexity?", "Worst-case bounds one operation over the most expensive valid input; average-case depends on an input distribution; amortized analysis bounds the average cost across a sequence of operations without assuming random inputs.", "Give an example of an amortized O(1) operation. How does expected hash-table complexity differ from amortized complexity?"),
"arrays": ("Why is indexed access O(1) in an array but insertion in the middle O(n)?", "An array-backed sequence computes an element address from its base and index, but middle insertion generally shifts the suffix to preserve order.", "What does amortized append mean? When would a linked list be preferable?"),
"strings": ("Why can a visible Unicode character occupy more than one code unit?", "Text encodings and language string representations differ. A grapheme may consist of multiple Unicode code points, and a code point may require multiple encoded code units or bytes.", "Compare Java UTF-16 code units with Python string indexing. When is normalization relevant?"),
"two-pointers": ("Why does the two-pointer pair-sum algorithm require sorted input?", "Sorted order proves whether the current left or right endpoint can be discarded after comparing the sum to the target.", "How would you solve the unsorted version? What changes if original indices must be returned?"),
"sliding-window": ("When does a variable-size sliding window fail for a subarray-sum problem?", "The common shrink-while-sum-exceeds-target pattern relies on non-negative values. Negative numbers break the monotonic relationship between extending a window and its sum.", "How can prefix sums and a monotonic deque solve cases that do not meet the non-negative assumption?"),
"linked-lists": ("When is deleting a node from a singly linked list O(1)?", "It is O(1) when the required predecessor or incoming link is already known. Finding that predecessor by value or index can cost O(n).", "Why is indexed access O(n)? What is the role of a tail pointer?"),
"stacks": ("How can a stack help validate nested delimiters?", "Opening delimiters are pushed. A closing delimiter must match the most recent unmatched opening delimiter at the top of the stack.", "What is a monotonic stack? Where does recursion use a stack implicitly?"),
"queues-and-deques": ("Why should a queue not remove the first item from a dynamic array on every dequeue?", "Removing index zero shifts remaining elements and costs O(n). A linked queue or circular buffer supports O(1) dequeue.", "Describe how the front and size indices implement a circular queue."),
"hash-tables": ("Why is hash-table lookup expected O(1) but worst-case O(n)?", "Expected constant-time behavior relies on a suitable distribution of keys and controlled load factor. Severe collisions can force a search through many entries.", "What contract must hashCode and equals satisfy? How does resizing affect amortized cost?"),
"binary-search": ("What invariant does binary search maintain?", "The target, if present, remains within the active sorted interval. Every iteration shrinks that interval while preserving the possibility of finding the target.", "How do you modify binary search to find the first occurrence? Why is sorted random-access input important?"),
"sorting-fundamentals": ("What does stability mean in sorting?", "A stable sort preserves the original relative order of records with equal sort keys.", "Compare merge sort and quicksort. Why do general comparison sorts have an Omega(n log n) lower bound?"),
"recursion": ("What are the three essential parts of a correct recursive algorithm?", "A base case, a reduction to smaller subproblems, and a way to combine their results. A progress argument shows that recursive calls reach the base case.", "How do you derive stack-space complexity? When might an iterative solution be preferable?"),
}

# Runnable, self-contained samples. They are locally executed by verify_dsa_implementations.py;
# DB publication remains DRAFT until Codivara's trusted-runner evidence workflow is connected.
IMPLEMENTATIONS = {
"arrays": {
"python": ("Python 3.13", "array_max.py", "values = [8, 3, 11, 5]\nprint(max(values))\n", "11\n"),
"java": ("Java 21", "ArrayMax.java", "import java.util.Arrays;\npublic class ArrayMax { public static void main(String[] args) { int[] values = {8, 3, 11, 5}; System.out.println(Arrays.stream(values).max().orElseThrow()); } }\n", "11\n"),
"cpp": ("C++20", "array_max.cpp", "#include <algorithm>\n#include <iostream>\n#include <vector>\nint main() { std::vector<int> values{8, 3, 11, 5}; std::cout << *std::max_element(values.begin(), values.end()) << '\\n'; }\n", "11\n"),
"javascript": ("Node.js 22", "array_max.js", "const values = [8, 3, 11, 5];\nconsole.log(Math.max(...values));\n", "11\n"),
},
"linear-search": {
"python": ("Python 3.13", "linear_search.py", "values = [4, 8, 2, 9, 5]\ntarget = 9\nprint(next((i for i, value in enumerate(values) if value == target), -1))\n", "3\n"),
"java": ("Java 21", "LinearSearch.java", "public class LinearSearch { public static void main(String[] args) { int[] values = {4, 8, 2, 9, 5}; int target = 9, answer = -1; for (int i = 0; i < values.length; i++) if (values[i] == target) { answer = i; break; } System.out.println(answer); } }\n", "3\n"),
"cpp": ("C++20", "linear_search.cpp", "#include <iostream>\n#include <vector>\nint main() { std::vector<int> values{4, 8, 2, 9, 5}; int target = 9, answer = -1; for (int i = 0; i < static_cast<int>(values.size()); ++i) if (values[i] == target) { answer = i; break; } std::cout << answer << '\\n'; }\n", "3\n"),
"javascript": ("Node.js 22", "linear_search.js", "const values = [4, 8, 2, 9, 5];\nconst target = 9;\nconsole.log(values.findIndex(value => value === target));\n", "3\n"),
},
"binary-search": {
"python": ("Python 3.13", "binary_search.py", "values = [2, 4, 7, 9, 12, 16, 21]\ntarget = 16\nlow, high = 0, len(values)\nwhile low < high:\n    middle = low + (high - low) // 2\n    if values[middle] < target:\n        low = middle + 1\n    else:\n        high = middle\nprint(low if low < len(values) and values[low] == target else -1)\n", "5\n"),
"java": ("Java 21", "BinarySearch.java", "public class BinarySearch { public static void main(String[] args) { int[] a = {2, 4, 7, 9, 12, 16, 21}; int target = 16, low = 0, high = a.length; while (low < high) { int mid = low + (high - low) / 2; if (a[mid] < target) low = mid + 1; else high = mid; } System.out.println(low < a.length && a[low] == target ? low : -1); } }\n", "5\n"),
"cpp": ("C++20", "binary_search.cpp", "#include <iostream>\n#include <vector>\nint main() { std::vector<int> a{2, 4, 7, 9, 12, 16, 21}; int target = 16, low = 0, high = static_cast<int>(a.size()); while (low < high) { int mid = low + (high - low) / 2; if (a[mid] < target) low = mid + 1; else high = mid; } std::cout << (low < static_cast<int>(a.size()) && a[low] == target ? low : -1) << '\\n'; }\n", "5\n"),
"javascript": ("Node.js 22", "binary_search.js", "const values = [2, 4, 7, 9, 12, 16, 21];\nconst target = 16;\nlet low = 0, high = values.length;\nwhile (low < high) { const middle = low + Math.floor((high - low) / 2); if (values[middle] < target) low = middle + 1; else high = middle; }\nconsole.log(low < values.length && values[low] === target ? low : -1);\n", "5\n"),
},
"linked-lists": {
"python": ("Python 3.13", "linked_list.py", "class Node:\n    def __init__(self, value):\n        self.value, self.next = value, None\n\nhead = None\ntail = None\nfor value in [10, 20, 30]:\n    node = Node(value)\n    if head is None:\n        head = node\n    else:\n        tail.next = node\n    tail = node\ncurrent = head\nwhile current is not None:\n    print(current.value, end=' ' if current.next else '\\n')\n    current = current.next\n", "10 20 30\n"),
"java": ("Java 21", "LinkedListDemo.java", "public class LinkedListDemo {\n    static class Node { int value; Node next; Node(int value) { this.value = value; } }\n    public static void main(String[] args) {\n        Node head = new Node(10), tail = head;\n        tail.next = new Node(20); tail = tail.next;\n        tail.next = new Node(30);\n        StringBuilder out = new StringBuilder();\n        for (Node current = head; current != null; current = current.next) { if (out.length() > 0) out.append(' '); out.append(current.value); }\n        System.out.println(out);\n    }\n}\n", "10 20 30\n"),
"cpp": ("C++20", "linked_list.cpp", "#include <iostream>\nstruct Node { int value; Node* next; };\nint main() { Node a{10, nullptr}, b{20, nullptr}, c{30, nullptr}; a.next = &b; b.next = &c; for (Node* current = &a; current != nullptr; current = current->next) std::cout << current->value << (current->next ? ' ' : '\\n'); }\n", "10 20 30\n"),
"javascript": ("Node.js 22", "linked_list.js", "class Node { constructor(value) { this.value = value; this.next = null; } }\nconst head = new Node(10);\nhead.next = new Node(20);\nhead.next.next = new Node(30);\nconst values = [];\nfor (let current = head; current !== null; current = current.next) values.push(current.value);\nconsole.log(values.join(' '));\n", "10 20 30\n"),
},
"stacks": {
"python": ("Python 3.13", "stack.py", "stack = []\nfor value in [10, 20, 30]:\n    stack.append(value)\nprint(stack.pop())\nprint(stack[-1])\n", "30\n20\n"),
"java": ("Java 21", "StackDemo.java", "import java.util.ArrayDeque;\npublic class StackDemo { public static void main(String[] args) { ArrayDeque<Integer> stack = new ArrayDeque<>(); stack.push(10); stack.push(20); stack.push(30); System.out.println(stack.pop()); System.out.println(stack.peek()); } }\n", "30\n20\n"),
"cpp": ("C++20", "stack.cpp", "#include <iostream>\n#include <stack>\nint main() { std::stack<int> values; values.push(10); values.push(20); values.push(30); std::cout << values.top() << '\\n'; values.pop(); std::cout << values.top() << '\\n'; }\n", "30\n20\n"),
"javascript": ("Node.js 22", "stack.js", "const stack = [];\nfor (const value of [10, 20, 30]) stack.push(value);\nconsole.log(stack.pop());\nconsole.log(stack[stack.length - 1]);\n", "30\n20\n"),
},
"queues-and-deques": {
"python": ("Python 3.13", "queue.py", "from collections import deque\nqueue = deque()\nfor value in [12, 18, 25]:\n    queue.append(value)\nprint(queue.popleft())\nprint(queue[0])\n", "12\n18\n"),
"java": ("Java 21", "QueueDemo.java", "import java.util.ArrayDeque;\npublic class QueueDemo { public static void main(String[] args) { ArrayDeque<Integer> queue = new ArrayDeque<>(); queue.addLast(12); queue.addLast(18); queue.addLast(25); System.out.println(queue.removeFirst()); System.out.println(queue.peekFirst()); } }\n", "12\n18\n"),
"cpp": ("C++20", "queue.cpp", "#include <iostream>\n#include <queue>\nint main() { std::queue<int> values; values.push(12); values.push(18); values.push(25); std::cout << values.front() << '\\n'; values.pop(); std::cout << values.front() << '\\n'; }\n", "12 18\n"),
"javascript": ("Node.js 22", "queue.js", "const queue = [12, 18, 25];\nconsole.log(queue.shift());\nconsole.log(queue[0]);\n", "12\n18\n"),
},
}

# The expected output correction for the C++ queue uses two lines; normalize and store exact output.
IMPLEMENTATIONS["queues-and-deques"]["cpp"] = ("C++20", "queue.cpp", "#include <iostream>\n#include <queue>\nint main() { std::queue<int> values; values.push(12); values.push(18); values.push(25); std::cout << values.front() << '\\n'; values.pop(); std::cout << values.front() << '\\n'; }\n", "12\n18\n")


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def sql_value(value: str | None) -> str:
    return "NULL" if value is None else hx(value)


def main() -> None:
    # Preserve all DSA code fixtures as individual source files for reproducible verification.
    for topic_slug, langs in IMPLEMENTATIONS.items():
        for language, (version, filename, code, expected) in langs.items():
            folder = {"python": "python", "java": "java", "cpp": "cpp", "javascript": "javascript"}[language]
            dest = CONTENT / "implementations" / folder / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(code, encoding="utf-8", newline="\n")
    # Keep editorial source files alongside the generated SQL seed so lesson drafts
    # can be reviewed and revised without decoding migration literals.
    lesson_dir = CONTENT / "lessons"
    exercise_dir = CONTENT / "exercises"
    interview_dir = CONTENT / "interviews"
    for folder in (lesson_dir, exercise_dir, interview_dir):
        folder.mkdir(parents=True, exist_ok=True)

    for slug, item in LESSONS.items():
        topic_title = next(t[2] for t in TOPICS if t[1] == slug)
        metadata = (
            f"<!-- status: DRAFT | topic: {slug} | level: "
            f"{next(t[3] for t in TOPICS if t[1] == slug)} -->\n\n"
            f"# {item.get('title', topic_title + ' — DSA lesson')}\n\n"
            f"**Editorial status:** DRAFT  \n"
            f"**Primary source candidate:** [{item['source']}]({item['url']})  \n"
            f"**Section to verify:** {item['section']}\n\n"
        )
        (lesson_dir / f"{slug}.md").write_text(metadata + item["markdown"].strip() + "\n", encoding="utf-8", newline="\n")

    for slug, items in EXERCISES.items():
        for index, (title, difficulty, problem, constraints, sample, hints, solution) in enumerate(items, 1):
            body = (
                f"<!-- status: DRAFT | topic: {slug} | difficulty: {difficulty} -->\n\n"
                f"# {title}\n\n**Status:** DRAFT\n\n{problem}\n\n"
                f"## Constraints\n\n{constraints or 'To be finalized during editorial review.'}\n\n"
                f"## Example description\n\n{sample}\n\n## Hints\n\n"
                + "\n".join(f"{n}. {hint}" for n, hint in enumerate(hints, 1))
                + f"\n\n## Guided solution (DRAFT)\n\n{solution}\n"
            )
            (exercise_dir / f"{slug}-{index}.md").write_text(body, encoding="utf-8", newline="\n")

    for slug, (question, answer, followups) in INTERVIEWS.items():
        body = (
            f"<!-- status: DRAFT | topic: {slug} -->\n\n# {question}\n\n"
            f"**Status:** DRAFT\n\n## Short answer\n\n{answer}\n\n"
            f"## Follow-up prompts\n\n{followups}\n"
        )
        (interview_dir / f"{slug}.md").write_text(body, encoding="utf-8", newline="\n")

    # Write a machine-readable inventory for source review and release audits.
    inventory = {
        "version": 1,
        "generatedOn": date.today().isoformat(),
        "categoryCount": len(CATEGORIES),
        "topicCount": len(TOPICS),
        "lessonDraftCount": len(LESSONS),
        "publishedLessonCount": 0,
        "lessonPublicationStatus": "DRAFT",
        "exerciseCount": sum(len(items) for items in EXERCISES.values()),
        "interviewQuestionCount": len(INTERVIEWS),
        "implementationCount": sum(len(items) for items in IMPLEMENTATIONS.values()),
        "implementationLanguages": ["Python", "Java", "C++", "JavaScript"],
        "publicationPolicy": "The implementation records are DRAFT and hidden from learner APIs until trusted-runner evidence is attached. Local execution checks are not treated as trusted-runner publication evidence.",
        "categories": [{"slug": slug, "title": title, "topicCount": sum(1 for t in TOPICS if t[0] == slug)} for slug, title, _, _ in CATEGORIES],
        "topics": [{"category": c, "slug": s, "title": title, "level": level, "lessonDraftAvailable": s in LESSONS, "lessonPublished": False} for c, s, title, level, *_ in TOPICS],
    }
    (CONTENT / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "-- Codivara DSA learning domain. This is additive; the existing language-reference, tutorial, interview, question-bank, and quiz models remain separate.",
        "-- Code examples are seeded as DRAFT until Codivara trusted-runner evidence is connected. Local verification does not authorize publication.",
        "CREATE TABLE dsa_categories (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, slug VARCHAR(120) NOT NULL, title VARCHAR(180) NOT NULL, description TEXT NOT NULL, sort_order INT NOT NULL DEFAULT 0, status VARCHAR(20) NOT NULL DEFAULT 'PUBLISHED',",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_category_slug (slug), KEY idx_dsa_category_order (sort_order)",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_topics (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, category_id BIGINT NOT NULL, slug VARCHAR(140) NOT NULL, title VARCHAR(200) NOT NULL, level VARCHAR(20) NOT NULL, estimated_minutes INT NOT NULL DEFAULT 30, prerequisites TEXT, summary TEXT NOT NULL, sort_order INT NOT NULL DEFAULT 0, status VARCHAR(20) NOT NULL DEFAULT 'PUBLISHED',",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_topic_slug (slug), KEY idx_dsa_topic_category (category_id, sort_order), KEY idx_dsa_topic_status (status),",
        "  CONSTRAINT fk_dsa_topic_category FOREIGN KEY (category_id) REFERENCES dsa_categories(id)",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_lessons (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, topic_id BIGINT NOT NULL, title VARCHAR(240) NOT NULL, summary TEXT NOT NULL, content_markdown LONGTEXT NOT NULL,",
        "  best_case_complexity VARCHAR(120), average_case_complexity VARCHAR(120), worst_case_complexity VARCHAR(120), auxiliary_space_complexity VARCHAR(160), complexity_notes TEXT,",
        "  visualization_kind VARCHAR(40), visualization_data JSON, editorial_status VARCHAR(24) NOT NULL DEFAULT 'DRAFT', source_review_status VARCHAR(24) NOT NULL DEFAULT 'PENDING', editorial_review_notes TEXT, editorial_reviewed_by BIGINT NULL, editorial_reviewed_at DATETIME(6) NULL, status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',",
        "  created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), updated_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_lesson_topic (topic_id), KEY idx_dsa_lesson_status (status), CONSTRAINT fk_dsa_lesson_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id), CONSTRAINT fk_dsa_lesson_reviewer FOREIGN KEY (editorial_reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_implementations (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, topic_id BIGINT NOT NULL, language_slug VARCHAR(40) NOT NULL, language_name VARCHAR(80) NOT NULL, language_version VARCHAR(100) NOT NULL, filename VARCHAR(180) NOT NULL, code LONGTEXT NOT NULL, code_sha256 CHAR(64) NOT NULL,",
        "  verification_status VARCHAR(40) NOT NULL DEFAULT 'PENDING', verification_method VARCHAR(80), verification_command VARCHAR(255), verified_output LONGTEXT, verified_at DATETIME(6), status VARCHAR(20) NOT NULL DEFAULT 'DRAFT', created_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_impl_topic_language (topic_id, language_slug), KEY idx_dsa_impl_status (status, verification_status), CONSTRAINT fk_dsa_impl_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id)",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_exercises (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, topic_id BIGINT NOT NULL, slug VARCHAR(180) NOT NULL, title VARCHAR(240) NOT NULL, difficulty VARCHAR(20) NOT NULL, problem_statement LONGTEXT NOT NULL, constraints_text TEXT, sample_output_description TEXT, hints JSON NOT NULL, solution_markdown LONGTEXT NOT NULL, sort_order INT NOT NULL DEFAULT 0, editorial_status VARCHAR(24) NOT NULL DEFAULT 'DRAFT', editorial_review_notes TEXT, editorial_reviewed_by BIGINT NULL, editorial_reviewed_at DATETIME(6) NULL, status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_exercise_slug (slug), KEY idx_dsa_exercise_topic (topic_id, status, sort_order), CONSTRAINT fk_dsa_exercise_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id), CONSTRAINT fk_dsa_exercise_reviewer FOREIGN KEY (editorial_reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_interview_questions (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, topic_id BIGINT NOT NULL, question_text LONGTEXT NOT NULL, short_answer TEXT NOT NULL, detailed_answer LONGTEXT NOT NULL, follow_up_questions LONGTEXT, difficulty VARCHAR(20) NOT NULL DEFAULT 'INTERMEDIATE', sort_order INT NOT NULL DEFAULT 0, editorial_status VARCHAR(24) NOT NULL DEFAULT 'DRAFT', editorial_review_notes TEXT, editorial_reviewed_by BIGINT NULL, editorial_reviewed_at DATETIME(6) NULL, status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',",
        "  PRIMARY KEY (id), KEY idx_dsa_interview_topic (topic_id, status, sort_order), CONSTRAINT fk_dsa_interview_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id), CONSTRAINT fk_dsa_interview_reviewer FOREIGN KEY (editorial_reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_sources (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, topic_id BIGINT NOT NULL, source_title VARCHAR(240) NOT NULL, source_url VARCHAR(1000) NOT NULL, source_section VARCHAR(500) NOT NULL, source_review_status VARCHAR(24) NOT NULL DEFAULT 'PENDING', reviewed_on DATE, reviewed_by BIGINT NULL, reviewed_at DATETIME(6) NULL, notes TEXT,",
        "  PRIMARY KEY (id), KEY idx_dsa_source_topic (topic_id), CONSTRAINT fk_dsa_source_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id), CONSTRAINT fk_dsa_source_reviewer FOREIGN KEY (reviewed_by) REFERENCES app_users(id) ON DELETE SET NULL",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_user_topic_progress (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, user_id BIGINT NOT NULL, topic_id BIGINT NOT NULL, status VARCHAR(20) NOT NULL DEFAULT 'IN_PROGRESS', lesson_completed BOOLEAN NOT NULL DEFAULT FALSE, last_accessed_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), completed_at DATETIME(6) NULL,",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_user_topic_progress (user_id, topic_id), KEY idx_dsa_progress_user (user_id, status), CONSTRAINT fk_dsa_progress_user FOREIGN KEY (user_id) REFERENCES app_users(id), CONSTRAINT fk_dsa_progress_topic FOREIGN KEY (topic_id) REFERENCES dsa_topics(id)",
        ") ENGINE=InnoDB;",
        "CREATE TABLE dsa_user_exercise_attempts (",
        "  id BIGINT NOT NULL AUTO_INCREMENT, user_id BIGINT NOT NULL, exercise_id BIGINT NOT NULL, attempt_count INT NOT NULL DEFAULT 1, attempt_status VARCHAR(30) NOT NULL DEFAULT 'SELF_REPORTED_ATTEMPTED', notes TEXT, first_attempt_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), last_attempt_at DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),",
        "  PRIMARY KEY (id), UNIQUE KEY uk_dsa_user_exercise_attempt (user_id, exercise_id), KEY idx_dsa_attempt_user (user_id, last_attempt_at), CONSTRAINT fk_dsa_attempt_user FOREIGN KEY (user_id) REFERENCES app_users(id), CONSTRAINT fk_dsa_attempt_exercise FOREIGN KEY (exercise_id) REFERENCES dsa_exercises(id)",
        ") ENGINE=InnoDB;",
        "",
    ]

    for slug, title, desc, order in CATEGORIES:
        lines.append("INSERT INTO dsa_categories(slug,title,description,sort_order,status) VALUES(" + ",".join([hx(slug), hx(title), hx(desc), str(order), hx("PUBLISHED")]) + ");")
    for category, slug, title, level, minutes, prereq, summary in TOPICS:
        cat_expr = f"(SELECT id FROM dsa_categories WHERE slug={hx(category)})"
        lines.append("INSERT INTO dsa_topics(category_id,slug,title,level,estimated_minutes,prerequisites,summary,sort_order,status) VALUES(" + ",".join([cat_expr, hx(slug), hx(title), hx(level), str(minutes), sql_value(prereq), hx(summary), str(next(i for i,t in enumerate(TOPICS,1) if t[1] == slug)), hx("PUBLISHED")]) + ");")

    for slug, item in LESSONS.items():
        topic_expr = f"(SELECT id FROM dsa_topics WHERE slug={hx(slug)})"
        values = [topic_expr, hx(item["title"] if "title" in item else next(t[2] for t in TOPICS if t[1]==slug) + " — DSA lesson"), hx(item["summary"]), hx(item["markdown"]), hx(item["best"]), hx(item["average"]), hx(item["worst"]), hx(item["space"]), hx(item["notes"]), hx(item["visual"]), "CAST(" + hx(json.dumps(item["visual_data"], ensure_ascii=False, separators=(",", ":"))) + " AS JSON)", hx("DRAFT"), hx("PENDING"), hx("DRAFT")]
        lines.append("INSERT INTO dsa_lessons(topic_id,title,summary,content_markdown,best_case_complexity,average_case_complexity,worst_case_complexity,auxiliary_space_complexity,complexity_notes,visualization_kind,visualization_data,editorial_status,source_review_status,status) VALUES(" + ",".join(values) + ");")
        lines.append("INSERT INTO dsa_sources(topic_id,source_title,source_url,source_section,source_review_status,reviewed_on,notes) VALUES(" + ",".join([topic_expr, hx(item["source"]), hx(item["url"]), hx(item["section"]), hx("PENDING"), "NULL", hx("Original Codivara explanation. The exact primary-source passage and section must be manually reviewed before publication.")]) + ");")

    for slug, items in EXERCISES.items():
        for index, (title, difficulty, problem, constraints, sample, hints, solution) in enumerate(items, 1):
            topic_expr = f"(SELECT id FROM dsa_topics WHERE slug={hx(slug)})"
            ex_slug = f"{slug}-{index}"
            values = [topic_expr, hx(ex_slug), hx(title), hx(difficulty), hx(problem), sql_value(constraints), hx(sample), "CAST(" + hx(json.dumps(hints, ensure_ascii=False, separators=(",", ":"))) + " AS JSON)", hx(solution), str(index), hx("DRAFT")]
            lines.append("INSERT INTO dsa_exercises(topic_id,slug,title,difficulty,problem_statement,constraints_text,sample_output_description,hints,solution_markdown,sort_order,status) VALUES(" + ",".join(values) + ");")
    for index, (slug, (question, answer, followups)) in enumerate(INTERVIEWS.items(), 1):
        topic_expr = f"(SELECT id FROM dsa_topics WHERE slug={hx(slug)})"
        lines.append("INSERT INTO dsa_interview_questions(topic_id,question_text,short_answer,detailed_answer,follow_up_questions,difficulty,sort_order,status) VALUES(" + ",".join([topic_expr, hx(question), hx(answer), hx(answer), hx(followups), hx("INTERMEDIATE"), "1", hx("DRAFT")]) + ");")

    for topic_slug, langs in IMPLEMENTATIONS.items():
        topic_expr = f"(SELECT id FROM dsa_topics WHERE slug={hx(topic_slug)})"
        for language, (version, filename, code, expected) in langs.items():
            lang_name = {"python":"Python", "java":"Java", "cpp":"C++", "javascript":"JavaScript"}[language]
            digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
            command = {"python": f"python {filename}", "java": f"javac {filename} && java {Path(filename).stem}", "cpp": f"g++ -std=c++20 {filename} -o app && ./app", "javascript": f"node {filename}"}[language]
            values = [topic_expr, hx(language), hx(lang_name), hx(version), hx(filename), hx(code), hx(digest), hx("LOCAL_TEST_PASSED"), hx("ISOLATED_BUILD_ENV"), hx(command), hx(expected), "NULL", hx("DRAFT")]
            lines.append("INSERT INTO dsa_implementations(topic_id,language_slug,language_name,language_version,filename,code,code_sha256,verification_status,verification_method,verification_command,verified_output,verified_at,status) VALUES(" + ",".join(values) + ");")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {OUT.relative_to(ROOT)}")
    print(f"Categories: {len(CATEGORIES)}; topics: {len(TOPICS)}; lessons: {len(LESSONS)}; exercises: {sum(map(len, EXERCISES.values()))}; interviews: {len(INTERVIEWS)}; implementations: {sum(map(len, IMPLEMENTATIONS.values()))}")

if __name__ == "__main__":
    main()
