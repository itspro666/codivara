<!-- status: DRAFT | topic: stacks | level: BEGINNER -->

# Stacks — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [Open Data Structures](https://opendatastructures.org/)  
**Section to verify:** Stacks and list implementations

# Stacks

A stack is a last-in, first-out (LIFO) structure. The most recently pushed element is the first one removed. The core operations are `push`, `pop`, and `peek` or `top`.

## Implementations
A dynamic array provides compact storage and amortized O(1) push; an individual capacity expansion can take O(n). A linked-list implementation can push and pop at the head in O(1), at the cost of per-node allocation and link memory.

## Where stacks appear
- Function calls and recursion use a call stack.
- Parsers use stacks to track nested delimiters or expressions.
- Depth-first search can use an explicit stack.
- Monotonic stacks solve next-greater-element and histogram problems.
- Undo systems store reversible actions.

## Correctness and safety
Define behavior on an empty stack. Do not call pop or peek before checking that an element exists unless the API explicitly provides a safe optional result.

## Practice prompt
Validate a string containing `()`, `[]`, and `{}` by pushing opening delimiters and checking each closing delimiter against the top of the stack.

## Advanced reasoning workshop (V23)

### Delimiter validation invariant

For balanced brackets, push each opening symbol. On a closing symbol, the stack must be non-empty and its top must be the matching opening type; otherwise the prefix is already invalid. Pop the matching opener. At the end, the stack must be empty. The invariant is that the stack stores exactly the unmatched opening delimiters in their original nesting order. This detects crossed pairs such as `([)]`, which a simple count of each bracket type would miss.

### Monotonic-stack amortized reasoning

For next-greater-element problems, keep indices whose next greater value has not yet appeared. When a new value arrives, pop while the new value satisfies the chosen greater-than relation; each popped index is resolved by the current position. Push the current index afterward. Each index is pushed once and popped at most once, so the total number of stack operations is O(n), even though one iteration may pop many elements. Decide carefully whether equal values should pop (`<` versus `<=`) and whether the answer needs a value, index or distance.

A stack backed by a dynamic array has amortized O(1) push and O(1) pop/peek. Always define behavior on underflow and distinguish a stack's LIFO contract from the implementation chosen underneath.
