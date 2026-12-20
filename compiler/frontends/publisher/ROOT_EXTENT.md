# Publisher adapter: instrument root extent change (FLAG-70347)

## What changed, and in which commit
- Commit d08b376 (16 Dec 2026, "instrument root spans the whole registered text, edge whitespace included", B1.2) changed
  the segment of the instrument root node only.
  - Before (gen1, built at b3c76b5): root segment = the trimmed extent of the document element, that is
    `[first non-whitespace byte, end of last non-whitespace byte)` of the registered text.
  - After (gen2 onwards): root segment = `[0, len(text))`, edge whitespace included, so that the root replays the
    registered text byte for byte (B1.2 replay check).
- Commit 5339acf (the AKN closing `art` designation now a `heading` node, coach 50154) is a separate change: it changes
  the kind of those `art` elements and not any segment. The 17 AKN trees corrected at 5339acf show both changes in a
  gen1 to gen2 comparison only because gen2 was built after both commits.

## What did not change
- The registered text itself (component bytes, `text_sha256`) is the same, so every byte offset into a component keeps
  its meaning.
- Every non-root node keeps its own trimmed extent; child segments are unchanged by d08b376.

## Mapping an old root span citation
A gen1 citation of the root segment `(text_sha256 h, s, e)` maps to the gen2/gen3 root segment `(h, 0, len(text h))`.
The old bounds are recovered from the text alone: `s` = number of leading ASCII whitespace bytes, `e` = `len` minus the
number of trailing whitespace bytes. Spans cited by component and segment inside the text (`h, s, e` with any other
node) need no mapping.

Example (FLAG-70347): gen2/s132, AKN tree t:7c18f7737a49..., text 9429138f8d8a..., 1,811 bytes: gen1 root [296,1790),
gen2 root [0,1811). Bytes [0,296) and [1790,1811) are tabs and line feeds only.

## Census (gen3, all 394 shards, read only, 16 Dec 2026)
782,455 instrument roots: 782,455 have one segment equal to `[0, len(text))`; all 782,455 have leading or trailing
whitespace, so for every tree the old root bounds differ from the new ones by whitespace only, and none is empty.

## Check of the mapping rule (16 Dec 2026, read only)
On a fixed sample (random.Random(70347), up to 150 rows per collection: DE 4, IT 150, CA 150, US 5 = 309 files), the
gen1 formula (`ext[0]`, the trimmed extent of the document element) was computed with the current parser and compared
with the whitespace-trim rule above: 309/309 equal, 0 parse errors.
This note changes no code; the B1 pin 394c22a is unaffected.
