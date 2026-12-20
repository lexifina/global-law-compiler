# Profile `taxast/1`: the tax effort's trees as a lossless profile of the core schema

Pilot P7, decision E (two-way, amended: the map is labelling and routing; there is never a second
parse of a tax act; a tree we build for a tax act is kept alongside the imported one, imported first;
differences are reported, never repaired).

Code: `compiler/frontends/taxast/`. Tests: `compiler/tests/taxast/`.
Upstream: the tax effort's trees, format note `FORMAT.md` (format `taxast/1`), read only. The importer
reads a frozen snapshot (`/data/lint/work/glc/p7/upstream/<date>/`: `ast/`, `global/`, `meta3.jsonl`),
never the live upstream tree.

## 1. What one upstream file becomes

One upstream JSON file `<cc>/<file>.json` gives:

| core table | rows | origin |
|---|---|---|
| trees (table 30) | 1 | `origin = "imported"`, `import_ref = {file, sha256, format: "taxast/1", nodes}` |
| texts | 0 or 1 | the held source, read through the proved alignment (section 4) |
| nodes | 1 root + 1 per upstream node + 1 heading per position-proved upstream `title` | |

A file that is not a tree (the upstream data side files: 4 in the 15 Dec snapshot) is carried as an
opaque record (file name, sha256, bytes), never mapped.

### Tree row
- `tree_id = tree_key(work, expression, rendition, spec)` via `compiler.ids.keys`.
  The default work is `w:taxast/<upstream file>` and the expression is
  `x:tax:taxast:<snapshot>:<upstream file>` (both NFC; provisional, not registry assignments).
- `rendition = rendition_key(expression, fmt, [(digest, "glc-taxast-import@1")])`.
  `fmt` is `publisher_structured` for markup mode and `plain_text` otherwise.
  Use aligned text SHA-256, else declared source SHA-256, else upstream file SHA-256.
  These fallbacks identify the input, **not** a verified text alignment.
- `build_spec` has `profile = "taxast/1"`, `importer = "glc-taxast-import/1"`,
  `hash_encoding = "identity/1@95b771bc3530872d0296dc910f676420b9f1a1b2"`, and
  `digests = spec`. Only the four digests (`schema`, `adapter`, `rules`, `labels`)
  enter the tree key as `spec`. `rules` hashes `taxast/1`, one NUL and the upstream
  file's hexadecimal SHA-256, in that order, with SHA-256.
- The importer returns `import_ref` as above. In sharded storage the imported
  tree record carries `file`, `sha256`, `nodes` directly and the format in
  `build_spec.profile`. Filter `status = imported` to exclude opaque records.
- `gaps`: `source_not_held` (source file absent), `source_unaligned:<reason>` (source not UTF-8 or
  the alignment proof failed). With a gap, spans are kept verbatim and not re-read.

### Root node
`path ()`, `kind instrument`, `kind_native "taxast:act"`, no own text.
`ext.tax = {doc: <every top-level key except nodes, verbatim>, top_order: <key order of the file>,
file: <upstream file>, snapshot: <snapshot date>}`.

### One node per upstream node
| upstream key | core field | notes |
|---|---|---|
| `id` | `ext.tax.id` | the upstream scoped id, verbatim, including the `~2`, `~3` duplicate suffix |
| (file order) | `path`, `ord`, `ext.tax.seq` | `path` = parent path + 1-based child count; `ord_source = "file_order"` |
| `kind` | `kind` (table below), `kind_native` (verbatim) | |
| `parent` | `parent_key` (via `path`) | integrity: the parent must come earlier in the file |
| `num` | `label_raw`; `label_source "text"` (or `""`, `"counted"` when null) | |
| `title` | verbatim `ext.tax.title` on a child `heading` (`kind_native "taxast:title"`) **only** with `(text_sha256, a, b, "evidence")`, not a second claim on the words | otherwise keep `ext.tax.title` on the native node, no child, `title_gap` = `title_empty`, `title_unproved` or (U+FFFD) `suspect_decoding` with fault `title_suspect_decoding` |
| `text` | `ext.tax.text`, or `ext.tax.text_from_span = true` when the span holds it byte for byte (T0) | |
| `text_sha1` | not stored: recomputed (sha1 of white-space-joined text); stored in `ext.tax.text_sha1` only when it does not match (fault) | |
| `span` | `segments = [(text_sha256, a, b, "own")]` in aligned text offsets | `ext.tax.span` verbatim when not mappable; `ext.tax.span_edge = "inside_crlf"` when an edge falls between CR and LF |
| `repealed` | `state_printed = "repealed_marker"` when true; any value other than true/false kept in `ext.tax.repealed` | |
| `in_force_from`, `amended_by`, `refs` | `ext.tax.*` verbatim | semantic use comes later; not reinterpreted here |
| any other key (e.g. `legi_id`) | `ext.tax.x` verbatim, key order kept | `legi_id` is also copied to `official_id` |

