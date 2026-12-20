# Law trees

A law tree records which text belongs to which provision. An act contains sections. A section can contain paragraphs, each with its own list. A reference to item (a) needs a parent: the same label may occur in several lists. This structure is called an abstract syntax tree (AST).

A **key** identifies the provision. A **byte range** identifies the exact words in a particular source version. We need both to follow a provision through time and show what a check actually read.

## How a document passes

The draft standard of 18 December 2026 requires all of these checks before a tree can supply a formal premise or a counted location:

- **Exact text.** Reconstruct the text from the tree and compare it with the held text byte for byte. Matching the held copy does not establish that the publisher printed the right words.
- **Stable keys.** Bind a node directly when its text hash matches the key record. For a subdivision, derive a key from a bound ancestor and the path of units and labels. A deterministic fallback distinguishes repeated or missing labels. If even one node still lacks a key, the document fails.
- **Reproducible build.** Rebuilding from the same inputs must give identical output. A verdict can cover a country and source family on the strength of a sample. Every sampled rebuild must agree. This does not mean every document was rebuilt separately.

## Gate results

Across the wider collection, **19 December 2026, 05:20 UTC**:

| Scope or check | Documents |
| --- | ---: |
| All 19 source families | 10,814,253 |
| Exact text across all families | 10,811,052 |
| Set aside: not for formal use (5 families) | 835,490 |
| Set aside: case law not yet keyed (4 groups) | 3,581,136 |
| Remaining in scope | 6,397,627 |
| In scope with a passing rebuild verdict | 6,397,627 |
| In scope and fully keyed | 6,362,855 |
| In scope and passing all checks | **6,360,780** |

The check rows overlap. **Not for formal use** means the source family is excluded from this gate. **Case law not yet keyed** means the judgments lack the required provision identifiers. Neither label means the text is wrong or unavailable. Neither group qualifies for the uses above.

An earlier inventory on **19 December 2026, 02:40 UTC** counted nodes, not documents. Of 335,621,133 recorded nodes, 13,988,533 had direct bindings, 132,622,126 had derived keys and 189,010,474 remained unkeyed. Some court collections had no node counts. Do not use this inventory to calculate a pass rate for the later document snapshot.

A passing tree does not establish that the collection is complete or that a [formal statement](formal-methods.md) interprets the provision correctly.
