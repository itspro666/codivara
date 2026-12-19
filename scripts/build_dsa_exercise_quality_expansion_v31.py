#!/usr/bin/env python3
"""Generate V31 problem-specific proof and edge-case workshops for DSA exercises."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
EXP={
'sorting-fundamentals-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Before iteration `i`, maintain that the prefix `a[0..i)` is sorted and contains exactly the original elements from that prefix. Save `a[i]` as the key, shift each preceding value strictly greater than the key one position right, then place the key in the remaining slot. The sorted prefix grows by one and preserves its multiset, so induction proves the entire array is sorted after the final iteration. The strict `>` comparison is what makes insertion sort stable: an earlier equal value is not shifted past a later equal key, so the original relative order of equal records is preserved.

For integer-only output, stability is not visible from the values alone, but it remains part of the required algorithm property. If records are used, move the entire record while comparing only its sort key. An empty or one-element array is already sorted. A common bug is to overwrite the key while shifting without saving it first; another is to shift on `>=`, which changes stability.

**Boundary review.** Test `n=0`, `n=1`, already sorted input, reverse order, all equal values, duplicate keys with distinguishable records, negative values and maximum length. Use a permutation check as well as sortedness so lost/duplicated items are detected.

**Complexity.** Best case is `O(n)` for already sorted input; average and worst cases are `O(n²)` comparisons/moves. The algorithm sorts in place with `O(1)` auxiliary storage.''',
'sorting-fundamentals-2': '''## Correctness, proof, and edge-case walkthrough (V31)

A stable sort preserves the original input order among records whose sort keys compare equal. A stable merge sort achieves this by selecting from the left run when the two current keys are equal. Since the left run contains records that appeared earlier in the original sequence than equal-key records in the right run, taking left first preserves their relative order at every merge. By induction over merge levels, the final sorted sequence is both ordered by score and stable. An alternative is to decorate each record with its original index and sort by `(score,index)`, which makes the tie rule explicit even when the underlying sort is unstable.

The output asks for labels only, but every label must remain attached to its score through sorting. Do not sort the scores and labels independently. The problem's labels are one token, so whitespace-containing labels are outside the parser contract. If scores can be equal, the sample order `B D A C` demonstrates stable ties: B precedes D at score 80 and A precedes C at score 90.

**Boundary review.** Test `n=0`, one record, all scores equal, all scores distinct, equal-score groups separated in input order, negative scores, and labels that repeat if the contract permits them. Verify non-decreasing scores internally and compare equal-score output order against original input positions.

**Complexity.** Stable merge sort takes `O(n log n)` time and `O(n)` auxiliary storage. Decorating with original indices gives the same asymptotic bound plus index storage.''',
'stacks-2': '''## Correctness, proof, and edge-case walkthrough (V31)

Scan the array from right to left while maintaining a stack of candidate values to the right of the current position. Before answering position `i`, pop every stack value less than or equal to `a[i]`: none can be the first strictly greater value for `i`, and they are also no better candidates for an earlier position than the current value. After these removals, the stack top, if present, is the nearest remaining value to the right that is strictly greater than `a[i]`; output it, or `-1` when the stack is empty. Then push `a[i]` as a candidate for earlier positions. Induction over the reverse scan establishes the stack contains the non-dominated candidates in the processed suffix.

Equal values must be popped because the problem asks for strictly greater, not greater-or-equal. Store values if only the next-greater value is required; store indices if a future version asks for the distance or exact position. Do not scan only to the right with a nested loop, which can take quadratic time on monotone inputs.

**Boundary review.** Test empty input, one element, strictly increasing and decreasing arrays, all equal values, repeated plateaus followed by a larger value, negative values, and a maximum at the far right. Confirm the final element always returns `-1` and each output corresponds to the first greater value, not the greatest value overall.

**Complexity.** Each element is pushed once and popped at most once, so the full scan is amortized `O(n)` time and `O(n)` stack space.''',
'strings-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Use two pointers that move inward from the ends of the input. Advance the left pointer until it reaches a character included by the normalization rule, and retreat the right pointer in the same way. Compare the normalized characters; a mismatch proves the filtered sequence is not a palindrome, while a match allows both pointers to advance. If the pointers cross without a mismatch, every mirrored pair in the normalized sequence is equal, which is exactly the palindrome condition. The scan can stop at the first mismatch.

The problem wording should be made fully precise before judging: “ignore spaces and punctuation” does not state unambiguously whether digits are retained, while the hint says to skip non-alphanumeric characters. The final contract must choose one rule and apply it consistently in all four language implementations and testcase oracles. ASCII case folding is straightforward, but locale-sensitive Unicode case conversion is outside the stated ASCII domain. Do not trim the input line before scanning because leading/trailing characters are part of the text and should be filtered by the same rule.

**Boundary review.** Test empty input, one included character, punctuation-only input, mixed case, spaces at both ends, an even- and odd-length palindrome, a one-character mismatch, and digits once their policy is clarified. Define whether a sequence with no included characters is a palindrome (the usual result is YES).

**Complexity.** Each pointer advances at most `n` positions: `O(n)` time and `O(1)` auxiliary space.''',
'strings-2': '''## Correctness, proof, and edge-case walkthrough (V31)

First count the occurrences of each lowercase letter in the string. Then scan the original string from left to right and return the first index whose character has frequency one. This second scan is necessary because a frequency table alone does not preserve the order in which characters first appeared. The first matching index is the smallest index satisfying the uniqueness condition, exactly as required. If no frequency equals one, return `-1`.

The domain is lowercase `a` through `z`, so a fixed array of 26 counters gives constant auxiliary storage. Count using the offset `ch-'a'` only after validating the character range. Return the zero-based index in the original string; do not return the character or its alphabetical position. Repeated occurrences later in the string change the count for all copies, so the first scan must finish before the second scan begins.

**Boundary review.** Test empty input, one character, all distinct characters, all identical characters, no unique character, the unique character at index zero or the final index, and a unique candidate that becomes repeated near the end. Confirm indexes are zero-based and `-1` is returned only when no unique character exists.

**Complexity.** Two linear passes take `O(n)` time. The 26-entry frequency table uses `O(1)` auxiliary space.''',
'topological-sort-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Represent each prerequisite `u v` as a directed edge `u → v`, and count each vertex's incoming edges. Every vertex with indegree zero has no unfinished prerequisite, so it can be processed next. Removing it from the graph decreases the indegree of each outgoing neighbor; a neighbor becomes eligible exactly when all of its prerequisites have been removed. If all `n` vertices are processed, their removal order is a topological ordering and every prerequisite is placed before its dependent course. If fewer than `n` vertices are processed, the remaining finite directed graph has every vertex with positive indegree, which implies a directed cycle; the courses in that cycle cannot all be completed.

Initialize the queue with every zero-indegree vertex, not just one. Include isolated courses so they are counted as processed. Duplicate prerequisite edges must either be rejected or counted consistently in both indegree initialization and decrementing; the input contract should state its duplicate policy. The result is feasibility only, so any queue order is acceptable.

**Boundary review.** Test one course with no edges, no prerequisites, a simple chain, multiple independent courses, a self-loop, a two-node cycle, a disconnected cycle, and duplicate prerequisites under the documented rule. Verify the processed count, not merely whether the queue became empty at some intermediate point.

**Complexity.** Each vertex is enqueued/dequeued at most once and each edge is processed once: `O(V+E)` time and `O(V+E)` graph/indegree/queue storage.''',
'topological-sort-2': '''## Correctness, proof, and edge-case walkthrough (V31)

Kahn's algorithm maintains the set of vertices whose remaining indegree is zero. Any valid topological order must choose one of these eligible vertices next because every other vertex still has an unprocessed prerequisite. Choosing the smallest eligible vertex therefore makes the earliest position lexicographically minimal. After removing it and updating neighbors, the same argument applies to the remaining graph; induction proves the complete emitted order is the lexicographically smallest topological order. A min-heap implements this smallest-eligible choice. If fewer than `n` vertices are emitted, the graph contains a cycle and the required output is `CYCLE`.

A FIFO queue is enough to find some topological order, but it does not guarantee the lexicographically smallest one. Vertices should enter the heap precisely when their indegree becomes zero; do not insert a vertex twice when duplicate edges are present. Clarify whether duplicate edges are allowed and count/decrement them consistently. Isolated vertices begin in the heap and participate in lexicographic ordering.

**Boundary review.** Test an empty-edge graph, a chain, several initial zero-indegree vertices, a case where a newly eligible smaller vertex must precede a larger already eligible vertex, an isolated vertex, self-loops and a directed cycle. Compare small graphs against brute-force enumeration of all topological orders.

**Complexity.** Each vertex enters and leaves the min-heap once and each edge is processed once: `O((V+E) log V)` time and `O(V+E)` storage.''',
'tree-traversals-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Initialize a FIFO queue with the root when the tree is non-empty. Repeatedly remove the front node, emit its value, then enqueue its non-null left child followed by its non-null right child. FIFO order processes all nodes at depth `d` before nodes at depth `d+1`; within a level, parents are dequeued in left-to-right order and their children are enqueued left before right. Therefore the emitted sequence is exactly level order. A node is added to the queue only from its unique parent, so each valid tree node is emitted once.

The serialized input includes explicit `#` tokens for interior missing child slots. Build the tree according to the provided queue of non-null parents and left/right child-slot order, and reject malformed or unreachable extra tokens before traversal. A root token `#` represents the empty tree and should produce an empty output line. Do not enqueue null placeholders for traversal; they are serialization markers, not nodes.

**Boundary review.** Test an empty root, one node, a complete tree, a left-only chain, a right-only chain, a missing left child with a right child, duplicate node values, and the maximum node count. Confirm children are enqueued left before right.

**Complexity.** Each node is enqueued and removed once: `O(n)` time and `O(w)` queue space, where `w` is the maximum tree width.''',
'tree-traversals-2': '''## Correctness, proof, and edge-case walkthrough (V31)

Use ordinary breadth-first traversal to identify each level. At the start of a level, record the current queue size; process exactly that many nodes, appending their values to a temporary level list and enqueueing children in the normal left-then-right order. Emit the first level as collected, reverse the second level, and alternate thereafter. Since the queue's child order is never changed, the next level's membership and left-to-right baseline remain correct. Reversing only the output values for alternating levels produces the required zigzag order without changing the tree or traversal state.

Do not enqueue children in reversed order on every other level and also reverse the output; doing both reverses the result twice or changes parent grouping. The parser must first build a structurally valid tree from the `#` child-slot serialization; traversal should operate only on actual nodes. Duplicate values are valid and must not be used as node identity. An empty tree emits no level lines.

**Boundary review.** Test empty tree, one node, two levels, an odd/even number of levels, a complete tree, sparse levels with missing children, duplicate values, and a long narrow tree. Verify the root level is left-to-right and directions alternate by depth.

**Complexity.** Each node is enqueued and processed once, for `O(n)` time. The queue uses `O(w)` space; the largest temporary level contains at most `O(w)` values.''',
'tries-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Insert every dictionary word by starting at the root and following one child edge per character, creating a child node whenever the edge is absent. This constructs exactly the set of prefixes of inserted words. To answer a prefix query, follow its characters from the root. If an edge is missing, no inserted word can have that prefix. If every character edge exists, the query is a prefix of at least one inserted word, whether or not the final node is marked as a complete word. A terminal marker is therefore not needed for this prefix-only exercise.

Use one root node even for an empty dictionary; every non-empty query then fails, while the empty prefix would match the root if the contract later permits it. The specified alphabet is lowercase English, so validate before mapping a character to one of 26 child slots. Do not confuse prefix existence with exact-word membership: `car` inserted makes `ca` a prefix, but `ca` need not itself be a dictionary word.

**Boundary review.** Test an empty dictionary, one inserted word, a query equal to a full word, a proper prefix, a missing branch, shared prefixes, duplicate dictionary words, and a query longer than any inserted word. Confirm output has one YES/NO result per query in input order.

**Complexity.** Insertion and lookup each take time proportional to the word/query length. Across the dataset, time is `O(total input characters)` and trie storage is `O(total distinct prefix nodes)`.''',
'tries-2': '''## Correctness, proof, and edge-case walkthrough (V31)

A trie node represents the prefix spelled by the path from the root. INSERT follows or creates each character edge, then marks the final node terminal. SEARCH succeeds only if the complete path exists and its final node is terminal; PREFIX succeeds if the path exists, regardless of the terminal flag. This distinction handles a word that is a prefix of another: after inserting `coder`, searching for `code` is false unless `code` was also inserted, while the prefix query `code` is true. Re-inserting an existing word must leave the trie state unchanged.

Use a fixed 26-child array or a map consistent with the lowercase alphabet. Check for missing edges before dereferencing a child. An empty word is not represented by the ordinary token grammar and should remain unsupported unless the statement defines how it is encoded. The query parser must preserve the operation and word as separate tokens and must emit no line for INSERT, exactly one line for SEARCH and PREFIX.

**Boundary review.** Test inserting a word once and twice, searching for exact and non-exact prefixes, a word that is a prefix of another, querying a missing branch, operations before any insert, and a large shared-prefix dictionary. Confirm PREFIX does not require the terminal flag and SEARCH always does.

**Complexity.** Each operation visits at most the number of characters in its word: total time is `O(total processed characters)` and storage is `O(total distinct trie prefixes)`.''',
'two-pointers-2': '''## Correctness, proof, and edge-case walkthrough (V31)

Maintain a write index `w` equal to the number of retained values from the input prefix processed so far. Scan each input element once. If it differs from the target, write it to position `w` and increment `w`; otherwise leave the write index unchanged. The invariant states that `a[0..w)` contains exactly the non-target values from the scanned prefix, in their original order. Since `w` never exceeds the current read index, writing cannot overwrite an unread future element. After the scan, the prefix of length `w` is exactly the stable filtered array; values after it are unspecified and must not be printed.

Do not use swap-with-end removal because that changes relative order. The target is any integer, so comparisons must use the full input type and should not rely on a sentinel value. For `n=0`, the retained length is zero and the retained prefix is empty. Duplicate non-target values are retained as separate occurrences.

**Boundary review.** Test empty input, all values equal to target, no values equal to target, target absent, target at the beginning/end, alternating retained/discarded values, negative values, and repeated values. Verify the retained prefix is stable and contains no target.

**Complexity.** One read pass performs at most one write per retained item: `O(n)` time and `O(1)` auxiliary space.''',
'union-find-1': '''## Correctness, proof, and edge-case walkthrough (V31)

Initially, each vertex is in its own component, so `parent[v]=v`. `find(v)` returns the representative of the component containing `v`; path compression redirects visited nodes toward that representative without changing component membership. For UNION, find both roots. If they differ, attaching one root under the other merges exactly the two requested components; union by size attaches the smaller tree below the larger and updates the new root's size. If the roots already match, the operation changes nothing. Thus SAME returns YES exactly when the two vertices are connected by the edges added so far.

The structure supports edge additions but not deletions: removing an edge may split a component, and DSU has no information to reconstruct that split. Validate vertices before calling find. Repeated UNION operations and self-unions are idempotent. A size field is meaningful only at roots; stale sizes on non-roots must not be used for comparisons.

**Boundary review.** Test initially disconnected vertices, union of two singletons, repeated union, union within one component, transitive connectivity, multiple disjoint components, self-union, and maximum `n`/`q`. Compare random small sequences against a simple adjacency-graph reference that recomputes connectivity after each update.

**Complexity.** With path compression and union by size, each operation costs amortized `O(α(n))`; arrays use `O(n)` space.''',
'union-find-2': '''## Correctness, proof, and edge-case walkthrough (V31)

Process undirected edges in their original input order. Before adding edge `(u,v)`, compute both representatives. If they are already equal, a path connecting `u` and `v` exists using earlier edges; adding this edge closes a cycle, so it is the first redundant edge and must be reported immediately. If the representatives differ, union the components. Inductively, before each edge is processed, the DSU components are exactly the connected components of the graph formed by all earlier edges, so the first same-root edge is precisely the first edge that creates a cycle.

Do not sort edges by weight or reorder them; “first” is defined by input order. A self-loop has identical endpoints and is immediately redundant. Whether parallel edges form a length-two cycle depends on the graph model; the current guided solution assumes parallel edges count as a cycle, so the contract should explicitly preserve that interpretation or disallow parallel edges. If no edge joins vertices already connected, print `NONE`.

**Boundary review.** Test no edges, a tree, one self-loop, a cycle completed by the last edge, two parallel edges, multiple later cycle edges, disconnected components, and maximum input size. Verify the reported endpoints match the original orientation/order of the first redundant input edge.

**Complexity.** Each edge performs two finds and at most one union: amortized `O(m α(n))` time and `O(n)` DSU space.'''
}

def hx(value:str)->str: return 'CONVERT(0x'+value.encode('utf-8').hex()+' USING utf8mb4)'
for slug, section in EXP.items():
    path=DSA/'exercises'/f'{slug}.md'; body=path.read_text(encoding='utf-8')
    if 'machine_io_candidate: true' not in body[:300]: raise SystemExit(f'{slug}: not an executable candidate')
    marker='## Correctness, proof, and edge-case walkthrough (V31)'
    if marker not in body:
        where='\n## Editorial checks before publication'
        if where not in body: raise SystemExit(f'{slug}: missing editorial review section')
        body=body.replace(where,'\n\n'+section+where,1)
        path.write_text(body,encoding='utf-8')
rows=[]
for slug in sorted(EXP):
    body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    guide=body.split('## Guided solution (DRAFT)',1)[1].split('\n## Correctness, proof, and edge-case walkthrough (V31)',1)[0].strip()
    solution=guide+'\n\n'+EXP[slug].split('\n',1)[1].strip()
    topic=re.search(r'topic: ([a-z0-9-]+)',body[:300]).group(1)
    rows.append({'slug':slug,'topic':topic,'solutionMarkdown':solution,
                 'sourceSha256':hashlib.sha256(body.encode()).hexdigest(),
                 'solutionSha256':hashlib.sha256(solution.encode()).hexdigest()})
manifest={'schemaVersion':1,'migration':'V31__deepen_dsa_remaining_exercise_solutions.sql',
          'status':'DRAFT','reviewRequired':True,'exerciseCount':len(rows),'exercises':rows}
(DSA/'exercise-quality-expansion-v31.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sql=['-- V31 completes the first full detailed-solution pass for all executable DSA exercise candidates.',
     '-- Updates only matching DRAFT exercise rows still pending source review.',
     '-- No content is approved or published by this migration.']
for row in rows:
    sql += ['UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id',
            f'SET e.solution_markdown={hx(row["solutionMarkdown"])}',
            f'WHERE e.slug={hx(row["slug"])} AND t.slug={hx(row["topic"])}',
            "  AND e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=e.topic_id AND s.source_review_status='PENDING');"]
(ROOT/'backend/src/main/resources/db/migration/V31__deepen_dsa_remaining_exercise_solutions.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
print(f'V31 exercise-quality expansion generated: {len(rows)} topic-specific DRAFT solution workshops')