For `p_gii_xml`, check only the unique direct `metadaten/titel` slot of the
`dokumente/norm` containing the mapped span (section, schedule, note), or its
`metadaten/gliederungseinheit/gliederungstitel` slot (part, chapter). Require
whole content equal to the title in aligned bytes. This XML location check
neither creates provisions nor changes the native span. The heading can
**precede** that span; the projected core extent then includes the heading,
while `ext.tax.seg` on the provision retains the original mapped body.
A prose repeat, other node kind or unproved location is never a fallback.

For `p_generic` section and note excerpts, and `p_single` section suffixes
following 第…条, the native field does not prove a heading role. Keep
`ext.tax.title`, set `title_gap=title_unproved`, and emit no heading.
For these mapped, nonempty excerpts set `title_basis=fallback_line`; only an
exact match on the supplied second line (section) or at the end of the
article line (suffix) gets `title_match=[start,end]` in aligned bytes. This is
not evidence of correctness. Explicit captures such as 제…조(…) are distinct.
For other sources use the verbatim whole-word match in the node's own span;
that is location evidence only, not validation of upstream classification.

Diagnostic `ext.tax.native_review` marks navigation signatures in supplied
text and `review_refs` records zero-based indexes into `refs` at or after the
menu. Mark otherwise clean rows `parse_partial`; neither trim, delete references
nor change eligibility. Review metadata is not part of the reverse export.

`basis = "rule"` on every imported row. `quality = "parse_partial"` and `ext.tax.gap` on a row with a
fault (`text_sha1_mismatch`, `span_fail`, `span_U9`, `span_unaligned`, `span_source_gap`).
Keys follow `compiler/IDENTITY.md`: `node_key` uses the tree and ordinal path;
`content_key` uses NFC own text; `subtree_key` uses content key, kind, ordered
(child kind, child subtree key) pairs and the unread bit (`quality != "ok"`).
These keys do not replace native identifiers.

### Kind map, upstream to core (`KIND_IN`)
| taxast/1 | core | | taxast/1 | core |
|---|---|---|---|---|
| part | division | | item | point |
| chapter | division | | sentence | subparagraph |
| section | provision | | schedule | annex |
| subsection | paragraph | | table, formula, note | same name |

`kind_native` always keeps the upstream word, so `part` and `chapter` (both `division`) come back apart.

## 2. The way back: core to taxast/1

`exporter.export_imported(rows, source_bytes)` rebuilds the upstream file from the core rows: every
top-level key in `top_order`, every node key in the upstream key order, the text taken back from the
span when `text_from_span`, `text_sha1` recomputed unless a mismatching value was kept, the span
unmapped through the alignment unless kept verbatim. `exporter.dumps` writes it compact
(`ensure_ascii = False`, no key sorting: key order is payload). The round-trip check reads the stored
JSON lines back, exports them, and compares the exported bytes with the upstream file bytes as held
(byte for byte), and the upstream id list with the imported one, per file.

`exporter.export_built(rows, texts, cc, act, ...)` writes a tree we built from a held collection
(origin `built`) as a taxast/1 file the tax effort can read:
- ids `<CC>/<ACT>/<part>/...` per FORMAT.md (`exporter.id_part`): `Article 5` -> `art.5`; a bare
  provision number -> `s5` (style `uk`) or `art.5` (style `eu`); `SCHEDULE 2` -> `sch2`, `ANNEX` ->
  `annex`, `Appendix` -> `app`, `PART 1` -> `pt1`, `CHAPTER I` -> `chI`, `TITLE` -> `title`, a division
  `Section` -> `sect`, `Book` -> `book`; enclosing brackets and a trailing `.` stripped, `/` -> `-`,
  white space removed; a counted or empty label uses the node's `ord`; a repeated id gets `~2`, `~3`;
- kinds by `KIND_OUT` (core to taxast/1), or `kind_native` when that is a taxast kind;

| core | taxast/1 | | core | taxast/1 |
|---|---|---|---|---|
| division | chapter | | annex | schedule |
| provision | section | | point, indent | item |
| paragraph | subsection | | table, formula, note | same name |
| subparagraph | sentence | | every other kind (recital, preamble, quote, row, cell, ...) | note |

- `text` = the node's own text: its segments minus every descendant's ranges, white space folded;
  `title` = the words of all its heading children, joined by one space; `span` null (offsets are in
  our texts, not in an upstream source file);
