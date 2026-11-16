<!-- status: DRAFT | topic: stacks -->

# How can a stack help validate nested delimiters?

**Status:** DRAFT

## Short answer

Opening delimiters are pushed. A closing delimiter must match the most recent unmatched opening delimiter at the top of the stack.

## Detailed discussion

Nested delimiters are last-in, first-out. Push each opening delimiter. When a closing delimiter appears, the stack must be non-empty and its top must be the matching opener; otherwise the sequence is invalid. At the end, the stack must be empty. This recognizes properly nested delimiters in O(n) time and O(n) worst-case space.

The stack invariant is that it contains exactly the unmatched opening delimiters encountered so far, in their nesting order. A closing delimiter consumes the most recent unmatched opener, which is why a counter alone is insufficient for mixed delimiter types.

A monotonic stack maintains values or indices in increasing/decreasing order and is useful for next-greater-element, histogram and span problems. Each item is pushed and popped at most once, so these patterns are often O(n) even though they contain a while loop inside a for loop. Recursion also uses a call stack to store suspended frames and return locations.

**Common mistake:** Checking only that the number of opening and closing symbols matches, without checking order and type.


## Follow-up prompts

What is a monotonic stack? Where does recursion use a stack implicitly?
