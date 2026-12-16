#!/usr/bin/env python3
"""Generate V29 problem-specific proof and edge-case workshops for DSA exercises."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
EXP={
'depth-first-search-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Use three colors for directed DFS: WHITE means not entered, GRAY means active on the current DFS path, and BLACK means fully processed. Mark a vertex GRAY before exploring its outgoing edges. An edge to a GRAY vertex closes a path back to an ancestor (or to the current vertex itself), so it proves a directed cycle. An edge to BLACK does not prove a cycle: that vertex belongs to a path already completed and need not be an ancestor. When all outgoing edges are processed, change the vertex to BLACK. Starting DFS from every remaining WHITE vertex is necessary because a cycle may lie in a disconnected component.

For up to 100,000 vertices, recursive depth can exceed a language's safe call stack. An iterative DFS must preserve entry and exit events: push an enter marker when descending, and mark a vertex BLACK only after all of its outgoing edges have been examined. Marking a vertex complete immediately when it is pushed is incorrect because it loses the distinction between an active ancestor and a finished node. Parallel edges are harmless; a self-loop is a cycle.

**Boundary review.** Test no edges, one isolated vertex, a self-loop, a two-vertex cycle, a directed acyclic chain, a DAG with a cross edge to a BLACK vertex, a cycle in a disconnected component, and parallel edges without a return path. Validate all endpoints in `[0,n)`.

**Complexity.** Every vertex changes color at most twice and every directed edge is inspected once, giving `O(V+E)` time and `O(V+E)` storage for adjacency and traversal state.''',
'dynamic-programming-1': '''## Correctness, proof, and edge-case walkthrough (V29)

Let `dp[x]` be the minimum number of coins whose values sum to `x`, with `dp[0]=0` and all positive amounts initially unreachable. Any non-empty optimal representation of amount `x` ends with some denomination `c <= x`; removing that final coin leaves a representation of `x-c`. If the predecessor were not optimal, replacing it with a better one would improve the representation of `x`, contradicting optimality. Thus `dp[x] = 1 + min(dp[x-c])` over reachable predecessors. Evaluating amounts in increasing order ensures each predecessor is already known. Since denominations may be reused without limit, each amount may consider every denomination; this is the unbounded variant.

Do not confuse this with 0/1 coin change, where each physical coin may be used once. Also avoid using a finite sentinel that can overflow when adding one; check predecessor reachability before incrementing. Duplicate denomination values do not change the answer, though they repeat work. The answer for amount zero is zero, including when no denomination can make a positive amount.

**Boundary review.** Check amount zero, a denomination equal to the target, a target smaller than every denomination, an impossible target, denomination one, duplicate denominations, and a target at the maximum constraint. Include non-canonical coin systems such as `{1,3,4}` for amount `6` to catch greedy-only solutions.

**Complexity.** For `A` amounts and `n` denominations, the straightforward recurrence costs `O(A·n)` time and `O(A)` space.''',
'dynamic-programming-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Let `dp[i][j]` be the LCS length of prefixes `A[0..i)` and `B[0..j)`. If either prefix is empty, the answer is zero. If the final characters match, an optimal common subsequence can include that matching character: removing it from both prefixes leaves an LCS of the two shorter prefixes, so the value is `1 + dp[i-1][j-1]`. If the final characters differ, a common subsequence cannot use both final characters as a matched pair; at least one of them is unused, so the optimum is the larger of dropping the last character of A or dropping the last character of B. Filling rows and columns in increasing order ensures all dependencies have already been computed.

The exercise asks for the length only, not the subsequence itself. Two rolling rows are sufficient because row `i` depends only on row `i-1` and the current row's previous column; initialize the zero row and column to zero. If using a full table, ensure the dimensions are `(len(A)+1) × (len(B)+1)` so empty prefixes are represented. Empty input lines are meaningful empty strings and should not be skipped by a whitespace-token parser if the agreed input protocol uses two lines.

**Boundary review.** Test both strings empty, one empty, identical strings, disjoint alphabets, one-character matches, repeated characters, and the maximum permitted lengths. Include cases where a longest common subsequence is not contiguous.

**Complexity.** The full table costs `O(|A|·|B|)` time and space; a rolling-row implementation retains `O(min(|A|,|B|))` auxiliary space for length only.''',
'frequency-counting-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Count each distinct value exactly once in a frequency map. Define the ranking key as `(-frequency, value)`: sorting this key ascending orders larger frequencies first and, among equal frequencies, smaller numeric values first. Taking the first `k` distinct entries therefore produces exactly the required ranking. The tie-break must be based on numeric value, not on the order in which a hash map happens to enumerate keys. A bounded min-heap can reduce the selection cost when `k` is much smaller than the number of distinct values, but its root ordering must represent the worst retained candidate so that a better value can replace it.

The contract permits repeated inputs and requires the selected values themselves to be unique because ranking is over distinct values. `k` is guaranteed not to exceed the number of distinct values, but the parser should still reject invalid values rather than indexing past the candidate list. Frequency counters must hold up to `n`, and the comparator must avoid subtraction-based comparisons that can overflow for extreme signed integers.

**Boundary review.** Check `k=1`, `k` equal to the distinct count, all values equal, all values unique, a tie at the cutoff, negative values, zero, and a high-frequency value that appears late in the input. Verify ties use ascending numeric value regardless of insertion order.

**Complexity.** Counting is expected `O(n)`. Sorting `u` distinct values costs `O(u log u)` time and `O(u)` storage; a carefully ordered size-`k` heap costs `O(u log k)` selection time, plus `O(k log k)` to emit descending rank order.''',
'graph-representations-1': '''## Correctness, proof, and edge-case walkthrough (V29)

Create exactly `n` adjacency lists, one for each vertex. For every directed input edge `u → v`, append `v` to the list for `u` and do not append `u` to the list for `v`; direction is part of the graph. Sorting each list after input guarantees the output order is ascending without changing which edges are represented. The outer output loop must visit all vertices from `0` through `n-1`, including vertices with no outgoing edges, and print `-` for an empty list. This makes the output deterministic even when the input edges arrive in arbitrary order.

The stated duplicate policy preserves repeated edge records. Therefore do not silently convert each adjacency list to a set: two identical input edges must appear twice in the output. A self-loop appears in its own vertex list. Validate both endpoints before indexing; malformed endpoints should be rejected rather than ignored or used to corrupt another row. If the graph were undirected, each logical edge would be inserted twice, but that is a different contract.

**Boundary review.** Test `m=0`, one isolated vertex, all vertices isolated, a self-loop, parallel edges, edges in descending input order, a vertex with many outgoing neighbors, and the maximum vertex label `n-1`. Confirm there is exactly one output line for every vertex.

**Complexity.** Building the lists is `O(V+E)`. Sorting costs `Σ O(deg(v) log deg(v))`; storage is `O(V+E)`, including empty vertex lists and all preserved edge entries.''',
'greedy-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Sort arrival times and departure times independently. Maintain `i` for the next arrival, `j` for the next departure, and `active` for trains currently occupying platforms. If the next arrival is strictly earlier than the next departure, a train arrives before any platform is released, so increment `active`, update the maximum, and advance `i`. Otherwise process the departure first: decrement `active` and advance `j`. The `otherwise` branch deliberately includes equality because the statement says a departure at time `t` frees a platform for an arrival at time `t`. The maximum active count is exactly the minimum number of platforms needed: it is a lower bound at the busiest instant, and allocating that many platforms always accommodates the sweep.

Parse HHMM as a comparable time-of-day integer only under the same-day convention in the prompt. The exercise does not define overnight departures; do not invent wrap-around semantics. For valid train intervals, a departure should not precede its own arrival. Equal-time arrivals and departures require the stated departure-first ordering. If all trains share a time boundary, the event order prevents counting a just-freed platform twice.

**Boundary review.** Test one train, all non-overlapping trains, all simultaneous arrivals, departure equal to a later arrival, multiple trains with identical arrival/departure times, sorted and reverse-sorted arrays, and the maximum `n`. Confirm the running count never becomes negative for valid intervals.

**Complexity.** Sorting both arrays costs `O(n log n)` time; the two-pointer sweep is `O(n)`. The sorted arrays use `O(n)` storage, or can be sorted in place if the parser already provides mutable arrays.''',
'hash-tables-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Use a canonical signature for each lowercase word: either its 26-letter frequency vector or a sorted copy of its characters. Two words are anagrams exactly when every letter occurs the same number of times, so their signatures are equal if and only if they belong to the same anagram group. Traverse input words in original order and append each word to the group associated with its signature. To preserve the specified output order, also record the first time each signature appears, or use an insertion-ordered map. Since words are appended as they are read, the order within each group is automatically the original input order.

A plain unordered hash-map iteration does not guarantee group order and can make output nondeterministic. Sorting the groups afterward by their first word is not equivalent when first appearance is the rule. Repeated identical words must remain repeated entries; do not deduplicate a group. The lowercase-English constraint allows a fixed 26-entry counter, but validate the input alphabet before indexing the counter.

**Boundary review.** Check `n=0`, one word, all words in one group, every word in a separate group, repeated identical words, empty strings if the line grammar permits them, and anagrams with different character order. Include words whose signatures collide only if the implementation's key encoding is ambiguous; serialize counters with unambiguous separators or fixed-width fields.

**Complexity.** For total character count `C` and `u` words, signature construction is `O(C)` with frequency vectors or `O(Σ |w| log |w|)` when sorting each word. Group storage is `O(C+u)`.''',
'heaps-and-priority-queues-1': '''## Correctness, proof, and edge-case walkthrough (V29)

Maintain a min-heap containing at most `k` values. After processing any prefix of the input, the heap invariant is that it contains the `k` largest values seen so far, or all values seen so far when the prefix has fewer than `k` elements. Insert the next value; if the heap grows beyond `k`, remove its minimum. That removed value is no larger than each of the retained `k` candidates, and no value discarded earlier can become one of the `k` largest after more inputs arrive: at least `k` retained values were already greater than or equal to it. By induction the invariant holds after the full scan. Sorting or extracting the final `k` retained values in descending order produces the required output.

The heap stores occurrences, not distinct keys. If the input contains repeated values, repeated copies may appear in the output when they rank among the largest occurrences. Do not use a set or a frequency map for this task. When `k=n`, every value remains and the method is equivalent to sorting the full array; when `k=1`, the heap contains the current maximum. Avoid subtraction comparators for signed integers because overflow can reverse ordering.

**Boundary review.** Test `k=1`, `k=n`, all values equal, duplicate maxima, negative-only inputs, values at signed 32-bit limits, ascending and descending streams, and `n=1`. Confirm output has exactly `k` values in non-increasing order.

**Complexity.** Each input value causes at most one heap insertion and one removal: `O(n log k)` time, plus `O(k log k)` to order the retained values for output; heap storage is `O(k)`.''',
'heaps-and-priority-queues-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Insert the first remaining element from each non-empty list into a min-heap, tagged with its source-list index and position. The heap root is the smallest unconsumed head among all lists. Because each source list is sorted, every unconsumed element in that list is at least its current head. Thus the root is the smallest value remaining globally and is safe to append to the output. Advance only that source list and insert its next element if one exists. Repeating this argument inductively emits the complete multiset in non-decreasing order, exactly once per input element.

Empty lists contribute no heap entry; `k=0` therefore produces an empty result if admitted by the input format. Equal values may be extracted in any order unless the contract specifies stable source-order ties; the source/list/index tuple can provide a deterministic tie order. Do not insert every value initially, which would turn the working structure into an `O(N)` heap instead of an `O(k)` frontier. Validate each list length and its sorted precondition if the judge contract treats malformed input as an error.

**Boundary review.** Test no lists, all lists empty, one non-empty list, one element per list, duplicate values across lists, negative values, a single list containing all values, and `k` larger than the total element count. Confirm the output count equals the sum of list lengths.

**Complexity.** Every one of `N` values is inserted and removed once, each heap operation costs `O(log k)`, so time is `O(N log k)` and working heap space is `O(k)`, excluding the input and output buffers.''',
'linear-search-2': '''## Correctness, proof, and edge-case walkthrough (V29)

If `n=0`, print the explicitly specified token `EMPTY` before attempting to read or initialize from an array element. Otherwise initialize both `minimum` and `maximum` to the first value. After processing any non-empty prefix, maintain the invariant that these variables are respectively the smallest and largest values in that prefix. For each next value `x`, replace the minimum if `x` is smaller and replace the maximum if `x` is larger. The invariant is preserved, and after the final value the two variables are the extrema of the entire input. Initializing from the first value is essential because the domain includes negative values and the full signed 64-bit range.

The input format says the second line contains values when `n>0`; robust parsing should tolerate ordinary whitespace between integers without accidentally treating an absent second line as a numeric zero. The empty case is a distinct output contract, not the pair `0 0`. Comparisons do not require arithmetic on the values, so avoid computing `max-min`, which could overflow for extreme endpoints.

**Boundary review.** Test `n=0`, one element, all negative values, all positive values, all equal values, extrema at both signed 64-bit limits, and a maximum-size input. Confirm the output is `min max` in that order and no value is narrowed to 32 bits.

**Complexity.** The scan reads each value exactly once: `O(n)` time and `O(1)` auxiliary space.''',
'merge-sort-2': '''## Correctness, proof, and edge-case walkthrough (V29)

Maintain two indices pointing to the smallest unconsumed value in each sorted input. At every step, append the smaller front value (choose the left input on equality if stable source ordering is required) and advance only that input's index. The selected value is the smallest among all unconsumed values because each remaining suffix is itself sorted; therefore the output prefix remains sorted and no smaller unconsumed value is skipped. Once one input is exhausted, the other suffix can be appended unchanged. Every input index advances exactly once, so every occurrence—including duplicates—is preserved.

Do not advance both indices on equality: that would drop one occurrence. The arrays may individually be empty, and the case where both are empty must still print a valid empty output line. The method assumes non-decreasing input; it is not a replacement for sorting arbitrary arrays. If an output delimiter is required, avoid leading/trailing spaces and ensure newline behavior matches the judge's whitespace-tolerant contract.

**Boundary review.** Check both arrays empty, either side empty, one element on each side, disjoint value ranges, identical arrays, duplicate runs spanning both inputs, negative values, and maximum combined length. Confirm the output length is exactly `n+m`.

**Complexity.** Each element is copied once, giving `O(n+m)` time and `O(n+m)` output storage; the merge pointers require `O(1)` extra working space.''',
'minimum-spanning-trees-1': '''## Correctness, proof, and edge-case walkthrough (V29)

Kruskal's algorithm processes edges in non-decreasing weight order and adds an edge only when its endpoints are in different disjoint-set components. The accepted edge therefore joins two previously disconnected forest components and cannot create a cycle. The cut property says that a lightest edge crossing a cut is safe for some minimum spanning tree; at each step, the next edge Kruskal accepts is a minimum-weight edge connecting two current components, so adding it preserves the possibility of extending the forest to an MST. Once `n-1` edges have been accepted, the forest is a spanning tree and its total weight is minimum.

The graph is guaranteed connected, but a defensive implementation can still verify that exactly `n-1` edges were accepted; otherwise the input violates the precondition. Use path compression and union by rank/size. Weights are non-negative 64-bit values and the sum may exceed a signed 32-bit range; promote before addition and choose a result type proven sufficient by the maximum `n` and edge weight. Self-loops and cycle-forming parallel edges are naturally rejected by DSU.

**Boundary review.** Test `n=1,m=0` (total zero), a tree input with exactly `n-1` edges, multiple equal-weight alternatives, parallel edges, self-loops, a very large edge weight, and a dense graph with many rejected edges. Confirm the algorithm does not stop after seeing `n-1` input edges—only after accepting `n-1` edges.

**Complexity.** Sorting costs `O(E log E)`; DSU operations add `O(E α(V))`. Storage is `O(V+E)` for vertices and edges.''',
'minimum-spanning-trees-2': '''## Correctness, proof, and edge-case walkthrough (V29)

The required output describes only whether all edge weights are pairwise distinct. Copy the `m` weights, sort them in non-decreasing order, and scan adjacent pairs. If any adjacent values are equal, at least one weight is repeated and the output is `REPEATED_WEIGHTS`; if no adjacent pair is equal, every weight occurs once and the output is `DISTINCT_WEIGHTS`. Sorting makes every duplicate pair adjacent, so the scan is both necessary and sufficient for this specific predicate.

Do not report that repeated weights prove an MST is non-unique. They do not: repeated edges that never compete across a relevant cut can still leave a unique MST. Conversely, pairwise-distinct weights are sufficient for MST uniqueness under the connected undirected graph assumption. The exercise intentionally asks only for the distinct-weight condition. The empty edge set is vacuously pairwise distinct and should return `DISTINCT_WEIGHTS` when `m=0` is accepted. Preserve signed weight comparisons if the input domain includes negative values; the stated constraint does not specify a non-negative-only range.

**Boundary review.** Test zero edges, one edge, all unique weights, two repeated equal weights, multiple duplicate groups, repeated weights on unrelated edges, negative values if permitted by the parser, and maximum `m`. Confirm output has exactly one of the two specified tokens.

**Complexity.** Sorting the `m` weights takes `O(E log E)` time and `O(E)` storage for a copied array; an in-place sort uses only its implementation-dependent sorting workspace.''',
'monotonic-stack-1': '''## Correctness, proof, and edge-case walkthrough (V29)

Maintain a stack of indices whose next strictly warmer day has not yet been found. Process days from left to right. While the current temperature is strictly greater than the temperature at the stack top, pop that earlier index `j` and set its answer to `i-j`. The current day is the first warmer day for `j`: it is warmer by the loop condition, and every day between `j` and `i` was already processed without resolving `j`, so none was warmer. Once all smaller unresolved temperatures are removed, push the current index. Equal temperatures are not popped because the required day must be strictly warmer, not merely equal. Any index left in the stack at the end has no warmer day to its right and retains answer zero.

The stack temperatures are non-increasing from bottom to top. Each index is pushed once and popped at most once, which is why the nested while loop is linear overall. Store indices rather than temperatures so the waiting distance can be computed. The answer array must be initialized to zero; unpopped indices then already have the correct result.

**Boundary review.** Test one day, strictly increasing temperatures, strictly decreasing temperatures, all equal temperatures, repeated plateaus followed by a warmer day, and a warmer day at the final position. Confirm equal values do not resolve one another and the output has exactly `n` waits.

**Complexity.** Every index enters and leaves the stack at most once, giving amortized `O(n)` time and `O(n)` auxiliary space.'''
}

def hx(value:str)->str: return 'CONVERT(0x'+value.encode('utf-8').hex()+' USING utf8mb4)'
for slug, section in EXP.items():
    path=DSA/'exercises'/f'{slug}.md'; body=path.read_text(encoding='utf-8')
    if 'machine_io_candidate: true' not in body[:300]: raise SystemExit(f'{slug}: not an executable candidate')
    marker='## Correctness, proof, and edge-case walkthrough (V29)'
    if marker not in body:
        where='\n## Editorial checks before publication'
        if where not in body: raise SystemExit(f'{slug}: missing editorial review section')
        body=body.replace(where,'\n\n'+section+where,1)
        path.write_text(body,encoding='utf-8')
rows=[]
for slug in sorted(EXP):
    body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    guide=body.split('## Guided solution (DRAFT)',1)[1].split('\n## Correctness, proof, and edge-case walkthrough (V29)',1)[0].strip()
    solution=guide+'\n\n'+EXP[slug].split('\n',1)[1].strip()
    topic=re.search(r'topic: ([a-z0-9-]+)',body[:300]).group(1)
    rows.append({'slug':slug,'topic':topic,'solutionMarkdown':solution,
                 'sourceSha256':hashlib.sha256(body.encode()).hexdigest(),
                 'solutionSha256':hashlib.sha256(solution.encode()).hexdigest()})
manifest={'schemaVersion':1,'migration':'V29__deepen_dsa_advanced_exercise_solutions.sql',
          'status':'DRAFT','reviewRequired':True,'exerciseCount':len(rows),'exercises':rows}
(DSA/'exercise-quality-expansion-v29.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sql=['-- V29 adds a third, problem-specific DSA exercise editorial expansion batch.',
     '-- Updates only matching DRAFT exercise rows still pending source review.',
     '-- No content is approved or published by this migration.']
for row in rows:
    sql += ['UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id',
            f'SET e.solution_markdown={hx(row["solutionMarkdown"])}',
            f'WHERE e.slug={hx(row["slug"])} AND t.slug={hx(row["topic"])}',
            "  AND e.status='DRAFT' AND e.editorial_status='DRAFT'\n            AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=t.id AND s.source_review_status='PENDING');"]
(ROOT/'backend/src/main/resources/db/migration/V29__deepen_dsa_advanced_exercise_solutions.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
print(f'V29 exercise-quality expansion generated: {len(rows)} topic-specific DRAFT solution workshops')
