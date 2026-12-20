# Identity contract: what downstream work cites


There are five identifier notions in the design:
- opaque keys (C);
- occurrence keys hashed from the child path (S2);
- addresses (S3);
- legacy IDs (R2);
- the crosswalk.

Occurrence keys change whenever a parser fix moves a node; lean-us-law re-keyed 2,525 paragraphs that way. So the rule is:

**Downstream work cites a pair: the provision key and the expression key.**
- **Provision key**: opaque and permanent . It is minted once by the build store's resolver, never reused and never derived from position, and it names the provision across all its versions. This is the "work" level in FRBR terms, as in Akoma Ntoso and ELI.
- **Expression key**: the hash of the provision's normalised text in one version. It names exactly the words that were formalised or found faulty.

Every Lean statement and every fault records both. It also records the address (S3) at the date, for people.

**Never cited downstream:** occurrence keys. They belong to one tree generation. Legacy IDs and official identifiers are aliases, resolved through the crosswalk.

**Across a rebuild** (a parser fix, the same source text):
- Each new occurrence is matched to the previous generation by expression key plus address.
- An identical text keeps its provision key, even if the parser moved the node.
- An ambiguous match is flagged for review, never re-keyed silently.
- The crosswalk records the old occurrence against the new one for every generation.

**Across an amendment** (a new version of the source):
- The provision key persists when the address persists, or when a lineage relation says renumbered or moved from. The expression key changes with the text.
- A split mints new provision keys, each with "split from" lineage to the old one.
- A merger mints one key with "merged from" lineage to all of them.
- A repeal retires the key with a tombstone that says when and by what. Statements and faults that cite it stay resolvable and show as repealed.

**Effect on downstream work:**
- When a cited expression key is no longer current, the fault is re-checked and the Lean statement is marked stale for review. It stays attached to its provision.
- A rebuild alone never makes anything stale.

**Authority:**
- Provision keys are minted only by the resolver in the build store.
- The key registry is append-only.
- Each release manifest pins the resolver version.

---

## Annex (16 Dec 2026): written forms and open points

**Status of this annex.** The text above is the confirmed contract and is unchanged. This annex adds no decision. It records how `compiler/ids` applies the contract where the text is silent, the written forms that other work codes against, and the open questions. A point marked "not in force" is an open question and is not in the code. Where this annex and the text above differ, the text above holds.

### A1. A lineage event whose addresses a parser change moved

A lineage event (a split, a merger, a renumbering, a repeal) names the provisions it joins by their addresses in two versions of a work, as they were addressed when the event was recorded. An event row is never rewritten. A parser change can move an address afterwards, so that the event names an address at which no provision stands any more.

**Rule.**
- An address of an event is read in the present tree first: the provision that stands at that address now.
- If no provision stands there, it is read from the record of addresses (the crosswalk). It counts only if exactly one provision key is recorded at that address in that version of the work and that key is among the keys of the step being resolved.
- If the record gives no key or several keys, the event is refused and no store changes.

**Effect.** In the two test cases (a parser change that renumbers a provision, and one that moves the parts of a split) every provision key is minted once, none is lost and no event is refused. The rows of fixtures that were accepted before this rule are byte for byte the same.

**Limits (open questions, not in force).**
- Q1. The resolver version is still `resolver/1`. The rule only accepts inputs that were refused before. Is a new resolver version wanted all the same?
- Q2. An event row carries no anchor for its addresses (neither a generation nor a provision key). So:
  - on the first build of a version, a new address that a parser change moved has no record yet and the event is refused; the remedy today is a superseding event;
  - on a first build, an old address that another provision took after a parser change is read as the provision standing there now; on a rebuild the contradiction is refused.

  An anchor would be a new field of the event row, so a change of the row format.

### A2. Spans: the byte-offset rule

A span is three values: the hash of a text, a start and an end.

