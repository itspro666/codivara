# Codivara DSA Arena — Company-Agnostic Interview Core Coverage

**Purpose:** Ensure the 1,030-question bank includes the high-value DSA problem patterns commonly used in software-engineering interviews, not only broad curriculum coverage.  
**Applies to:** All current and future question packs.  
**Status:** Adopted for ongoing authoring; question-level tags are added through the `interviewFocus` field.

## Important accuracy note

No single list is asked by **every** company. Interview formats, role levels, regions, teams, and hiring cycles differ. Amazon's official SDE preparation material lists programming, data structures, algorithms, coding, object-oriented design, databases, distributed computing, operating systems, and internet topics, and explicitly says candidates should apply fundamentals rather than memorize questions. Meta's official interview guide emphasizes communication, problem solving, coding, verification, data structures, and algorithmic techniques; its guide also says its own coding interviews do not ask dynamic programming questions. Therefore Codivara will offer a broad, company-agnostic preparation bank, not claim that a named exact question is guaranteed at every employer.

Sources:
- Amazon, Software Development Interview Topics: https://www.amazon.jobs/content/en/how-we-hire/interview-prep/software-development-topics
- Meta, Software Engineer Full Loop Interview Guide: https://d3no4ktch0fdq4.cloudfront.net/public/course/files/Meta_SWE_tech_screen_guide.pdf

These sources inform topic breadth and interview skill expectations only. Codivara problem statements, examples, editorials, solutions, and tests remain independently authored.

## Foundation-first curriculum progression

Interview priority does not determine teaching order. The learning sequence is a separate dimension and must follow **FOUNDATION → INTERMEDIATE → ADVANCED** within every topic. Start with concepts, operations, simple traversals and core invariants; then introduce standard interview patterns; then add optimized and multi-concept challenges.

A question can be both FOUNDATION and CORE. Keep `learningPath.stage` independent from `interviewFocus.tier`. Interview-focused problems must not assume techniques that have not been introduced in the learner pathway. Every new question must include `learningPath.stage`, `sequencePriority`, `prerequisites`, and a short sequencing note, as defined by the governing `DSA_ARENA_QUESTION_BANK_POLICY.md`.

## Question priority metadata

Every question intended to help with interviews should carry this optional object:

```json
{
  "interviewFocus": {
    "tier": "CORE | COMMON | ADVANCED",
    "candidateBand": ["INTERNSHIP", "NEW_GRADUATE", "EARLY_CAREER_SDE"],
    "rounds": ["ONLINE_ASSESSMENT", "CODING_INTERVIEW"],
    "skills": ["pattern-or-skill"],
    "classificationNote": "General interview-preparation priority; not a claim that this exact question is asked by every company."
  }
}
```

- **CORE:** A high-return pattern that interview candidates should be expected to understand and solve.
- **COMMON:** A useful recurring pattern or standard follow-up; include meaningful representation in practice.
- **ADVANCED:** A harder or more specialized pattern that strengthens preparation for more selective or experienced roles.
- These labels are preparation priorities, not company-frequency statistics or a promise of interview occurrence.
- Questions without an interview tag may still be valuable for learning foundations, but topic targets must include enough CORE and COMMON questions.

## Interview coverage checklist by topic

The names below are original Codivara authoring targets. They describe problem archetypes and expected skills, not copied source-platform content. Each topic should include a balanced set of easy, medium, and hard variants.

### 1. Arrays — target 100
Core coverage: Two Sum; maximum subarray sum; product of array except self; best time to buy and sell stock; subarray sum equals K; longest subarray with target sum; 3Sum; container with most water; trapping rain water; rotate array; merge sorted arrays; majority element; missing number; next permutation; kth largest element.  
Skills: prefix sums, hash-assisted lookup, two pointers, Kadane's algorithm, in-place operations, sorting, partitioning, and overflow-safe arithmetic.

### 2. Strings — target 70
Core coverage: longest substring without repeating characters; group/count anagrams; valid palindrome and one-deletion palindrome; minimum window substring; longest palindromic substring; longest common prefix; string-to-integer parsing; string compression; pattern matching with KMP; edit distance; longest common subsequence; valid parentheses/string reduction.  
Skills: two pointers, sliding windows, frequency maps, stacks, prefix functions, dynamic programming, parsing, and character normalization.