- table nodes carry `cols` (empty: core marks no header rows), `rows` (one list of cell strings per
  row node, a cell string being the cell's whole text) and `num_rows` (each cell as a number when it
  is one, else null); their `text` is cells joined ` | `, rows joined `; `. Row and cell nodes are
  not written as nodes;
- one extra key per node, `core = {node_key, kind}`, so the tax effort can cite our keys and see
  the core kind that `note` stands for; taxast/1 readers ignore unknown keys;
- `source.parser = "glc-core"` (`glc-core/<parser>` from `export_store`), `stats` recounted.

## 3. Identifiers

Scope each verbatim upstream id as the triple `(snapshot, upstream_file, upstream_id)`
(`ids.scoped_id`), not a delimited string: identifiers themselves can contain separators.
Interchange tests: scoped id -> occurrence (node row) -> the same scoped id, including `~2` ids;
a collision (two rows, one id) or a lost payload (an upstream key not given back) fails the import.
Downstream citation stays the core pair (provision key, expression key), never an occurrence key.

## 4. Alignment and span re-read

Upstream spans are UTF-8 byte offsets into the source file as held. `align.Alignment` turns the
source into the text we store: UTF-8 checked, CRLF and CR to LF, NFC per piece, and proves the
pieces joined equal NFC of the whole (else gap `source_unaligned`). A span edge maps to a text
offset; `unmap` must give it back. An edge between CR and LF maps to the offset before the LF and is
kept verbatim with `span_edge = "inside_crlf"`.

When both text and an aligned span are available, `spans.check` records the first matching
transform, subject to the cap check (§10.1). Exact here means a member of `spans.EXACT`, not
necessarily equality of bytes or proof that the right span was chosen. In particular, a bounded
substring (`1` not inside `10`) can verify payload text without exhausting the span. Punctuation-only
payloads use equality or containment, not word boundaries.

Exact set (`spans.EXACT`), counted as verified own text:
T0 span equals text; T1 text is a substring; T2 white-space runs as one space; T3 markup in the
span replaced by a space (CDATA unwrapped, references decoded), then T2; T4 inline tags removed
without a space; T6 `<sup>x</sup>` read as `^x` (the caret must be in the text); T7 table cells
joined by one space occur in the T3 span. Cells are read literally on the text side (only
character references decoded): markup is removed from the span only, so a cell `<rate>` or
`<x and y>` must itself be in the span. T8 block tags as optional space: each run of tags in
the span (with the white space around it) becomes one boundary mark, a `<sup>` opening one
superscript mark; a space of the text matches a space or a mark, a mark may also stand between
two non-space characters of the text but never between two digits (`1</DT>000` is not `1000`,
and no white space between digits is removed), a caret matches a caret or a superscript mark,
and ordinary white space matches only white space. It covers upstream texts that join blocks
(`1.an` for `<DT>1.</DT><DD>an`) or space them where the source has only a tag. A span that
itself holds the control characters used as marks never matches T8.

Approximate set (`spans.APPROX`), reported and never counted as exact; the node is quarantined:
T5 naive `<...>` strip of the entire original markup span, with character references decoded and
white space folded, subject to `shows_all` (can retain hidden words); A5 no white space (refused
when it joins two digits, so `1 000 20` never matches `100020`); A7 table cells found in order but
not contiguous; U9 the upstream checker's 90 % shingle fallback.

Source mode (`spans.source_mode`): `.xml`, `.html`, `.htm` and `.xhtml` select markup mode;
otherwise plain. An unknown mode is an error. In markup mode the check hides script and style
payloads on exact paths and skips T0–T2 for a span with detected markup. Plain mode tries the
literal comparisons first. **Caveat:** plain mode still falls through to projections such as T3
for alphanumeric payloads. These can interpret literal angle-bracket sequences as tags; do not
infer that a plain-source match is necessarily literal. T5 requires markup mode and detected
markup. Tag names follow XML 1.0 NameStartChar and NameChar, including non-ASCII names.

If no transform matches, the fault is `span_fail`. A node with text but no span is `span_missing`; a supplied
span without source alignment gives `span_source_gap`. Empty text without a span is not a fault.
For an empty payload with an aligned span, subtract children's intervals and test for remaining
words after label, title and kind allowances (`spans.empty_rest`). Unexplained words give
`span_empty_words`; otherwise the result stays `empty`. Neither case earns exact text credit.
Headings are re-read too: a heading is `ok` only with its proved evidence segment (section 1, `title`).
A file with an integrity gap (`source_not_held`, `source_unaligned`) proves nothing: its
instrument row is `parse_partial` too, with the gap name in `ext.tax.gap`.

