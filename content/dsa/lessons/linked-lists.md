<!-- status: DRAFT | topic: linked-lists | level: BEGINNER -->

# Singly and Doubly Linked Lists — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [Open Data Structures](https://opendatastructures.org/)  
**Section to verify:** Lists, array-based lists, and linked-list implementations

# Linked lists

A singly linked list stores a value and a reference to the next node. A doubly linked list also stores a previous reference. Unlike an array, nodes are not required to occupy one contiguous memory region.

## Operation costs
- Insert at the head when the head pointer is known: O(1).
- Access the element at index i: O(n) in the worst case because nodes must be followed from an endpoint.
- Search by value: O(n).
- Append: O(1) only when a tail pointer is maintained; otherwise finding the tail costs O(n).
- Delete a known node: O(1) when the required predecessor or links are available; locating it can still cost O(n).

## Pointer-update discipline
When inserting a node, connect the new node to the remainder before replacing the incoming link. When deleting, keep a reference to the next node before unlinking the current node. Draw the links before coding pointer changes.

## Trade-offs
Linked lists avoid shifting a suffix for local insertions, but use extra link memory and have poor random access and cache locality compared with arrays.

## Practice prompt
Reverse a singly linked list iteratively. Track `previous`, `current`, and `next` so that no part of the list becomes unreachable.

## Advanced reasoning workshop (V23)

### Pointer updates are small but order-sensitive

In a singly linked list, inserting a new node after a known node requires assigning the new node's next reference to the old successor before replacing the predecessor's next reference. Reversing a list uses three references: previous, current and next. Save next before redirecting current.next to previous; then advance previous and current. If the old next reference is not saved first, the remaining suffix becomes unreachable.

A dummy/sentinel node can simplify operations at the head because the algorithm always updates a predecessor link, even when the real head changes. For deletion, keep a predecessor and bypass the target node. In a garbage-collected language the bypass makes the removed node unreachable; in manual-memory languages the node may also need to be released exactly once.

### Complexity depends on what is already known

Accessing the k-th position is Θ(k) and a full traversal is Θ(n). Insertion or deletion is Θ(1) only after the relevant node/predecessor has been located. A tail pointer makes append Θ(1), but maintaining it correctly after deleting the final node requires care. A singly linked list cannot move backward without extra state. Test empty, singleton, head, tail, consecutive deletion, duplicate values and cycle cases. Floyd's slow/fast pointer method detects a cycle in Θ(n) time and Θ(1) auxiliary space.
