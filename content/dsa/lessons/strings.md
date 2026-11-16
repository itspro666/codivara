<!-- status: DRAFT | topic: strings | level: BEGINNER -->

# Strings and Character Sequences — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Course materials on algorithms and sequence processing

# Strings and character sequences

## What a string represents
A string models text, but a language's string abstraction is not always a direct array of human-perceived characters. Java strings use UTF-16 code units; Python strings expose Unicode code points; JavaScript strings are sequences of UTF-16 code units. A visible grapheme such as a family emoji can contain multiple code points and code units.

## Cost model
A full scan is O(n) in the sequence's indexed units. Concatenating immutable strings repeatedly inside a loop can copy growing prefixes and lead to quadratic total work. For many concatenations, use a builder or accumulate pieces and join once. Exact indexing, slicing, and length costs depend on the language and representation.

## Common patterns
- Two pointers can compare characters from both ends.
- A frequency map counts characters or tokens.
- A sliding window finds a longest or shortest contiguous range under a condition.
- Prefix processing can track the state needed for later positions.

## Correctness details
Define whether comparison is case-sensitive, whether whitespace and punctuation matter, and whether matching is by code unit, code point, or grapheme cluster. Normalize text only when the problem's requirements call for it.

## Practice prompt
Check whether an ASCII-only input is a palindrome after converting letters to lowercase and ignoring non-alphanumeric characters. State the character model explicitly.

## Advanced reasoning workshop (V23)

### Text units are not universal

The word “character” can mean a byte, Unicode code point, UTF-16 code unit or grapheme cluster. Python strings are indexed by Unicode code point; Java and JavaScript expose UTF-16 code units at the language string-index level. A displayed emoji sequence may combine several code points. An ASCII-only interview problem can safely use simple character comparisons when that restriction is explicit; general user-facing text may require grapheme-aware iteration and normalization policy.

### Avoid repeated immutable concatenation

If a new immutable string is created on every loop iteration, earlier prefixes may be copied repeatedly. Building n characters this way can result in Θ(n²) copying. Use a builder or collect pieces and join once when constructing substantial text. A two-pointer palindrome check can use O(1) auxiliary space when it only compares positions and skips permitted characters in place; a normalized/filter copy requires O(n) additional storage.

Clarify case folding, punctuation, whitespace, normalization, locale and equality semantics before choosing an algorithm. Do not assume lowercasing is identical to Unicode case folding, or that the number of displayed symbols equals the string's indexed length.