## 5. Integrity checks on every import, and quarantine

Checks across `run.py` and `importer.py` before writing a tree’s rows:
file sha256 equals the snapshot listing; JSON parses; `format == "taxast/1"`; every node starts
with the base keys in order (extra keys go to `ext.tax.x`); kinds are known; ids unique within the file
(upstream `~n` suffixes included); every parent exists and comes earlier; `text_sha1` re-computed;
reference `at` offsets checked against the raw text and local targets checked to exist (a
`cross_file` reference is kept as a raw claim and noted, not resolved here).
The file outcome is in `trees.jsonl`: `status=quarantine` with a reason and no node rows on a
file hash mismatch or `IntegrityError` (including a listed node count mismatch or held source
hash/length mismatch); `status=opaque` for unreadable JSON or a non-taxast/1 side file, carried by
name and hash. There is no separate opaque file in this run layout.

`quarantine.jsonl` lists node faults (file, id, fault). A fault preserves the native payload;
normal node faults set `ext.tax.gap` and leave the row partial or `ocr_suspect`. A title fault
can instead appear in `ext.tax.title_gap`. The absence of a proved title need not be a counter
fault (see §1). Report confirmed upstream faults to the tax effort, never repair them here.

## 6. Faults, counters and eligibility

Node faults and the counter each feeds (`importer.CATEGORY`):
- structural: `text_sha1_mismatch`, `address_withheld`, `embedded_units`, `own_overlap`;
- span: `span_fail`, `span_U9`, `span_A5`, `span_A7`, `span_unaligned`, `span_missing`,
  `span_source_gap`, `span_empty_words`;
- ref: `ref_at_wrong`, `ref_dangling`;
- decoding: `suspect_decoding` (text holds U+FFFD), `title_suspect_decoding` (title holds U+FFFD);
- cap: `capped_payload`, `span_cut_prefix`, `payload_prefix`;
- integrity: file gaps (`source_not_held`, `source_unaligned`) plus unmapped faults, including
  `span_T5` (approximate in the span check, not charged to the span counter).

A tree row carries `faults` (node faults), `fault_names` and `counters`; `eligible` is true only when
every counter is zero. This is not a judgment of structural correctness under B1.

Own-text sweep (`importer.sweep_own`, run on every tree after all rows are built):
1. an ancestor at any depth whose own segment overlaps a descendant's own segment, even in
   part (`pa < b` and `a < pb`), gets role `envelope` as evidence of extent;
2. then, per text hash, an interval sweep over all paths: every own segment still overlapping
   another own segment (touching ends allowed) gets role `overlap`; its row becomes
   `parse_partial` with gap `own_overlap` and fault `own_overlap` (structural counter, so the tree
   is not eligible). Any text that was read from the span moves into `ext.tax.text`, so the round
   trip stays byte-equal. No overlap is resolved by guessing which node owns the bytes.
After the sweep no two nonempty `own` segments of the same text overlap (checked independently by
`_scratch/p7/overlap_check.py`). Tests: `compiler/tests/taxast/test_own_sweep.py` (same-bytes
roots, `S1`/`S1~2` siblings, partial overlap on unrelated paths, heading inside its parent,
grandparent envelope, and the controls: disjoint and touching siblings stay `ok`).

Historical cap signal (15 December census, not a current eligibility rule): 955 nodes in 334 files
had exactly 20,000 characters and a span; 20 nodes were longer. In a sample of 40 files, 221 of
222 such texts ended inside their span (median 56 % of the span). For checks see §10.1.

## 7. Ownership map (labelling and routing only)

`ownership.py` labels each upstream file with the index unit and act it belongs to, from the frozen
`meta3.jsonl` and `index/<unit>/acts.parquet` (read only). Fields: `upstream_file, upstream_cc,
act, title, lang, official_url, url_from, source_file, sha256, nodes, git, versions, tree_kind,
index_unit, index_act_id, match_method, match_note, status, version_relation`. `status` is one of
`matched, ambiguous, unmatched, subnational_not_in_index, not_held_in_index, not_an_instrument,
data_side_file`. Publisher pages are recognised by parsed hostname only (the host equals a listed
domain or is a sub-domain of it; never a substring). Nothing is discarded on any status; the map
only routes diagnostics and decides which built tree (if any) sits beside an imported one.

