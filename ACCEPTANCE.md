# Which parsers have passed

As of 18 December 2026, **6 of 21** parsers have passed as a whole, and **22 of 211** countries have at least one parser that passed
for that country's documents. The other parsers are in this repository and in use, but their trees are not accepted yet.

A parser passes for a country only if an independent check, on two separate builds, finds:

- no lost or repeated text: every byte of the source belongs to exactly one part of the tree;
- text in the wrong place in at most 0.5% of documents;
- only a misplaced closing line in at most 2% of documents;
- the provision counts the source itself states, and identifiers that come out the same in both builds;
- every planted fault caught.

A pass covers the version and the documents that were checked, not later ones. It shows that the structure of our copy is right. It does
not show that our copy is complete or that a law is free of errors.
