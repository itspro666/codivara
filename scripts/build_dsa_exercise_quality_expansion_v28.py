#!/usr/bin/env python3
"""Generate V28 problem-specific proof and edge-case workshops for DSA exercises."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
EXP={
'backtracking-1': '''## Correctness, proof, and edge-case walkthrough (V28)

Sorting the input lets equal values be handled as one decision group. Compress the sorted values into pairs `(value, frequency)`. At each distinct value, choose a multiplicity from zero through its frequency, append that many copies to the current path, recurse to the next distinct value, and then remove those copies before exploring the next choice. Every subset corresponds to exactly one multiplicity choice for each distinct value, so no subset is omitted. Two different choice vectors cannot produce the same value sequence because the count of at least one distinct value differs; therefore no output is duplicated. The empty choice vector produces the required `-` line.

Because values are selected in ascending order and copies of each value are appended together, each path is internally non-decreasing. The problem additionally requires the subset lines themselves to be lexicographically ordered. A traversal order over multiplicity counts must be proved to match that exact comparator; the safest implementation is to collect canonical sequences and sort them with the specified lexicographic ordering before printing. Do not assume DFS order is automatically identical to the required output ordering.

**Boundary review.** For `n=0`, emit only `-`. For all-equal input of length `n`, emit exactly `n+1` subsets. For all-distinct input, there are `2^n` subsets. Include negative values and a duplicate group at the beginning and end. Be careful that an empty subset sorts before every non-empty sequence under the stated convention.

**Complexity.** There can be `2^n` distinct subsets in the worst case and each output line may contain `O(n)` values, so worst-case time including output construction is `O(n·2^n)`; working recursion/path state is `O(n)`, excluding stored output.''',
'backtracking-2': '''## Correctness, proof, and edge-case walkthrough (V28)

Place exactly one queen in each row, processing rows from top to bottom. A partial placement is represented by the selected column in each earlier row. A candidate at `(r,c)` is legal precisely when its column is unused and neither diagonal identifier `r-c` nor `r+c` is occupied. Two queens attack one another only if they share a column or one of these diagonal identifiers; rows are already unique because recursion advances one row at a time. Consequently every recursive branch is a valid partial board, and every valid complete board is reached by the unique sequence of its row-column choices. Count one only when `r == n`, after all rows have been assigned.

When backtracking, undo all three occupancy marks after the recursive call. Leaving one mark set contaminates sibling branches and undercounts solutions. The count must be wide enough for the maximum number of solutions at the permitted `n`; do not assume an 8-bit or 32-bit counter without validating the upper bound. Symmetry reduction can improve speed but is optional and requires careful multiplicity handling.

**Boundary review.** The provided constraints start at `n=1`, whose answer is one. Confirm `n=2` and `n=3` produce zero, `n=4` produces two, and larger allowed sizes complete within the resource budget. A solution counter counts distinct board arrangements, not recursive nodes or partial placements.

**Complexity.** A simple upper bound is `O(n!)` candidate row permutations before pruning, with `O(n)` recursion and occupancy state. This is an upper bound, not an exact count of explored states.''',
'binary-search-2': '''## Correctness, proof, and edge-case walkthrough (V28)

With distinct values, at least one side of the current inclusive interval is sorted. Let `mid` be the midpoint. If `a[lo] <= a[mid]`, the left half is sorted. The target belongs to that half exactly when `a[lo] <= target < a[mid]`; otherwise it must be in the other half. If the left half is not sorted, the right half must be sorted, and the target belongs there exactly when `a[mid] < target <= a[hi]`. Retaining only the half whose value range can contain the target preserves the invariant that any answer remains in the current interval. If the midpoint equals the target, return it; if the interval becomes empty, return `-1`.

The distinct-values precondition is what makes the sorted-half test decisive. With duplicates, values at both endpoints and the midpoint can be equal, and neither half may be identifiable from these comparisons; this exercise does not promise logarithmic behavior for that different problem. Use a safe midpoint expression to avoid integer overflow.

**Boundary review.** Test an unrotated array, a rotation by one position, rotation by `n-1`, one element, empty input if admitted by the parser, target at both ends, target absent between values, and rotation pivot adjacent to the midpoint. Confirm indexes are positions in the rotated input, not in the original sorted order.

**Complexity.** Each iteration discards at least half the remaining candidates under the distinct-key guarantee, yielding `O(log n)` time and `O(1)` auxiliary space.''',
'binary-search-trees-1': '''## Correctness, proof, and edge-case walkthrough (V28)

A node is valid only relative to every ancestor, not just its parent. Carry a strict lower and upper bound down the recursion. At a node with key `x`, require `lower < x < upper`. Its left subtree receives `(lower, x)` and its right subtree receives `(x, upper)`. By induction, if both subtrees satisfy their inherited ranges and the node itself lies inside its range, every key in the complete subtree satisfies the global BST ordering rule. This catches a misplaced descendant that is locally smaller than its parent but violates a more distant ancestor bound.

The bounds must be wider than the signed 32-bit key domain (or represented as optional values) so a legal key equal to the minimum or maximum 32-bit integer is not rejected by a colliding sentinel. The contract is strict: duplicate keys are invalid. An empty tree is valid because there is no node that violates the ordering rule. The serialization parser must also reject malformed/unreachable node tokens before applying the ordering check; a valid BST result assumes the input first describes a structurally valid tree.

**Boundary review.** Check an empty tree, a one-node tree, a legal left/right pair, a duplicate key, a deep descendant that violates an ancestor's bound, and minimum/maximum signed 32-bit keys. Test left- and right-skewed trees.

**Complexity.** Each node is visited once, so validation is `O(n)`; recursive stack space is `O(h)` and can become `O(n)` for a skewed tree. An explicit stack avoids language call-stack exhaustion.''',
'binary-search-trees-2': '''## Correctness, proof, and edge-case walkthrough (V28)

An inorder traversal of a strict BST visits keys in increasing order: every left subtree key is smaller than its node, then the node is visited, then every right subtree key is larger. Therefore the kth node visited by inorder traversal is exactly the kth smallest key under one-based indexing. Use an explicit stack: push the current node and its full left chain, pop the next node, decrement the remaining rank, and return its key when the rank reaches zero; then continue from its right child.

Check `k` against the number of inserted distinct keys before traversal or return `INVALID` if the stack empties before the rank reaches zero. The contract specifies distinct keys, so no tie-breaking convention is needed. Do not subtract one from `k` before validating it; `k=0` is invalid and should not wrap or accidentally select an item. Building the ordinary BST from the given insertion order has a separate worst-case `O(n²)` cost when values arrive sorted; the query's `O(h+k)` bound does not erase that construction cost.

**Boundary review.** Test `k=1`, `k=n`, `k=0`, `k=n+1`, ascending and descending insertion orders, and a balanced insertion order. Validate a key at each end of the integer domain.

**Complexity.** The traversal uses `O(h)` stack space and visits only the nodes needed to reach rank `k` (`O(h+k)` in this stopping implementation); the full worst case is `O(n)`. Include the separate BST insertion cost in any end-to-end analysis.''',
'binary-trees-1': '''## Correctness, proof, and edge-case walkthrough (V28)

Define `depth(null) = 0`. For a non-null node, every root-to-leaf path through that node contains the node itself plus a path through exactly one child; the longest such path therefore has length `1 + max(depth(left), depth(right))`. Structural induction proves the recurrence: it is correct for an empty subtree, and if both child depths are correct then taking the larger and adding the current node gives the correct depth for the parent subtree. Starting at the root returns the depth in number of nodes, not number of edges.

The serialization is level-order with explicit `#` markers for interior missing children. Parse it according to the stated child-slot queue, and validate that exactly the declared number of tokens are consumed and that no unreachable tokens remain. Do not confuse an empty tree with a one-node tree: the former has depth zero and the latter depth one. A recursive solution can exhaust the language call stack on a maximally skewed tree; an iterative level-order traversal can count levels without recursive depth.

**Boundary review.** Check a root marker `#`, one node, only a left child, only a right child, a complete balanced tree, and a long skewed chain. Confirm the answer counts nodes and agrees for both left- and right-heavy trees.

**Complexity.** Every non-null node is visited once, so time is `O(n)`. Recursive storage is `O(h)`; breadth-first iteration uses `O(w)` queue storage, where `w` is maximum level width.''',
'binary-trees-2': '''## Correctness, proof, and edge-case walkthrough (V28)

A bottom-up postorder computation should return either the subtree height or an unbalanced sentinel. The empty subtree has height zero. For a non-empty node, obtain the two child results; if either child is already unbalanced, propagate the sentinel immediately. Otherwise, if the absolute height difference exceeds one, return the sentinel; if not, return one plus the larger child height. By induction, every finite returned height is the true height of a balanced subtree. A sentinel means that subtree already violates the balance condition. The root result therefore classifies the entire tree correctly.

Computing heights independently from every node can repeatedly traverse the same descendants and degrade to `O(n²)` on a skewed tree. The postorder sentinel approach processes each node once. Since the maximum number of nodes is large, an iterative postorder variant may be needed where recursion depth is unsafe. Keep the meaning of height consistent: this contract measures height in nodes, with an empty subtree at zero; using edges instead shifts every value but not the absolute difference if used consistently.

**Boundary review.** An empty tree and a single node are balanced. Test a perfectly balanced tree, a chain of three or more nodes, a tree where imbalance is only deep in one subtree, and a node whose child heights differ by exactly one (still balanced). Malformed serialization must be rejected before evaluating balance.

**Complexity.** Each node's height is computed once: `O(n)` time and `O(h)` recursive stack space, or an explicit stack for deep trees.''',
'bit-manipulation-1': '''## Correctness, proof, and edge-case walkthrough (V28)

For a non-negative integer `x`, the operation `x & (x - 1)` clears its least significant set bit and leaves all other bits unchanged. To see why, write the binary suffix as zeros followed by a one and any trailing zeros: subtracting one changes that rightmost one to zero and turns the trailing zeros into ones; AND with the original value clears that one and retains the more significant prefix. Each loop iteration therefore removes exactly one one-bit. When the value reaches zero, all original set bits have been removed, so the number of iterations equals the population count.

A zero input performs no iterations and returns zero. The input domain is non-negative and less than `2^63`; use an unsigned or sufficiently wide type that can represent all allowed values. Signed right shifts and fixed-width signed bit tricks are unnecessary here. For a built-in population-count operation, verify that it accepts the full specified width and unsigned domain.

**Trace.** `15` is binary `1111`: repeated clearing yields `1110`, `1100`, `1000`, then `0000`, for four iterations. `8` has one set bit and takes one iteration.

**Boundary review.** Include zero, a power of two, one less than a power of two, the largest permitted value, and repeated equal inputs. Check the output order corresponds one-to-one with input order.

**Complexity.** Each value takes one iteration per set bit, at most 63 for the stated range. For `n` values, time is `O(n·w)` with `w=63` and auxiliary space is `O(1)` beyond the output.''',
'bit-manipulation-2': '''## Correctness, proof, and edge-case walkthrough (V28)

XOR is associative and commutative, `x XOR x = 0`, and `x XOR 0 = x`. Reordering the XOR of the full array groups each repeated pair together; each pair cancels to zero, leaving only the value that appears once. The result does not depend on input order and no sorting or frequency map is required. This proof relies completely on the input promise that every other integer appears exactly twice and exactly one appears once; XOR does not solve arbitrary frequency distributions.

The operands are signed 32-bit integers. Bitwise XOR preserves the bit pattern, including the sign bit, so the final bit pattern represents the unique signed integer under the language's documented two's-complement integer representation. Use a type with at least 32 bits and avoid converting through floating point. The `n` constraint says it is odd, consistent with one singleton plus an even number of paired elements.

**Boundary review.** Check a one-element input, a negative singleton, a zero singleton, a repeated pair of negative values, and values containing the top bit. Include a permuted ordering to ensure the result does not depend on adjacent pairs. The problem's validity guarantee should be treated as an input assumption, not as something XOR verifies.

**Complexity.** One pass XORs `n` values, giving `O(n)` time and `O(1)` auxiliary space.''',
'breadth-first-search-1': '''## Correctness, proof, and edge-case walkthrough (V28)

BFS explores vertices in non-decreasing distance from the source because it processes a FIFO queue: all vertices at distance `d` are removed before any vertex at distance `d+1`. Mark a vertex discovered when it is enqueued, not when it is later dequeued. The first discovery of `v` therefore comes from a shortest path: if a shorter path existed, its predecessor would have been processed in an earlier BFS layer and would already have discovered `v`. Recording `dist[v] = dist[u] + 1` at that moment gives the minimum edge count.

The graph is undirected, so every input edge must be represented in both endpoint adjacency lists. Initialize all distances to `-1`; this both marks unvisited vertices and becomes the required unreachable output. The source receives distance zero even when it has no incident edges. Duplicate edges do not change shortest distances but may create redundant neighbor scans; they remain within `O(V+E)` when counted as input edges. Validate vertex indices before indexing adjacency arrays.

**Boundary review.** Check a single vertex, no edges, a disconnected graph, multiple shortest paths, a cycle, a self-loop if allowed, and duplicate edges. The source must have distance zero and isolated non-source vertices must remain `-1`.

**Complexity.** Each vertex is enqueued at most once and each adjacency entry is examined once: `O(V+E)` time and `O(V+E)` space including adjacency lists and the queue/distance arrays.''',
'breadth-first-search-2': '''## Correctness, proof, and edge-case walkthrough (V28)

Treat each in-bounds board cell as a graph vertex. Connect it to the at most eight cells reached by offsets `(±1,±2)` and `(±2,±1)`. Every legal knight move has unit cost, so BFS from the start cell visits cells in non-decreasing number of moves. As with any unweighted BFS, the first discovery of a cell gives its minimum move count. A `visited` or distance array prevents revisiting a cell and therefore bounds the search to at most `n²` cells.

Generate all eight offsets from the current cell and reject a destination if either coordinate is outside `[0,n)`. Do not wrap from one board edge to the opposite edge. The start and target are guaranteed in range; if they are equal, the answer is zero without taking a move. A BFS that uses a priority queue is unnecessary because all edges have equal cost.

**Boundary review.** Test start equals target, a `1×1` board, corner-to-corner movement, edge cells, boards where the target is unreachable due to small size, and symmetric pairs of start/target coordinates. Confirm that a move is counted once per knight jump, not once per coordinate difference.

**Complexity.** There are `n²` cells and at most eight outgoing candidate moves per cell, so time and visited/distance storage are both `O(n²)`.''',
'counting-radix-sort-1': '''## Correctness, proof, and edge-case walkthrough (V28)

Count how many times each key in `[0,k]` occurs. Emitting each key in increasing order exactly its recorded frequency yields the sorted multiset: every input value contributes once to exactly one counter, and no counter emits a value that was not present. For the scalar output contract, this frequency-only method is sufficient; there are no associated records whose relative order needs to be preserved. The title's use of “stable” refers to the general counting-sort technique for records. A stable record implementation computes cumulative end positions, traverses the input from right to left, places each record at its final position, and decrements the position. That reverse traversal preserves the order of equal-key records.

Keep the distinction explicit in an implementation: sorting just integer values by frequency does not demonstrate record stability. The key range is bounded, so allocate `k+1` counters and check every value lies within the declared range. The empty array is valid under `n=0` and should produce an empty output line. Avoid allocating by `max(value)` without guarding the `k=0` case.

**Boundary review.** Test no values, only zero, all values equal, keys `0` and `k`, repeated keys, and `k` much larger than `n`. Verify output contains exactly `n` values and is non-decreasing.

**Complexity.** Counting and emitting take `O(n+k)` time with `O(k)` counters. If stable records are materialized, the output buffer adds `O(n)` storage.''',
'counting-radix-sort-2': '''## Correctness, proof, and edge-case walkthrough (V28)

Process decimal digits from least significant to most significant using a stable counting pass for each digit. After the ones pass, the array is ordered by the ones digit. Assume that after processing positions below the current digit, the array is ordered by that lower-digit suffix. A stable pass on the current digit orders by the current digit while preserving the prior order among values with equal current digits; the result is therefore ordered by the combined suffix through the current digit. By induction, after the most significant required digit is processed, values are fully sorted.

Stability is essential. An unstable digit sort can destroy the ordering established by earlier, less-significant passes. Determine the number of passes from the maximum value; for an all-zero array, one pass is sufficient or the implementation may safely handle the zero maximum as a special case. The contract restricts values to non-negative integers, so no sign-bit normalization is required. Avoid multiplying the divisor after it has exceeded the useful range if that multiplication could overflow; use a guarded loop or wider arithmetic.

**Boundary review.** Test `n=0`, all zeros, one value, values with different digit lengths, repeated values, maximum `10^9`, and arrays already sorted/reverse-sorted. Confirm every pass uses the same stable rule and the final output contains exactly `n` values.

**Complexity.** With `d` decimal digits and base `b=10`, each pass costs `O(n+b)`, for `O(d(n+b))` time and `O(n+b)` auxiliary storage.''',
'depth-first-search-1': '''## Correctness, proof, and edge-case walkthrough (V28)

Scan vertices in index order. Whenever an unvisited vertex is found, increment the component count and start a traversal from it, marking every vertex reachable from that start. The traversal reaches exactly the connected component containing the start: every reached vertex is connected by a path from the start, and every vertex in that component must eventually be reached by exploring each incident adjacency entry. After the traversal finishes, no vertex in that component remains unvisited. Thus each outer-loop start counts one previously uncounted component, and every component is counted exactly once.

The outer loop must inspect all `n` vertices. Starting DFS only from vertex zero misses disconnected components and isolated vertices. For an undirected edge, add both directions to the adjacency lists. Mark a neighbor visited when it is pushed, rather than waiting until it is popped, to prevent many duplicate stack entries in dense graphs. A recursive DFS can reach depth `n` on a chain; an explicit stack avoids depending on the language call-stack limit.

**Boundary review.** With `n=1,m=0`, the answer is one. With `m=0`, every vertex is its own component. A connected graph yields one; two disjoint paths yield two; duplicate edges do not create new components. Validate every endpoint against `[0,n)`.

**Complexity.** Every vertex is visited once and every undirected edge contributes two adjacency entries that are examined a bounded number of times: `O(V+E)` time and `O(V+E)` storage including graph and visited state.'''
}

def hx(value:str)->str: return 'CONVERT(0x'+value.encode('utf-8').hex()+' USING utf8mb4)'
for slug, section in EXP.items():
    path=DSA/'exercises'/f'{slug}.md'; body=path.read_text(encoding='utf-8')
    if 'machine_io_candidate: true' not in body[:300]: raise SystemExit(f'{slug}: not executable candidate')
    marker='## Correctness, proof, and edge-case walkthrough (V28)'
    if marker not in body:
        where='\n## Editorial checks before publication'
        if where not in body: raise SystemExit(f'{slug}: missing editorial review section')
        body=body.replace(where,'\n\n'+section+where,1)
        path.write_text(body,encoding='utf-8')
rows=[]
for slug in sorted(EXP):
    body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    # Preserve the original guided solution text separately from the new editorial workshop.
    guide=body.split('## Guided solution (DRAFT)',1)[1].split('\n## Correctness, proof, and edge-case walkthrough (V28)',1)[0].strip()
    solution=guide+'\n\n'+EXP[slug].split('\n',1)[1].strip()
    topic=re.search(r'topic: ([a-z0-9-]+)',body[:300]).group(1)
    rows.append({'slug':slug,'topic':topic,'solutionMarkdown':solution,
                 'sourceSha256':hashlib.sha256(body.encode()).hexdigest(),
                 'solutionSha256':hashlib.sha256(solution.encode()).hexdigest()})
manifest={'schemaVersion':1,'migration':'V28__deepen_dsa_intermediate_exercise_solutions.sql',
          'status':'DRAFT','reviewRequired':True,'exerciseCount':len(rows),'exercises':rows}
(DSA/'exercise-quality-expansion-v28.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sql=['-- V28 adds a second, problem-specific DSA exercise editorial expansion batch.',
     '-- Updates only matching DRAFT exercise rows still pending source review.',
     '-- No content is approved or published by this migration.']
for row in rows:
    sql += ['UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id',
            f'SET e.solution_markdown={hx(row["solutionMarkdown"])}',
            f'WHERE e.slug={hx(row["slug"])} AND t.slug={hx(row["topic"])}',
            "  AND e.status='DRAFT' AND e.editorial_status='DRAFT'",
            "  AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=t.id AND s.source_review_status='PENDING');"]
(ROOT/'backend/src/main/resources/db/migration/V28__deepen_dsa_intermediate_exercise_solutions.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
print(f'V28 exercise-quality expansion generated: {len(rows)} topic-specific DRAFT solution workshops')