Version evidence (FLAG-10148, map v3, Estonian rows with an index act only): `version_relation_v3,
version_certainty, version_evidence, tree_version_ids, index_version_ids, version_label` are added;
no v2 field changes. `version_evidence` says where the upstream text id comes from:
`tree_version_id` (a 12-digit Riigi Teataja id carried by the tree's versions), `file_name_version_id`
(the tree's version id is a file name; the id is read out of it) or `official_url_only` (the tree has
no version id; the id is read from the official URL the archive index gave). `version_certainty` is
`certain` only for `tree_version_id`; `uncertain` for derived ids, for a missing id on either side
(`upstream_version_unknown`, `index_version_unknown`); `contradictory` when a dated version label in
the file name (`_v2024_`) disagrees with the publication year of the URL's text id. Empty, `null` and
`None` are not ids. Only `certain` rows may be cited as the same text as the index's current version.

## 8. Where tax-act trees land in the build store

### 8.1 Historical landing: generation 1 (code a04c94d)
The imported tax-act trees of snapshot 20261215 (census run-20261215j) are landed at
`/data/lint/ast-store/glc-p7-tax/gen1/`, written by `compiler/frontends/taxast/bundle.py`:

```
/data/lint/ast-store/glc-p7-tax/gen1/shards.json                    shard list (s00..s10) with shard digests
/data/lint/ast-store/glc-p7-tax/gen1/sNN/manifest.json              commit, snapshot, run, counts, digest, ownership
/data/lint/ast-store/glc-p7-tax/gen1/sNN/tables/{node,tree,source,acquisition,quarantine,ids}.jsonl
/data/lint/ast-store/glc-p7-tax/gen1/sNN/blobs/<sha256>             upstream tree file bytes and held source bytes
/data/lint/ast-store/glc-p7-tax/gen1/sNN/stats.jsonl
/data/lint/ast-store/glc-p7-tax/gen1.files.sha256                   sha256 of every file of the generation
```

11 shards of 250 upstream files each (the last 45). Checks at landing (reload from the store with
`Shard.load`, separate from the build): files 2,545 (the upstream set); trees 2,541; node rows
579,252; shard digest equal 11/11; replay (taxast/1 export from the stored rows, byte-compared with
the stored upstream file blob) 2,541/2,541, 0 bad; inventory and blob hashes 11/11; ids equal 2,541;
quarantine rows 10,401 (1,185 files). Held sources 2,519; blobs 5,064. Every manifest says
`releasable: false` and carries the ownership map (v3, sha256 8900bc9b…) with `signed_off_by: null`
("unsigned; ownership not cleared"); the shard digest covers tables and blobs only. Acquisition rows
carry `licence` and `retrieved_from` as null with the gaps `licence_not_stated_upstream` and
`retrieval_not_stated_upstream`, and `official_url_absent_upstream` where the upstream metadata has no
official URL. `sha256sum -c gen1.files.sha256` checks the landed files.

Rebuild: `python -m compiler.frontends.taxast.bundle <snapshot> <run> <out> --commit <sha>
--ownership-map <ownership_map.v3.jsonl>`; keep at most two generations.

#### Subsequent landings and review evidence

`/data/lint/ast-store/glc-p7-tax/gen<N>/` contains `shards.json` and one directory
per shard. For example, `gen4/s00/` has `manifest.json`, `stats.jsonl`,
`blobs/<sha256>` and `tables/{node,tree,text,notread,source,acquisition,quarantine,ids}.jsonl`.
The `text` and `notread` tables appear in generations 3 and 4, not 1 and 2.
Use `shards.json` and each manifest to select the pinned build, not the highest
number. The four historical generations are not releases; generation 4's
acceptance was withdrawn. Do not rotate pinned evidence without authorization.
`diagnostic-83ad902e/` under the same profile directory holds a later **single-run**
review (including the sidecars in §§11–12), not a serving tree or sample twins.

### 8.2 Shared-store layout (future, when the store owns the tax landing)
Proposed names in a shared generation; use §8.1 for actual profile landings.
Draft runs go only to bounded non-serving build storage, never under `/data/lint/work`.

```
/data/lint/ast-store/<gen>/imported/tax/<cc>/<upstream file stem>.jsonl.gz   rows of one imported tree
/data/lint/ast-store/<gen>/imported/tax/trees.jsonl                           tree rows (table 30), origin imported
/data/lint/ast-store/<gen>/imported/tax/{ids,quarantine,opaque}.jsonl, summary.json
/data/lint/ast-store/<gen>/built/<unit>/...                                   our own trees (origin built), as for any act
/data/lint/ast-store/<gen>/export/taxast/<CC>/<ACT>@<expression>.json          our built tax-act trees written as taxast/1
/data/lint/ast-store/<gen>/ast_trees.jsonl                                     the listing the tax effort reads
```

Listing contract `ast_trees.jsonl` (`handoff.py`), one line per tax-act tree, fields in this order:
`act_address, lang, date, tree_key, origin, store_place`; `origin` is `imported` or `built`; when an act
has both, both lines are listed, imported first. `store_place` is the path of the tree's rows (or of
its taxast/1 export) in the store. The writer refuses the live hand-off folder
(`/data/lint/work/tax_handoff`). The fixture `/data/lint/ast-store/_fixtures/p7/ast_trees.jsonl`
lists the 2,541 imported trees of snapshot 20261215 (2,539 acts, 0 duplicate tree keys).

