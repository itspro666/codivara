<!-- status: DRAFT | topic: strings -->

# Why can a visible Unicode character occupy more than one code unit?

**Status:** DRAFT

## Short answer

Text encodings and language string representations differ. A grapheme may consist of multiple Unicode code points, and a code point may require multiple encoded code units or bytes.

## Detailed discussion

A user-perceived character is often an extended grapheme cluster, not necessarily one code point. For example, a displayed accented letter can be represented as one precomposed code point or as a base letter followed by a combining mark. Emoji can contain multiple code points joined into one grapheme. UTF-8 encodes code points using one to four bytes; Java String indexes UTF-16 code units, while Python strings index Unicode code points. Neither indexing model automatically equals grapheme-cluster indexing.

Unicode normalization (such as NFC) can make canonically equivalent text use a consistent representation, but normalization does not replace locale-aware collation or grapheme segmentation. The correct choice depends on whether the task concerns bytes, code units, code points, graphemes or linguistic comparison.

**Interview example:** Ask what `length` means for the string API being used, then distinguish storage length from the number of visible symbols.

**Common mistake:** Treating “one character” as a universal unit across encodings and programming languages.


## Follow-up prompts

Compare Java UTF-16 code units with Python string indexing. When is normalization relevant?