- **The text.** The hash is the SHA-256 of the bytes of one registered text (A3). A span never points into the file as published (a PDF, a scan, a word-processor file); it points into the text derived from it.
- **The unit.** Offsets count bytes of the text in UTF-8 (`utf8-bytes`). They never count characters. Character offsets become a span only through the checked conversion in `compiler/ids/spans.py`.
- **The range.** Offsets start at 0. The start is the first byte of the span and the end is one past its last byte, so 0 <= start <= end <= length of the text.
- **Boundaries.** Start and end never fall inside a UTF-8 sequence.
- **Zero width.** A span with start equal to end is allowed: it names a point. The evidence of a lineage event is stricter: its span must hold at least one byte.
- **Pages.** A span has no page field. Where pages lie is stated only by the page map of the text (A3).

A text is UTF-8 in NFC, and its line ends are single line feeds. A text in another form is refused.

### A3. The derived text of a PDF or a scan

Every text that spans point into is registered with a text record:

| Field | Meaning |
|---|---|
| `text_sha256` | SHA-256 of the bytes of the text |
| `source_sha256` | SHA-256 of the bytes the text was made from |
| `acquisition` | the acquisition key of those bytes, or null |
| `extractor` | what made the text, as `name@version` |
| `extractor_config` | SHA-256 digest of the extractor's configuration |
| `method` | `as_received`, `markup_stripped`, `text_layer` or `page_reading` |
| `offset_unit` | always `utf8-bytes` |
| `bytes` | length of the text |
| `page_map` | rows of page, start, end |

- **Methods.** `as_received`: the source bytes are the text (the extractor is `identity` and the two hashes are equal). `markup_stripped`: the text taken out of markup. `text_layer`: the text layer of a print file. `page_reading`: the text read from page images.
- **Page map.** `text_layer` and `page_reading` are paginated: a page map is required. The other two methods take none. In a page map:
  - page numbers rise, and the first is 1 or more; a number may be skipped;
  - the first page starts at offset 0 and each page starts where the one before ended;
  - a page may have no text (start equal to end);
  - each page ends on a UTF-8 boundary, and the last ends at the length of the text.

  So the pages cover the text exactly once.
- **Extractor version.** The text record states the extractor as `name@version` with the digest of its configuration. A rendition names each of its texts together with a recipe, also written `name@version`; a change of that name or version gives a new rendition key, even when the bytes of the text are equal. `compiler/ids` does not check that the recipe of a rendition is the extractor of the text record. A span names its text by the hash of the bytes alone, so it can be checked against exactly those bytes and no others.
- **Row form.** `compiler/schema/identity/v1/text_record.schema.json`.

### A4. The release manifest

A manifest describes one release of the five stores (registry, aliases, occurrences, lineage, tombstones). A store is its rows as canonical JSON (keys sorted, no spaces, UTF-8, NFC), one row a line, each line ended by a line feed.

A manifest states:
- **What it was built under:** the contract version (`identity/1`), the resolver version (`resolver/` and a number), the hash encoding (`glc-hash/1`) and the Unicode version (`15.0.0`).
- **Which release it is:** the generation, and the key of the newest release published before it (null for the first).
- **For each store:** the SHA-256 of the store's bytes and the number of its rows. For the registry also its head, the hash of its last row.
- **Its own key:** `g:` and a hash made from every other field, so a manifest is named by its content.

A manifest is accepted only together with the stores it describes: a count or a hash that differs from the stores is refused. A release names the one before it together with that release's stores, or names none. The check also reads the five stores against each other; those rules are in `compiler/ids/manifest.py` and are not restated here. Row form: `compiler/schema/identity/v1/manifest.schema.json`.

### A5. A source with no text layer, as held today

Some print files hold page images only. Generation 1 holds such a file fail-closed:

- **Held:** the source row; the acquisition row (media type PDF); one notread row that names the document, with the reason `no_text_layer`; the original bytes, as one object named by their SHA-256.
- **Not made:** a rendition, a tree key, a root, any statement about a single page.