Historical scratch layout `/data/lint/ast-store/_scratch/p7/` (draft, not a generation):
- `run-20261215j/` and `run-20261215j.log`: the census of snapshot 20261215 (code a54c69e;
  ids, nodes.jsonl.gz, quarantine, summary, trees), with the source-mode and tag-name rules above;
- `run-20261215g/` and `run-20261215g.log`: the census at code a68b2b0 (kept as the one earlier
  generation; byte-identical summary to the retired run f);
- `RELOCATION.jsonl`: the earlier census `run-20261215/` moved here from `/data/lint/work/glc/p7/`
  (sha256, from, to, how, t, verified); `RETIRED.jsonl`: superseded files deleted later (path,
  sha256, t; 51 lines: the 9 relocated files and the 6 files of each of runs b, c, d,
  e, f, h and i), so at most two
  generations remain;
- `handoff_missing_classified.jsonl`: the 23 files quarantined by run h but not handed off, each
  classified (22 importer-only, clean in j; 1 upstream, ps/maqam_leg237, handed off);
- `overlap_check.py`: independent count of overlapping own segments in a census;
- `ownership/ownership_map.v3.jsonl` (version evidence), `ownership_map.v2.jsonl` (hostname-boundary
  rule), the earlier `*.v1.jsonl` and the row diffs `ownership_v1_v2_diff.jsonl`, `ownership_v2_v3_diff.jsonl`;
- `encoding_evidence.jsonl`: per undecodable source, the first bad byte offset (no encoding guessed);
- `source_receipts.jsonl`: held copies checked against declared sha256;
- `upstream_diagnostics.jsonl`: the upstream tree items sent to the tax effort.

### 8.3 Our built tax-act trees as taxast/1 (`export_store.py`)
`python -m compiler.frontends.taxast.export_store <shard> <selection.jsonl> <out>` reads one build
store shard (`<gen>/sNN/tables/{rendition,tree,node,text,source,acquisition}.jsonl`, `blobs/<text
sha256>`) and a selection, one JSON line per rendition: `rendition, cc, act, style, lang` (optional
`title`). It writes:
- `<out>/taxast/<CC>/<ACT>@<expression>.json`, one file per rendition (`/` in act or expression
  becomes `-`), so an act held in several expressions gives several files;
- `<out>/ast_trees.jsonl`, one listing line per file, origin `built`, `store_place` relative to `<out>`.

Top-level keys: `format, cc, act, title, lang, source, versions, nodes, stats, provenance`.
- `source`: `file` = acquisition path (or holding), `sha256` = the source sha256 of the text,
  `bytes` from the source table, `parser` = `glc-core/<tree parser digest>`, `url` = retrieved_from;
- `versions`: `[{version_id: expression, in_force_from: expression when it is an ISO date else null,
  in_force_to: null, amending_act: null}]`;
- `provenance`: `licence, retrieved_from, retrieved_at, holding, acquisition_id` (nodes inherit it);
- title: the selection's title, else the root's heading words.

Checks on every file, printed per file: `importer.integrity` on the bytes read back (base keys in
order, unique ids, parents before children, known kinds, text_sha1); node accounting (`core =
root + written + title + row_cell + in_cell`, `unaccounted` must be 0); content check (non-space
characters of the union of all ranges below the root against those of all titles, own texts and
table cells; must be equal, and `root_only_chars`, root text outside every child, must be 0).
Measured on held trees: EU 32011L0016@2030-01-01 (2,964 core nodes, 1,704 written, 61 tables,
326,245 = 326,245 characters), EU 32011R0282@2025-04-14 (1,122 / 750, 99,847 = 99,847), UK
uksi/2025/969 made (132 / 122, 13,527 = 13,527); 0 integrity faults, 0 unaccounted.
Use a fresh output directory under the build store. For example, a future shared
export into `<gen>/export/` would put its own listing at `<gen>/export/ast_trees.jsonl`;
the combined listing at generation level (§8.2) is a separate hand-off step.

