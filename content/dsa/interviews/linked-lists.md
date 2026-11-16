<!-- status: DRAFT | topic: linked-lists -->

# When is deleting a node from a singly linked list O(1)?

**Status:** DRAFT

## Short answer

It is O(1) when the required predecessor or incoming link is already known. Finding that predecessor by value or index can cost O(n).

## Detailed discussion

A singly linked list node stores a value and a reference to the next node. To delete a node in O(1), the algorithm must already have the link that points to it—usually the predecessor's next field—or a suitable reference to the node in a special case. If the task is “delete the first node with value x,” the list must first be traversed to find the predecessor, which is O(n).

Indexed access is O(n) because there is no direct address formula for the ith node; traversal begins at the head and follows next references. A tail pointer makes append O(1) when maintained correctly, but it does not make arbitrary indexed access constant time. A doubly linked list stores previous links at additional memory cost and can delete a known node without searching for its predecessor.

**Invariant to mention:** The head points to the first node, the tail (when non-empty) points to the last node, and the tail's next reference is null. Empty and single-node transitions must update both pointers consistently.

**Common mistake:** Saying deletion is always O(1) merely because pointer rewiring is constant time, while ignoring the search needed to locate the node.


## Follow-up prompts

Why is indexed access O(n)? What is the role of a tail pointer?