### 3. Hashing — target 50
Core coverage: Two Sum; group anagrams; longest consecutive sequence; subarray sum equals K; first unique character; top K frequent elements; frequency sort; isomorphic strings; duplicate detection; count pairs with a target sum.  
Skills: hash maps/sets, frequency counting, prefix-sum + map, collision-aware reasoning, and expected-time analysis.

### 4. Two Pointers — target 40
Core coverage: pair sum in sorted array; 3Sum; 4Sum; remove duplicates from sorted array; move zeroes; container with most water; trapping rain water; merge sorted arrays; valid palindrome; compare strings after backspaces.  
Skills: inward pointers, fast/slow pointers, sorted-array invariants, in-place writes, and duplicate handling.

### 5. Sliding Window — target 40
Core coverage: maximum sum of fixed-size window; longest substring without repeat; longest substring with at most K distinct; minimum window substring; find all anagram windows; longest repeating character after replacements; fruit-basket/two-type window; count substrings with exactly K distinct; minimum covering window.  
Skills: fixed and variable windows, frequency counters, valid/invalid window invariants, and counting all qualifying windows.

### 6. Binary Search — target 50
Core coverage: classic search; first/last occurrence; lower/upper bound; search rotated array; minimum in rotated array; peak element; integer square root; search a 2D sorted matrix; minimum feasible capacity/rate (answer-space search); median of two sorted arrays.  
Skills: monotonic predicates, boundary-safe loops, answer-space search, and proof of search-space elimination.

### 7. Sorting — target 30
Core coverage: merge sort; quicksort/partition; sort colors; count inversions; kth largest via selection; merge intervals; meeting rooms; largest-number comparator; custom multi-key sorting; merge K sorted sequences.  
Skills: comparator correctness, stability, partition invariants, divide-and-conquer, and sorting as preprocessing.

### 8. Recursion and Backtracking — target 60
Core coverage: subsets; permutations; combination sum; generate parentheses; N-Queens; Sudoku solver; word search; palindrome partitioning; letter combinations; restore valid IP addresses.  
Skills: choice/explore/unchoose, pruning, state invariants, duplicate avoidance, and search-tree complexity.

### 9. Linked Lists — target 45
Core coverage: reverse list; detect cycle; find cycle entry; merge two sorted lists; remove Nth node from end; intersection of two lists; palindrome list; reorder list; reverse nodes in K groups; add numbers; copy list with random pointer.  
Skills: pointer manipulation, dummy nodes, fast/slow pointers, preserving links, and O(1)-space transformations.

### 10. Stacks and Queues — target 45
Core coverage: valid parentheses; min stack; next greater element; daily temperatures; largest rectangle in histogram; evaluate reverse-polish notation; implement queue using stacks; sliding-window maximum with deque; decode nested string; simplify path.  
Skills: monotonic stacks, amortized analysis, deque windows, parser stacks, and invariant-based push/pop logic.

### 11. Trees and Binary Trees — target 90
Core coverage: preorder/inorder/postorder; level-order and zigzag traversal; maximum depth; diameter; balanced tree; lowest common ancestor; path sum; maximum path sum; serialize/deserialize; build tree from traversals; vertical/order-based traversal.  
Skills: DFS recursion, BFS queues, subtree aggregation, traversal state, and recursion stack analysis.

### 12. Binary Search Trees — target 35
Core coverage: validate BST; search/insert/delete; kth smallest; BST iterator; LCA in BST; recover swapped BST; predecessor/successor; range sum; build balanced BST from sorted data.  
Skills: ordering invariants, inorder traversal, iterative traversal, and deletion cases.

### 13. Heaps and Priority Queues — target 35
Core coverage: kth largest; top K frequent; merge K sorted lists; Kth smallest in sorted matrix; running median; task scheduling; reorganize string; meeting rooms II; smallest range covering K lists.  
Skills: min/max heap selection, lazy deletion, two-heap design, and complexity trade-offs.

### 14. Greedy Algorithms — target 45
Core coverage: activity/interval scheduling; jump game; gas station; candy distribution; partition labels; minimum arrows for balloons; job sequencing; meeting-room allocation; fractional knapsack; minimum platforms.  
Skills: exchange arguments, sorting by a decision key, feasibility invariants, and proving local choices are globally optimal.