With no tree there is no occurrence for the resolver to give a provision key, so nothing can cite a provision of such a file. This annex does not say what happens once its pages are read; text read from page images has the method `page_reading` (A3).

The control case, as posted by the store and print-file jobs on 16 Dec (not measured again for this annex): source `s:pk-kp:38265f6861650e4fa50f8e96a95d283486d4f5efd2cf1c8774056fae2f8d2aef`, 1,006,723 bytes, two pages, one image a page, no fonts; its text layer is two form feeds.

### A7. Keys for the lint indexes (provenance fix, 17 Dec 2026)

The contract above is applied, unchanged, to every provision of the lint indexes (national, nat2, sub, local, intl) by `compiler/provenance/provkeys.py` (outside the pinned core; it uses `compiler/ids` unchanged), under SPEC.md v1.3 of work/provenance-fix on the lint server:

- **Address** (S3, for people and for matching): `leg:<jurisdiction>/<act identity>#<label path>`. The act identity is the official identifier where the index holds one (ELI, CELEX, a document-level official URL, unique in its unit), otherwise a hash of the act's title or of its texts. No folder path enters it, so a folder move keeps every address.
- **Provision key**: minted in the registry's written form (`key_token`), one per address, in address order within a generation; later generations append. Repeated labels take a content suffix (`~b` + text hash), never an order counter.
- **Quote key** (`k:`, the quote under `norm_text`) and **snapshot key** (`s:`, every label path and text hash of one index) are new hashed forms; every Lean statement, Z3 check and counted fault carries them with the provision key, the address, the expression key and a UTF-8 byte span (record `glc-prov/1`, checked by `provkeys.check_record`).

### A6. Four open points on print files (not in force)

Each is an open question and none is in the code. Points (a) to (c) leave the shape in A5 as it is; point (d) touches the shape itself.

**(a) A text with no words as a rendition component.**
- Today: no rendition is made for a file with no text layer (A5). That is the ruling; it is not a check in `compiler/ids`. A text record accepts a text of 0 bytes, or of page separators only, when it has a page map. A rendition key refuses an empty list of components but never sees whether a component has words.
- Question: may such a text be a component? A file of which nothing was read would then have a rendition and a root.

**(b) The notread row has no page field.**
- Today: a notread row must name the document and a reason. The design gives the row three more fields: `span` (optional: the bytes not covered by any node other than `unparsed`), `at` (conditional: a text hash and an offset, a place of zero length where something is missing from the held text) and `expected` (optional). So "not read" can be said of a whole document, which is enough for A5, or of bytes or a place in a registered text.
- The gap: no field names a page. A span reaches a page only through the page map, and only where that page has bytes in the text. A page with no text has none (start equal to end), and a place of zero length cannot tell apart two empty pages at the same offset: in a text of 0 bytes every page lies at offset 0. The page map shows that a page has no text, not whether it is blank or unread.
- Question: an optional page number on the notread row? That changes a table of the AST design.

**(c) No rendition format for page images that are held and not read.**
- Today: the formats are a closed list: `publisher_structured`, `web_page`, `print_text_layer`, `print_read_from_image`, `marked_text`, `plain_text`. `print_read_from_image` says the text was read. A5 needs no format, because it makes no rendition.
- Question, only if (a) is answered yes: a seventh format for images held and not read? It would change no existing rendition key, but it changes a closed list.

**(d) The authority of an acquisition has no value for "not recorded".**
- Today: the field is required and takes `official`, `official_copy` or `third_party` (`compiler/tests/glcv/spec.py`). The acquisition key does not use it: the key is made from the source hash, the holding, the path and the revision, so the key is the same whatever the answer.
- The gap: the holding of the control case records no authority (as posted; not checked for this annex), so its acquisition row cannot be written without choosing one of the three values.
- Question: a fourth value meaning "not recorded", or no acquisition row until the authority is established from the holding? Until that is settled, no value is invented here.
