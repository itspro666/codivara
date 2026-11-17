#!/usr/bin/env python3
"""Generate V30 problem-specific proof and edge-case workshops for DSA exercises."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
EXP={
'linked-lists-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Use two references that advance at different rates: `slow` moves one link and `fast` moves two links per iteration. If the list ends, `fast` or `fast.next` becomes null and no cycle exists. If a cycle exists, both references eventually enter it. Once inside a cycle of length `c`, the relative position changes by one modulo `c` on each iteration because fast advances one node farther than slow; therefore they must meet within at most `c` further iterations. Check for null before dereferencing `fast.next.next`.

The input's `cycleIndex` describes construction: when it is `-1`, the tail remains null-terminated; otherwise the tail points to the node at that zero-based index. The values themselves do not determine cycle membership, so duplicate values must not be used as a visited marker. Floyd's algorithm detects the cycle without modifying links and without allocating a set of node references. For an empty list there is no tail to connect.

**Boundary review.** Test `n=0`, one node without a cycle, one node pointing to itself, a two-node cycle, a tail pointing to the head, a tail pointing to an interior node, duplicate node values in an acyclic list, and a long acyclic chain. Validate `cycleIndex` is either `-1` or in `[0,n)`.

**Complexity.** Each pointer advances at most a constant number of steps per loop iteration; time is `O(n)` and auxiliary space is `O(1)`.''',
'monotonic-stack-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Maintain a deque of indices whose values are in non-increasing order from front to back. Before inserting index `i`, remove front indices smaller than `i-k+1`; they lie outside the current window and cannot contribute to any later window. Remove indices from the back while their values are less than or equal to the new value. Each removed index is dominated by the new one: the new value is at least as large and its index is later, so it remains inside every future window at least as long. The front is therefore the maximum-valued index among the current window. Once `i >= k-1`, emit that value.

Using `<=` when removing from the back keeps the newest copy of an equal maximum; using `<` keeps older equal values. Either policy yields the same maximum values, but the index invariant and expiry behavior should be consistent. Store indices, not just values, because only indices reveal when an element leaves the window. Each index enters and leaves the deque at most once, so the nested loops are amortized linear.

**Boundary review.** Test `k=1` (the input itself), `k=n` (one maximum), strictly increasing and decreasing arrays, all-equal values, duplicate maxima at a window boundary, negative-only input, and the maximum permitted `n`. Output exactly `n-k+1` values.

**Complexity.** Each element is enqueued once and removed at most once, giving `O(n)` time and `O(k)` deque space.''',
'prefix-sums-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Let `prefix[0]=0` and let `prefix[i]` be the sum of the first `i` values. A subarray ending immediately before position `i` has sum `K` exactly when an earlier prefix has value `prefix[i]-K`, because subtracting that earlier prefix removes all preceding elements. Maintain a frequency map of prefix sums already seen. At each position, first add the current prefix to the answer using the frequency of `prefix-K`, then insert the current prefix. Initializing `frequency[0]=1` accounts for subarrays beginning at index zero. Querying before inserting prevents the current prefix from matching itself as a zero-length subarray when `K=0`.

Negative and zero values make a two-pointer sliding window invalid because the running sum is not monotonic. Multiple equal prefix sums represent different start positions, so store counts rather than only the most recent index. Use signed 64-bit prefix sums and answer counts as promised; do not silently narrow intermediate additions or `prefix-K` if the stated value bounds could exceed the chosen type.

**Boundary review.** Test `n=0`, `K=0` with zeros, all-negative values, mixed signs, repeated prefix sums, no matches, all subarrays matching, and a subarray that starts at index zero. Compare with a quadratic brute-force oracle on small random arrays during local verification.

**Complexity.** The scan performs expected constant-time map operations per element: `O(n)` expected time and `O(n)` auxiliary space.''',
'problem-solving-patterns-1': '''## Correctness, proof, and edge-case walkthrough (V30)

Maintain a window `[left,right]` whose characters are all distinct. Store the most recent index of every ASCII character. When processing character `s[right]`, if its previous index is at least `left`, move `left` to one position after that occurrence; otherwise the new character does not invalidate the window. Then update its last-seen index and maximize `right-left+1`. The window remains duplicate-free because the only newly introduced duplicate is the current character, and moving past its previous occurrence removes that duplicate's earlier copy. Every valid substring ending at `right` must start at or after the updated `left`, so the current window is the longest valid substring ending there.

Never move `left` backward: a last-seen occurrence before the current window does not create a duplicate inside it. The input contract says ASCII characters, so a 128- or 256-entry table may be used if the encoding is explicit; a Unicode code-point implementation would require a different length/index contract. Empty input yields zero. If the input reader trims whitespace, it may incorrectly remove valid leading or trailing ASCII space characters, so preserve the line exactly.

**Boundary review.** Test empty input, one character, all unique characters, all identical characters, a repeat exactly at the left boundary, repeats only before the current window, spaces/punctuation, and strings near the maximum length.

**Complexity.** Each index is processed once and `left` advances at most `n` times: expected `O(n)` time and `O(min(n, alphabet size))` map/table space.''',
'problem-solving-patterns-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Place pointers at the smallest and largest remaining indices. Because the array is non-decreasing, `a[left]+a[right]` is the largest pair sum that uses the current left index and the smallest pair sum that uses the current right index. If the sum is too small, no pair with this left value and any remaining right endpoint can reach the target, so discard the left index. If the sum is too large, no pair with this right value and any remaining left endpoint can be small enough, so discard the right index. Equality proves a valid pair because the loop maintains `left < right`, which guarantees distinct indices.

The sum must be computed in a wider integer type than the input when adding two signed 32-bit values could overflow. Duplicates are permitted, but one occurrence cannot be reused: `[3]` with target `6` is `NO`, while `[3,3]` is `YES`. The sorted-input precondition is essential to both elimination steps; do not apply this reasoning to an arbitrary array without sorting it first and considering whether output indices are required.

**Boundary review.** Test `n=0`, `n=1`, exactly two values, equal-valued distinct positions, negative numbers, targets below/above all possible sums, and a pair at opposite ends. Include a large positive sum and a large negative sum to exercise widened arithmetic.

**Complexity.** Each iteration moves one pointer inward, so time is `O(n)` and auxiliary space is `O(1)`.''',
'queues-and-deques-1': '''## Correctness, proof, and edge-case walkthrough (V30)

Represent the queue with a fixed array, a `front` index and a `size`. The logical back position is `(front+size) mod capacity`. Enqueue writes at that position and increments size; dequeue reads the front, advances `front` modulo capacity and decrements size. `FRONT` reads without changing state. The invariant is that the `size` consecutive circular slots beginning at `front` contain the queue elements in FIFO order. Each operation preserves this invariant, including when the physical array wraps from its final slot to index zero.

Check empty and full conditions using size before reading or writing. A full enqueue must print `FULL` and leave every queue field unchanged; an empty dequeue must print `EMPTY` and leave the queue empty. A capacity of zero makes modulo arithmetic invalid, so the contract or input validator must require a positive capacity before processing commands. Duplicate values are ordinary queue entries and must not be collapsed.

**Boundary review.** Test capacity one, fill then reject, dequeue then enqueue after wraparound, several wraparounds, front without removal, repeated values, empty dequeue, empty front, and `EMPTY` before/after each transition. Compare command output line-by-line with a simple reference FIFO queue.

**Complexity.** Enqueue, dequeue, front and isEmpty each take `O(1)` time. Storage is `O(capacity)` for the fixed buffer and `O(1)` for state.''',
'queues-and-deques-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Keep a FIFO queue of characters that have appeared but may still be the first unique character, plus a frequency count for each of the 26 lowercase letters. When a character arrives, increment its count and append it to the queue. While the queue front has a count greater than one, remove it: it can never become unique again because frequencies only increase. After this cleanup, the queue front, if present, is exactly the earliest character in arrival order whose frequency is one; otherwise output `#`. This invariant is preserved after every prefix of the stream.

Do not remove a character merely because it is not currently at the front; a later character may become the first unique character after earlier candidates repeat. A frequency table alone cannot preserve arrival order. The stream is lowercase English and non-empty according to the contract, so a 26-entry array is sufficient; reject other characters rather than indexing outside it. Output contains one answer per input character, separated by single spaces.

**Boundary review.** Test one character, all distinct, all identical, the first character repeating, no unique character at several consecutive steps, a later character becoming first unique, and a long stream with repeated letters. For `aabc`, the per-prefix answers are `a`, `#`, `b`, `b`.

**Complexity.** Each character is inserted once and removed at most once: `O(n)` time and `O(min(n,26))` queue/frequency space.''',
'quicksort-1': '''## Correctness, proof, and edge-case walkthrough (V30)

Use the last element as pivot and maintain a boundary `i` such that every element in the processed region before or at `i` is strictly smaller than the pivot. Scan `j` from the left endpoint up to (but not including) the pivot. When `a[j] < pivot`, increment `i` and swap `a[i]` with `a[j]`; this extends the smaller-than region by one without moving the pivot. When the scan ends, swap the pivot into `i+1`. Every value before its final index is now smaller than the pivot, and every value after it is greater than or equal to the pivot. Return `i+1`.

This partition operation does not sort either side, and several valid output arrays may satisfy the same partition contract. A verifier should check the pivot index is in range, the value there equals the original last value, all values left are strictly smaller, and all values right are greater than or equal. Duplicate values equal to the pivot belong on the right under this exact strict comparison. For `n=0`, there is no final pivot; the parser/problem contract must define an empty-case response or reject the input rather than accessing `a[-1]`.

**Boundary review.** Test one element, already partitioned values, reverse order, all values smaller, all values equal to pivot, many duplicates, negative values, and pivot minimum/maximum. Verify the array is a permutation of the input.

**Complexity.** One scan of `n-1` values gives `O(n)` time and `O(1)` auxiliary space.''',
'quicksort-2': '''## Correctness, proof, and edge-case walkthrough (V30)

A three-way partition divides the current interval into values less than the pivot, equal to the pivot, and greater than the pivot. After partitioning, the equal region is already in its final position relative to all values in that interval; it must not be recursively sorted again. Recursively sort only the less-than and greater-than regions. Induction on interval size establishes correctness: intervals of size zero or one are sorted, and if both outer regions are sorted, concatenating them around the equal region produces a non-decreasing interval.

Randomizing the pivot (or shuffling once before sorting) prevents an adversarial fixed input order from consistently forcing extreme pivots, but it does not remove the theoretical quadratic worst case. Three-way partitioning is particularly useful for duplicate-heavy arrays because all pivot-equal values are removed from recursion in one pass. The output contract is deterministic sorted values even though the internal pivot sequence may be random. Avoid using `rand() % n` without considering bias/quality in security-sensitive contexts; sorting does not need cryptographic randomness.

**Boundary review.** Test `n=0`, one value, all values equal, two distinct values, sorted and reverse-sorted arrays, many duplicates, negative values, and maximum input size. Check output is non-decreasing and is a permutation of all input occurrences.

**Complexity.** Expected time is `O(n log n)` with suitably randomized pivots; worst-case time is `O(n²)`. Expected recursion depth is `O(log n)`, while worst-case depth can be `O(n)`.''',
'recursion-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Process the `n` input positions in a fixed order and make one binary decision at each position: exclude the value or include it in the current path. After the final position, emit the path. Every subset has exactly one decision vector of length `n`, so every subset is generated. Two different decision vectors differ at some position and therefore represent different subsets because all input values are distinct. The number of complete decision vectors is `2^n`, including the all-exclude vector that emits `-` for the empty subset.

The required order is increasing bitmask order, where input position `i` corresponds to bit `i`. A recursive include/exclude traversal should not assume its natural DFS order matches that bitmask order; either enumerate masks from zero upward or map recursion decisions to the specified bit order and prove the traversal order. Emit members in original input order by scanning bit positions from low to high. Because the output is exponential, enforce the small-`n` constraint and use a sufficiently wide integer for the mask; shifting by the type width is undefined or invalid in several languages.

**Boundary review.** Test `n=0` (one `-` line), `n=1`, negative and zero elements, a list with distinct values, and the largest permitted `n`. Confirm exactly `2^n` lines and the first/last masks are empty/full.

**Complexity.** There are `2^n` subsets and up to `n` values emitted per subset, so total output time is `O(n·2^n)` and recursion/path state is `O(n)`, excluding output storage.''',
'shortest-paths-1': '''## Correctness, proof, and edge-case walkthrough (V30)

Dijkstra's algorithm repeatedly finalizes the not-yet-finalized vertex with the smallest tentative distance. Because all edge weights are non-negative, no path that reaches this vertex later through another unsettled vertex can improve its distance: that alternative path would have to add a non-negative edge to a prefix whose tentative distance is already at least as large. Therefore the popped minimum is the true shortest distance. Relaxing each outgoing edge updates a neighbor when the path through the current vertex is better. A min-heap may contain stale entries, so skip an entry when its popped distance differs from the current best-known distance.

The graph is directed; store only the supplied `u → v` edge. Initialize the source to zero and every other vertex to infinity. A vertex that remains infinite after the heap empties prints `INF`. Check addition overflow before computing `distance[u] + weight`; even non-negative weights can produce a path sum beyond the chosen integer type. Zero-weight edges are allowed and do not break the non-negative-weight proof. A negative edge invalidates the algorithm's finalization guarantee.

**Boundary review.** Test one vertex, no edges, unreachable vertices, a zero-weight edge, equal shortest routes, a longer route discovered first then improved, parallel edges, large weights, and a directed edge whose reverse is absent. Check the source distance remains zero.

**Complexity.** With an adjacency list and binary heap, time is `O((V+E) log V)` (or `O(E log V)` under common heap accounting) and graph/heap storage is `O(V+E)`.''',
'shortest-paths-2': '''## Correctness, proof, and edge-case walkthrough (V30)

After at most `n-1` full relaxation passes, every shortest simple path from the source has had all its edges propagated: a simple path contains at most `n-1` edges. If no update occurs during a pass, all reachable shortest distances are already stable and the algorithm can stop early. A further successful relaxation on an edge `u → v` with finite `dist[u]` indicates that a cheaper walk still exists after all simple-path lengths have been considered; the improvement must be caused by a negative-weight cycle reachable from the source. Requiring `dist[u]` to be finite is essential: a negative cycle in a disconnected component must not be reported.

Never add a weight to the infinity sentinel. Use a sufficiently wide distance representation and guard additions against overflow for the stated integer bounds. The final scan is read-only; it reports whether any reachable negative cycle exists, not how many cycles there are or which vertices belong to them. Self-loops with negative weight are detected; zero- or positive-weight cycles are not negative cycles.

**Boundary review.** Test no edges, a reachable negative self-loop, a reachable multi-vertex negative cycle, a disconnected negative cycle, a graph with negative edges but no negative cycle, a zero-weight cycle, and a shortest path that improves on every early pass. Include a source with no outgoing edges.

**Complexity.** Up to `n-1` passes and one final scan inspect all `m` edges: `O(VE)` time and `O(V)` auxiliary distance storage, excluding edge storage.''',
'sliding-window-1': '''## Correctness, proof, and edge-case walkthrough (V30)

Compute the sum of the first `k` elements as the first candidate. When the window shifts one place right, its new sum equals the old sum minus the outgoing value plus the incoming value; all other elements are shared and cancel. Repeating this update visits every window of exactly `k` consecutive elements, so maintaining the largest observed sum returns the required maximum. Initialize the maximum from the first complete window rather than zero because all values may be negative.

The window width is fixed and the input guarantees `1 <= k <= n`, so at least one candidate window exists. Use a sum type wide enough for `k` signed 32-bit values; adding into a 32-bit accumulator can overflow even though every element is valid. The output is the maximum over fixed-width windows, not the maximum subarray of arbitrary length. Do not shrink or expand the window based on the sum because negative values invalidate that strategy.

**Boundary review.** Test `k=1`, `k=n`, one-element input, all-negative values, all-positive values, a maximum window in the middle, repeated equal maxima, and values near signed 32-bit limits. Confirm exactly `n-k+1` candidate windows are evaluated.

**Complexity.** The initial sum takes `O(k)` and each of the remaining `n-k` windows takes constant work: `O(n)` time and `O(1)` auxiliary space.''',
'sliding-window-2': '''## Correctness, proof, and edge-case walkthrough (V30)

Maintain a window `[left,right]` with no repeated Unicode code points, and a map from code point to its most recent position. When a code point reappears at position `right`, move `left` to one past the previous occurrence only if that occurrence is still inside the current window. This removes the earlier duplicate while preserving the longest valid suffix ending at `right`. If its previous occurrence lies before `left`, the current window remains valid and must not be shortened. Updating the last-seen position and recording the maximum window length after this adjustment yields the length of the longest duplicate-free substring.

The contract measures Unicode code points, not UTF-8 bytes, UTF-16 code units or grapheme clusters. In JavaScript and Java, a naïve string index may count UTF-16 code units; in Python, string iteration counts Unicode code points. Implementations in UTF-16 languages should iterate code points and maintain code-point positions. A composed character and a base character plus combining mark are distinct code-point sequences under this contract even if they look similar.

**Boundary review.** Test empty input, one ASCII character, repeated ASCII characters, supplementary-plane symbols, combining marks, mixed scripts, a repeat inside versus before the current window, and a long all-distinct sequence. Preserve leading/trailing spaces if the line is valid input.

**Complexity.** Each code point is processed once and the left boundary only advances: expected `O(n)` time and `O(min(n, alphabet size))` map storage.'''
}

def hx(value:str)->str: return 'CONVERT(0x'+value.encode('utf-8').hex()+' USING utf8mb4)'
for slug, section in EXP.items():
    path=DSA/'exercises'/f'{slug}.md'; body=path.read_text(encoding='utf-8')
    if 'machine_io_candidate: true' not in body[:300]: raise SystemExit(f'{slug}: not an executable candidate')
    marker='## Correctness, proof, and edge-case walkthrough (V30)'
    if marker not in body:
        where='\n## Editorial checks before publication'
        if where not in body: raise SystemExit(f'{slug}: missing editorial review section')
        body=body.replace(where,'\n\n'+section+where,1)
        path.write_text(body,encoding='utf-8')
rows=[]
for slug in sorted(EXP):
    body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    guide=body.split('## Guided solution (DRAFT)',1)[1].split('\n## Correctness, proof, and edge-case walkthrough (V30)',1)[0].strip()
    solution=guide+'\n\n'+EXP[slug].split('\n',1)[1].strip()
    topic=re.search(r'topic: ([a-z0-9-]+)',body[:300]).group(1)
    rows.append({'slug':slug,'topic':topic,'solutionMarkdown':solution,
                 'sourceSha256':hashlib.sha256(body.encode()).hexdigest(),
                 'solutionSha256':hashlib.sha256(solution.encode()).hexdigest()})
manifest={'schemaVersion':1,'migration':'V30__deepen_dsa_patterns_and_data_structures.sql',
          'status':'DRAFT','reviewRequired':True,'exerciseCount':len(rows),'exercises':rows}
(DSA/'exercise-quality-expansion-v30.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sql=['-- V30 adds a fourth, problem-specific DSA exercise editorial expansion batch.',
     '-- Updates only matching DRAFT exercise rows still pending source review.',
     '-- No content is approved or published by this migration.']
for row in rows:
    sql += ['UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id',
            f'SET e.solution_markdown={hx(row["solutionMarkdown"])}',
            f'WHERE e.slug={hx(row["slug"])} AND t.slug={hx(row["topic"])}',
            "  AND e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=e.topic_id AND s.source_review_status='PENDING');"]
(ROOT/'backend/src/main/resources/db/migration/V30__deepen_dsa_patterns_and_data_structures.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
print(f'V30 exercise-quality expansion generated: {len(rows)} topic-specific DRAFT solution workshops')