### 15. Dynamic Programming — target 100
Core coverage: climbing stairs; house robber; coin change; longest increasing subsequence; longest common subsequence; edit distance; 0/1 knapsack; grid paths; word break; equal subset partition; stock buy/sell variants; matrix-chain/interval DP.  
Skills: state definition, recurrence, base cases, iteration order, memoization, space compression, and reconstruction. DP is important curriculum coverage, but interview frequency differs: Meta's current guide explicitly says it does not ask DP questions, so do not label DP as universal to every company.

### 16. Graphs — target 80
Core coverage: number of islands; BFS/DFS traversal; clone graph; course schedule/topological order; shortest paths (BFS and Dijkstra); union-find connectivity; bipartite check; minimum spanning tree; word ladder; network delay.  
Skills: graph modeling, visited-state design, adjacency lists, cycle detection, topological sorting, shortest-path preconditions, and DSU.

### 17. Tries — target 20
Core coverage: implement insert/search/startsWith; word dictionary with wildcard; word search II; replace words by shortest root; longest common prefix with trie; maximum XOR pair using binary trie.  
Skills: node design, prefix traversal, terminal markers, memory trade-offs, and trie + DFS combinations.

### 18. Bit Manipulation — target 30
Core coverage: single number; count set bits; power of two; reverse bits; missing number via XOR; subset enumeration with bitmasks; range bitwise AND; two unique numbers; bitmask DP; maximum XOR pair.  
Skills: masks, shifts, XOR properties, signed integer behavior, and safe bit-width handling.

### 19. Intervals — target 20
Core coverage: merge intervals; insert interval; meeting rooms; minimum arrows; non-overlapping intervals; interval intersection; employee free time; car pooling; sweep-line event counting.  
Skills: endpoint conventions, sort order, overlap predicates, inclusive/exclusive boundaries, and sweep lines.

### 20. Math and Number Theory — target 25
Core coverage: GCD/LCM; primality and sieve; fast exponentiation; modular power; integer square root; trailing zeroes in factorial; happy number; count primes; modular inverses where appropriate; overflow-safe arithmetic.  
Skills: Euclid's algorithm, divisibility, modular arithmetic, numeric bounds, and proof of termination.

### 21. Advanced Algorithms — target 20
Core coverage: Fenwick tree; segment tree; KMP/Z-function; rolling hash; binary lifting; monotonic deque/stack applications; offline query processing; disjoint set union extensions; shortest-path variants; range query design.  
Skills: deriving the data structure from query/update needs, preprocessing, amortized bounds, and algorithm selection under constraints.

## Coverage requirements for ongoing authoring

1. Do not fill the catalogue only with beginner exercises. Include interview-style constraints, meaningful edge cases, and explicit trade-offs.
2. For each topic, reserve at least 30% of its planned allocation for CORE interview patterns and a further 20% for COMMON interview patterns. The remaining allocation can include foundations, topic breadth, and ADVANCED patterns. These are planning floors, not claims about employer frequency.
3. Spread CORE questions across difficulty: fundamentals should not all be EASY, and not every interview problem should be HARD. Use EASY/BEGINNER for entry patterns, MEDIUM for the principal interview workload, and HARD/ADVANCED for deeper variants.
4. Add the `interviewFocus` object to each question that is tagged CORE, COMMON, or ADVANCED. Include skill tags and likely interview round types. Do not invent company-frequency percentages.
5. Keep company-specific questions or tags separate from this general pattern taxonomy. Only add a named company attribution when supported by reliable, dated, public evidence and clearly indicate that past reports do not guarantee future questions.
6. Do not copy protected statements, editorial text, solutions, sample inputs/outputs, or proprietary test suites. All Codivara content must be independently authored or backed by an explicit redistribution license/permission.
7. Keep every question DRAFT / NOT_PUBLISHED. The existing V48–V53 identity, rights, duplicate-review, and authoring gates remain in force.
8. Do not run tests or compile reference solutions until the full authoring target is complete, following the user's current instruction. Never represent unexecuted test definitions as passing verification.
9. The 1,030 planned questions remain the bank target; interview tags are metadata on these questions, not extra problems and not additional count inflation.

## Current implementation

The first 50 drafts (10 Arrays and 40 Strings) now carry both `interviewFocus` and `learningPath` metadata. Their learning stages are independent of interview priority; foundation-level questions can also be CORE or COMMON. Their priority labels identify preparation value and skill patterns, not actual employer frequency. Upcoming packs must follow both this coverage matrix and the foundation-first sequence in the governing policy.