## 9. Provisional parts
- imported work and expression names in §1 pending registry resolution;
- the shared-store layout of §8.2 and final routing of the built exports.

## 10. Census of snapshot 20261215 (self-test, run-20261215j, code a54c69e)
Self-test numbers only; the acceptance record is written by the verifier.
- files 2,545: 2,541 trees imported, 4 opaque (quarantined); 2,541 of 2,541 round trips byte-equal;
  identifiers equal in 2,541; 0 collisions, 0 lost; 417,483 upstream nodes; 579,252 core rows.
- span re-read of upstream nodes: exact 385,822 (T0 59,517; T1 59,550; T2 222,028; T3 37,332;
  T4 182; T6 1,158; T7 247; T8 5,808); approximate 43 (A7 8; U9 35); fail 120; cut_prefix 1,229
  (never exact); empty 30,246; missing 14; source_gap 9.
- faults 10,401: own_overlap 4,836; address_withheld 2,059; capped_payload 1,260; span_cut_prefix
  1,229; text_sha1_mismatch 423 (one file); payload_prefix 344; span_fail 120; suspect_decoding 40;
  title_suspect_decoding 24; span_U9 35; span_missing 14; span_source_gap 9; span_A7 8.
  Eligible trees 1,356; quarantined files 1,185.
- notes (not faults): cross_file 9,312; act_qualified 3,155; target_file 384.
- hashes (sha256): summary.json c932e76cf47137d9…, quarantine.jsonl 9c02ab9b164cdc2f…,
  nodes.jsonl.gz 4cbc958344ed5b70…. Run i (code 9955177) gave 0 changed trees against j.
- against run g (code a68b2b0, the earlier generation, summary byte-identical to the retired run f:
  exact 385,841, approximate 40, fail 77, cut_prefix 1,256, eligible 1,357): 102 trees change their checks (T1 -34,094, T2 -1,936, T3 +36,011, fail +43, U9 +3,
  cut_prefix -27), from the markup reading of XML and HTML sources (FLAG-20139, FLAG-20141).
  Quarantine adds 46 nodes (43 span_fail, 3 U9) and drops 27 cut prefixes; all 46 are nodes whose
  upstream text is a raw copy of the source markup (42 whole-file nodes). Only one quarantined file
  is new: ps/maqam_leg237. Eligible trees 1,357 -> 1,356.

### 10.1 Rules introduced in these generations
- CAPS: test lengths 2,000, 8,000 and 20,000 characters. A payload at one of those lengths is
  `capped_payload` if its span text is unavailable or it fails `complete` (a folded whole payload
  must end the span under a tested reading and must not be a proper prefix with words following).
  For an incomplete payload with span text, `cut_prefix` records that the payload or the portion
  before its last space passed an exact transform. It gets no exact credit.
- `payload_prefix`: off those lengths, a nonblank leaf payload that is a proper prefix of its
  span text with further words is faulted, even if the span does not cover a whole file.
- act_qualified: a reference naming another act ("of Act No. 1 of 2009", any case) is noted as
  unverified locally; "this Act" and "these" are excluded.
- CDATA: text inside CDATA sections is read literally; markup and entities in it are not
  interpreted.
- T8: block tags read as an optional space, never between two digits.
- Source mode: plain tries literal T0 to T2 first; see §4 for the projection fallback and its
  limits. The markup lexer handles CDATA, comments, processing instructions and quoted attributes.

### 10.2 Residual and hand-off
The residual (120 fail, 43 approximate, 1,229 cut prefixes, 344 previews) comes from upstream
text loss: payloads cut at the caps and table text dropped upstream. It is not repaired by a
second parse. Each quarantined file is handed to the tax effort as one line per (file, topic) in
/data/lint/work/tax_handoff/faults.jsonl, written by _scratch/p7/hand.py under flock, with a
receipt _scratch/p7/handoff_receipt.json. Run f receipt: 1,251 lines (sha256 b6263c23…),
1,184 files, files equal to quarantined files: true; the kg text_sha1 line sent earlier is not
repeated.
Run j: the 1,185 quarantined files are all handed off (the 1,184 of run f and ps/maqam_leg237, one
line appended). Receipt _scratch/p7/handoff_receipt.run-20261215j.json (the run f receipt is kept):
quarantine sha256 9c02ab9b…, 1,185 quarantined files equal to the files named in our lines; our lines
are 1,254 of the 1,596 in faults.jsonl at the receipt (line 319 kg text_sha1; 331..1,581 run f, same
sha256 as the run f receipt; 1,592 FLAG-3 reference; 1,594 ps/maqam_leg237); the other lines come
from other lanes.

