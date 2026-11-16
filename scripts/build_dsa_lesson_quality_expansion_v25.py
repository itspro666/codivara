#!/usr/bin/env python3
"""Deepen the final batch of DSA lesson drafts; preserve all review gates."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
MANIFEST = DSA / "lesson-quality-expansion-v25.json"
MIGRATION = MIGRATIONS / "V25__deepen_dsa_advanced_lessons.sql"

SECTIONS: dict[str, str] = {
"linear-search": r'''## Advanced reasoning workshop (V25)

### Define the scan invariant and the stopping rule

A linear scan is appropriate when the data is unsorted, the collection is small, or the required answer depends on the original order. For a first-match search, after examining positions before i, the algorithm knows that none of those positions contains the target. It can safely return i as soon as equality holds; if the scan reaches n, the target is absent. For a last-match search, it must keep scanning and update the saved index each time equality holds. These are different contracts even though both use O(n) worst-case time.

For a minimum/maximum pass, maintain an aggregate over the processed prefix. Initialize from the first actual element rather than an arbitrary sentinel when values may be negative or the domain is wider than the sentinel. An empty collection needs a distinct result such as an optional value or explicit EMPTY state. A one-element collection should return that element without reading a nonexistent second position.

### Cost and early exit

The best case for a successful first-match search is Θ(1); the worst case is Θ(n) when the target is absent or last. Average comparisons depend on target distribution and position, so state the assumed distribution before giving an expected count. Do not confuse early exit with a better worst-case bound. Test empty input, first/last match, absent target, duplicates, all-negative values and an input whose size approaches the maximum constraint.''',
"merge-sort": r'''## Advanced reasoning workshop (V25)

### The merge step is where the order is established

Merge sort divides an array into two smaller ranges, sorts each range recursively, and merges the sorted ranges. During merge, maintain pointers to the next unread element in each half. Emit the smaller front item and advance its pointer; when one half is exhausted, copy the remainder of the other half. The invariant is that the output prefix is sorted and contains exactly the elements already consumed from the two input halves. Choosing from the left half when keys compare equal preserves stability.

For n elements, the recurrence is `T(n)=2T(n/2)+Θ(n)`, giving Θ(n log n) time in best, average and worst cases for the standard array algorithm. The usual array implementation uses Θ(n) auxiliary storage for merging and Θ(log n) recursion depth. Linked-list merge sort can merge by relinking nodes and may avoid an array-sized buffer. In-place variants exist but are more complex and are not the usual textbook guarantee.

### Distinguish inversion counting from sorting

An inversion is a pair i<j with a[i]>a[j]. During a merge, when a right-half value is smaller than the current left value, it forms inversions with every remaining item in the left half; add the number of remaining left items. Equal keys are not inversions under the strict definition. Test already sorted, reverse-sorted, duplicate-heavy, odd-length and empty arrays, plus count overflow when the maximum inversion count n(n−1)/2 exceeds the chosen integer type.''',
"minimum-spanning-trees": r'''## Advanced reasoning workshop (V25)

### A spanning tree connects without cycles

For a connected, undirected, weighted graph, a spanning tree contains all V vertices and exactly V−1 edges. A minimum spanning tree (MST) minimizes the sum of selected edge weights; it is not necessarily a shortest-path tree from a chosen source. Kruskal sorts edges by weight and adds an edge only when its endpoints currently belong to different components. A disjoint-set union structure supports those connectivity checks. Prim grows one tree by repeatedly adding the cheapest edge crossing from the selected set to an unselected vertex.

Kruskal's usual complexity is O(E log E) for sorting plus near-constant amortized DSU operations. Prim with an adjacency list and binary heap is commonly O(E log V); the representation and priority-queue implementation matter. A cut-property argument explains why a minimum-weight edge crossing a cut is safe. With equal weights, multiple different MSTs can exist; the total weight can still be identical. Do not claim unique edges without a uniqueness proof.

### Disconnected inputs and negative weights

If the graph is disconnected, Kruskal produces a minimum spanning forest, not a spanning tree. Return a clear disconnected result if the contract requires one tree. Negative edge weights are allowed for MST algorithms; negative cycles are not a special concern because a tree contains no cycles. Test parallel edges, self-loops, equal weights, negative weights, isolated vertices and a graph with multiple components.''',
"monotonic-stack": r'''## Advanced reasoning workshop (V25)

### State what remains unresolved on the stack

A monotonic stack stores indices or values in a nondecreasing or nonincreasing order. For next-greater-element, when the current value is greater than the value at the top index, the current position is the first later position that resolves that top index; pop it and record the distance or answer. Continue until the stack is empty or its top is not smaller, then push the current index. Each index is pushed once and popped at most once, so the total number of stack operations is O(n), even though a single iteration may pop many items.

Use indices when output depends on distance or when equal values at different positions must remain distinguishable. The comparison operator controls duplicate behavior: `>` asks for a strictly greater value, while `>=` allows equal values to resolve the top. For sliding-window maxima, a deque is often more suitable because old indices must expire from the front while dominated values leave the back.

### Prove the amortized bound

A nested while loop does not automatically mean O(n²). Charge one push to each input index and one pop to the unique earlier index removed; there can be at most n of each. The total work is O(n). Test strictly increasing, strictly decreasing, all-equal, alternating peaks/valleys, window size one and window size n. State whether a missing next-greater result is encoded as zero, -1 or an empty optional.''',
"prefix-sums": r'''## Advanced reasoning workshop (V25)

### Prefix sums turn a range into two boundaries

Define P[0]=0 and P[i+1]=P[i]+a[i]. Then the inclusive range sum from l through r is `P[r+1]-P[l]`; the exclusive endpoint makes empty prefixes and whole-array queries consistent. Build P in Θ(n) time and answer each static range-sum query in Θ(1). Validate `0 <= l <= r < n` before using the formula. If the contract uses one-based indexing, translate once at the input boundary rather than mixing conventions in the core algorithm.

For counting subarrays with sum k when values may be negative, maintain a running prefix sum S and a frequency map of earlier prefix sums. At each position, add the count of `S-k` already seen, then increment the count of S. Seed the map with `{0:1}` so a subarray starting at index zero is counted. This yields expected O(n) time with a hash map; a two-pointer sliding window is not valid for arbitrary negative values because extending a window can decrease its sum.

### Updates change the data-structure choice

A static prefix array becomes stale after an element update. For point updates and range sums, a Fenwick tree or segment tree supports updates and queries in O(log n). Prefix accumulation can overflow even when every individual value fits, so choose a sufficiently wide sum type. Test empty arrays, full-range and singleton queries, negative values, repeated prefix sums, invalid boundaries and maximum aggregate magnitude.''',
"problem-solving-patterns": r'''## Advanced reasoning workshop (V25)

### Select a pattern from the constraint, not the label

Common patterns include two pointers, sliding windows, prefix sums, hash maps, sorting plus scanning, binary search on an answer, and monotonic stacks. The same statement may fit several patterns; compare their preconditions and total cost. A fixed-width window has a known number of elements. A variable sliding window usually relies on a monotone condition—such as nonnegative values for a sum threshold—so that moving the left boundary cannot make a previously invalid window valid in an uncontrolled way. With negative values, prefix-sum/hash-map methods may be necessary.

For binary search on an answer, the feasibility predicate must be monotone: once a candidate is feasible, all candidates on one side must also be feasible (or the reverse). Prove this property before searching. Sorting may simplify a scan but costs O(n log n) and can destroy original index order; preserve original indices when the output depends on them. A hash map often trades O(n) additional space for expected O(n) time.

### Turn pattern recognition into a proof

Write down the invariant maintained by the moving pointers, window, map or stack. State which condition causes each update and why no valid solution is discarded. Then analyze sorting, preprocessing, query processing and output construction together. Test the smallest input, duplicates, all-equal values, sorted/reverse order, negative values, boundary target and adversarial cases that violate an unstated precondition.''',
"quicksort": r'''## Advanced reasoning workshop (V25)

### Partitioning establishes one local guarantee

A partition procedure rearranges a range so that elements on one side satisfy a relation to the pivot and elements on the other side satisfy the complementary relation. The exact relation depends on the partition scheme: Lomuto typically places values `<= pivot` before the final pivot position, while Hoare partition returns a split boundary and does not necessarily place the pivot at its final sorted index. Mixing the return-value assumptions of these schemes causes off-by-one errors and incorrect recursion ranges.

Quicksort's expected time is Θ(n log n) with sufficiently balanced pivots, but worst-case time is Θ(n²) when partitions repeatedly split as 0 and n−1. Randomized pivots or median sampling reduce the chance of pathological input but do not turn the worst-case guarantee into Θ(n log n). Three-way partitioning is useful when many keys equal the pivot. In-place partitioning typically uses O(log n) expected recursion stack and O(n) worst-case stack depth unless guarded by recursion-depth or smaller-side recursion techniques.

### Stability and pivot behavior

Standard quicksort is not stable. Stability requires a different implementation or extra storage. Test already sorted, reverse-sorted, all-equal, duplicate-heavy, minimum/maximum values and very small ranges. Ensure empty and singleton partitions terminate, and perform arithmetic/index calculations without overflow.''',
"shortest-paths": r'''## Advanced reasoning workshop (V25)

### Match the algorithm to the edge-weight assumptions

BFS finds shortest paths by edge count when all edges have equal weight. Dijkstra's algorithm handles nonnegative edge weights by repeatedly finalizing the unsettled vertex with the smallest tentative distance; once the minimum is removed from the priority queue, no later nonnegative path can improve it. Relax an edge u→v when `dist[u]+w(u,v)` is smaller than the current distance. With a binary heap, stale queue entries are commonly skipped when their stored distance no longer equals the best known distance.

Negative edges invalidate Dijkstra's finalization argument. Bellman–Ford permits negative edges and can detect a reachable negative cycle by checking for a further relaxation after V−1 passes. A negative cycle makes the shortest-path value unbounded below for destinations reachable from it. Floyd–Warshall solves all-pairs shortest paths in O(V³) time and O(V²) space and can also reveal negative cycles on the diagonal.

### Infinity, overflow and reachability

Represent an unreachable distance explicitly; adding a weight to an arbitrary large sentinel can overflow. A source-to-itself distance is zero, but another vertex may remain unreachable. Directed edges must be relaxed in their correct direction. Test zero-weight edges, parallel edges, disconnected vertices, a negative edge without a negative cycle, a reachable negative cycle, and path sums near numeric limits. A shortest-path tree is not the same object as an MST.''',
"topological-sort": r'''## Advanced reasoning workshop (V25)

### A topological order exists only for a DAG

A topological ordering of a directed graph places every vertex before all vertices it points to. Kahn's algorithm computes indegrees, enqueues all zero-indegree vertices, then repeatedly removes one, appends it to the order and decreases the indegree of each outgoing neighbor. When a neighbor's indegree becomes zero, enqueue it. If fewer than V vertices are emitted, at least one directed cycle remains, so no topological ordering exists.

DFS offers another method: append a vertex after all descendants finish, then reverse the finishing order. The DFS color-state technique can detect a back edge to an active recursion-path vertex; encountering one establishes a cycle. Kahn's algorithm uses O(V+E) time and O(V) extra storage with adjacency lists. A graph may have multiple valid topological orders, so do not assert one exact ordering unless the tie-breaking rule is part of the contract.

### Indegree bookkeeping must match edge multiplicity

If parallel edges are preserved in adjacency lists, increment and decrement indegree once for each copy. If duplicate edges are collapsed, do so consistently in both structures. Self-loops form cycles. An empty graph has an empty valid order. Test disconnected DAGs, multiple zero-indegree choices, duplicate edges, self-loops, a long chain and a graph with a cycle in only one component.''',
"tree-traversals": r'''## Advanced reasoning workshop (V25)

### The queue and stack encode different traversal guarantees

Level-order traversal uses a FIFO queue. Because each parent is processed before its children are enqueued, nodes are visited by nondecreasing depth. To produce level groups, capture the queue size at the start of each level and process exactly that many nodes before starting the next group. If the size is read repeatedly while children are added, the level boundary is lost. Zigzag traversal changes only the presentation order for alternating levels; it should not change which nodes belong to a level.

Iterative preorder can push right then left on a stack so that left is processed first. Inorder requires delaying the current node until its left subtree is complete; an explicit stack stores the path. Iterative postorder needs either two stacks or a one-stack visited/last-seen marker strategy. These methods trade recursive call-stack use for explicit heap-allocated state but still require O(h) space for depth-oriented traversals.

### Serialization order is part of the contract

A traversal sequence without null markers may not uniquely reconstruct a general binary tree. Level-order serialization commonly uses a null token to preserve missing-child positions. Define how trailing nulls are handled and reject unreachable extra tokens rather than silently ignoring malformed input. Test an empty tree, one node, left-only and right-only chains, alternating missing children and repeated values.''',
"tries": r'''## Advanced reasoning workshop (V25)

### A trie shares prefixes, not arbitrary substrings

A trie node represents a prefix. Following an edge for each next symbol reaches the node for the longer prefix; a terminal marker distinguishes a complete stored key from a prefix that merely begins other keys. For a key of length L, lookup/insert/delete take O(L) expected time with a hash-map child table, or O(L·σ) in a dense-array representation depending on alphabet size σ and initialization. Space is proportional to the number of created prefix nodes plus child-container overhead, which can be much larger than the total character count for sparse representations.

Deleting a key should clear its terminal marker and prune upward only while a node is nonterminal and has no children. Removing a shared prefix node too early deletes other keys. Empty strings need a root terminal marker. Case folding, Unicode normalization and tokenization determine whether two input strings share a prefix; define this before choosing the alphabet representation. A bitwise trie for fixed-width integers has different branching and complexity assumptions from a text trie.

### Prefix queries versus substring queries

A trie efficiently supports prefix search and dictionary-style autocomplete, but it does not automatically solve arbitrary substring search. Compressed radix tries merge single-child paths to reduce node overhead and require edge-label matching during traversal. Test an empty key, one key, one key that prefixes another, shared long prefixes, deletion of one among several siblings, Unicode input and a key with no matching first symbol.''',
"union-find": r'''## Advanced reasoning workshop (V25)

### The partition invariant

Disjoint-set union (DSU) maintains a partition of elements into non-overlapping connected components. `find(x)` returns the representative of x's set; `union(a,b)` merges the two sets only if their representatives differ. With path compression, a find operation rewrites traversed parent pointers toward the root. Union by size or rank attaches the smaller/shallow tree below the larger/shallower one. The combination has inverse-Ackermann amortized complexity, effectively constant for practical input sizes, but it is not literally O(1) in the formal analysis.

DSU is useful for incremental undirected connectivity, Kruskal's MST, cycle detection in an undirected edge stream, and grouping equivalent items. It does not directly support deleting arbitrary edges or answering shortest-path distances. If deletions are required, offline techniques such as reverse processing or more advanced dynamic-connectivity structures may be needed. A DSU parent tree is not the original graph and should not be used as a route reconstruction structure.

### Components and indexing

Initialize every element as its own parent and size one. When unioning roots, update the component count only if the roots were different. If IDs are arbitrary labels, compress them to dense indices and validate them before array access. Test repeated union of the same pair, self-union, isolated elements, chains, multiple components and the first/last valid identifier. For a graph with n vertices, n−1 successful unions are necessary to connect all vertices.''',
}


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def main() -> None:
    if len(SECTIONS) != 12:
        raise SystemExit("Expected exactly 12 final-batch lesson drafts")
    records = []
    for slug, section in SECTIONS.items():
        path = DSA / "lessons" / f"{slug}.md"
        if not path.is_file():
            raise SystemExit(f"Missing lesson source: {path}")
        body = path.read_text(encoding="utf-8")
        marker = "## Advanced reasoning workshop (V25)"
        if marker not in body:
            body = body.rstrip() + "\n\n" + section.strip() + "\n"
            path.write_text(body, encoding="utf-8")
        elif section.strip() not in body:
            raise SystemExit(f"{slug}: V25 marker exists but content does not match canonical section")
        if section.strip() not in body:
            raise SystemExit(f"{slug}: expected V25 section missing after build")
        records.append({
            "slug": slug,
            "status": "DRAFT",
            "editorialStatus": "DRAFT",
            "sourceReviewStatus": "PENDING",
            "sectionSha256": hashlib.sha256(section.strip().encode("utf-8")).hexdigest(),
            "contentSha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
            "contentCharacters": len(body),
        })

    manifest = {
        "schemaVersion": 1,
        "migration": "V25__deepen_dsa_advanced_lessons.sql",
        "status": "DRAFT",
        "reviewRequired": True,
        "topicCount": len(records),
        "lessonCount": len(records),
        "lessons": records,
        "note": "Final-batch DSA lesson reasoning expansions; source and editorial review remain pending.",
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    statements = [
        "-- Codivara DSA lesson depth expansion batch 3. Additive draft-only content update.",
        "-- Source and editorial review remain pending; no lesson is approved or published.",
        "-- This migration never changes review state and only updates matching DRAFT rows.",
    ]
    for record in records:
        slug = record["slug"]
        body = (DSA / "lessons" / f"{slug}.md").read_text(encoding="utf-8")
        statements.append(
            "UPDATE dsa_lessons l JOIN dsa_topics t ON t.id=l.topic_id "
            f"SET l.content_markdown={hx(body)} "
            f"WHERE t.slug={hx(slug)} AND l.status='DRAFT' AND l.editorial_status='DRAFT' AND l.source_review_status='PENDING';"
        )
    MIGRATION.write_text("\n".join(statements) + "\n", encoding="utf-8")
    print(f"V25 lesson quality expansion generated: {len(records)} lessons; all remain DRAFT/PENDING")


if __name__ == "__main__":
    main()