## 11. Whole-import review (B1 rules v2)

After `taxast.bundle`, before drawing any sample or requesting review, run
`python -m compiler.frontends.taxast.review_census GEN NEW_DIRECTORY --commit IMPORT_SHA`
from the project root. `GEN` is the **full** sharded store generation with
`shards.json`, not either sample twin. Compare the inventory to the frozen
upstream manifest as well. A changed decision requires a new generation,
not edits to the ledger. Never send imported acts back through a legal parser.

* `census.json` records the import and screen pins, whole-import, country and
  upstream-parser totals. `files` includes opaque side files; `documents` counts
  the trees (including those not eligible); `native_nodes` counts input nodes,
  `rows` the emitted node table including roots and headings, `provisions` only
  provision rows. The eligible digest covers sorted eligible relative file paths,
  UTF-8 with one LF each. `aligned` counts complete rendition roots and `lost`
  counts documents with gaps or overlaps between owners, not incorrect roles.
  `no_rendition` earns no credit. This test cannot show correctness of upstream
  node spans, hashes, roles or citations.
* `review.jsonl.gz` has one record per tree. `hits` are the shared detector's
  `[node_key,class,confidence,blob,byte_offset]` tuples; `proposals` record the
  split of a provision's own piece into `[start,end,kind]` candidates from
  the shared boundary rules. All intervals are half-open rendition bytes.
  Neither modifies the import. Candidate rates use documents, not number of
  hits. High-confidence signature-only leads are separate from serious leads.
  Read the evidence before counting a failure, and check non-hits for missed
  errors. `serious` and `closing_only` remain null until independently decided.
  A failure inherited from the native tree still counts for acceptance; send
  confirmed upstream faults back for correction by the originating project.

## 12. Identifying an import and its eligibility cut

Do not join generations by profile, run label, or snapshot date alone. From the
same implementation, after §11, name the **import** commit, not the revision
adding the diagnostic:

```
python -m compiler.frontends.taxast.review_pin GEN NEW_DIRECTORY \
  --commit IMPORT_SHA --ownership-map MAP --census CENSUS_DIRECTORY/census.json
```

This reads one shard at a time; the sidecar is not a change to stored manifests.

* `eligibility.jsonl`: one line per upstream file in relative path order,
  with upstream, held and rendition hashes where present. Opaque inputs have
  a reason and null eligibility. For imports the quarantine reasons and gaps
  feed the same counter policy as the importer. The result must agree with
  tree and statistics records; a true value is **not** a judgment about
  native structural accuracy. An unsigned ownership map is not release approval.
* `pin.json`: `build_pin` is the SHA-256 of its `pins` object as compact
  sorted-key UTF-8 JSON with one LF. It covers the input snapshot, import
  commit, implementation digest, ownership record (including map SHA-256), run
  summary digest, shard-index digest, eligible-list digest (§11) and ledger
  digest. The ledger uses the same encoding per line. Compare by file, then
  by these hashes, to distinguish an input change from a policy change.
  The census must agree on the common pins, population and row counts.
* `files = opaque + trees`; `trees = eligible + quarantined`.
  `native_nodes` counts rows with an upstream sequence number, `rows` all
  emitted core node rows including projections (legacy shard manifest
  `nodes`), `provisions` just rows whose kind is `provision`. These are
  different denominators. `source_blobs` is the distinct union of input
  files and held originals. `text_only_blobs` counts rendition hashes not
  in that union, also distinct across shards. Their sum is `all_blobs`.
  Inventory closure and blob hashes are checked separately in each shard.

### Binding the next review to the same import

Only after upstream correction, use `compiler.frontends.taxast.b1` twice with fresh
outputs, the same frozen snapshot and run, import commit, seed, harness and identity.
For each twin, before review:

1. Verify `bundle.json`'s three `files_sha256` entries, sample draw and commit pins.
   Match `input_run/summary.json` and `eligible.txt` by SHA-256 to `pins.summary`
   and `pins.eligible_files_sha256` from §12. Check the eligible list itself against
   all and only true rows in `eligibility.jsonl`.
2. Join `sources.jsonl` by `id` to the ledger's `file` for every distinct sampled
   id. Require exact set equality to the sample, true eligibility and matching
   `tree_id`, `upstream_sha256`, `source_sha256` against `tree`, `upstream`, `held`.
3. Supply the whole-import country rates, `title_unproved` totals (no heading credit),
   review and pin sidecars with the twins. Record their SHA-256 values together
   with both bundle hashes in the review submission. These cross-checks and attachments
   are separate from the sample writer. Do not modify a frozen bundle or treat
   detector leads as independent decisions.
