# compiler/tests: the acceptance harness

Every step and pilot is judged by this harness, and the maintainers merge a branch only when the
verifier's verdict in `acceptance/<branch>.json` passes. A self-test never counts as a pass.

## Bundle contract (what a branch hands to the verifier)
A bundle is a directory:
- `manifest.json`: branch, commit, run, and optionally key_spec and releasable.
- `tables/<table>.jsonl`: one JSON object per row. The tables are source, text, acquisition,
  rendition, tree, node, reference, notread, stated_count, and for courts decision, party and opinion.
  Each table uses the fields of the AST design tab. `glcv/spec.py` lists the required fields per table.
- `blobs/<sha256>`: the bytes of every source file and every extracted text, named by hash.

A node lists its `segments` as (text_sha256, start, end) byte spans. The harness rebuilds each text
from the spans of the tree, so the replay is exact to the byte.

## Checks (`glcv/checks.py`, `glcv/court.py`)
The checks follow the nine-check contract:
- C01: inventory and provenance. Source and text hashes, replay of the source, acquisition, replacement and inventory.
- C02: schema. Required fields, closed enumerations, conditional fields, the content model and roles.
- C03: byte replay and counts. Spans, inside-parent, sibling overlap, ord, full byte replay with gaps
  classified, and counts against the file's stated counts.
- C04: identifiers. Uniqueness in the bundle and across the corpus (`--corpus`), tree integrity, key
  recomputation, and determinism over two runs.
- C05: references resolved or explained. A reference to an act we do not hold is a coverage gap.
- C06: inferred parts and labels marked.
- C07: planted faults (`glcv/planted.py`). At least 50 kinds, and each one must be rejected by the check it names.
- C08: reconciliation with the act index.
- C09: blind samples (`glcv/sample.py`). At least 95 % on a fresh sample of 30 or more for each
  check, node kind and language family. A "wrong" from either reader blocks the item.
- K01 to K06: checks specific to court decisions.

Parser-change key retention (`glcv/retention.py`, IDENTITY.md) matches nodes on expression key and
address, never on occurrence keys. Every match must keep its provision key and expression key.

## Verdict (`python -m glcv.accept`)
Each threshold gets one status: pass, fail, pending, unavailable, blocked or not_applicable.
- The overall result is pass only when every applicable threshold passes.
- Any pending, unavailable or blocked threshold makes the overall result incomplete.
- A fixture-scope run gives at best `fixture-pass` and never a live pass.
- `--self-test` gives at best `self-test-only`.

Every verdict names the verifier, the tested commit, the base, the scope (fixture or live) and the
stage (prototype or operational).

## Run
    /data/lint/venv/bin/python -m pytest compiler/tests -q
    cd compiler/tests && python -m glcv.accept --bundle DIR --bundle2 DIR2 --rebuild DIR3 \
        --branch B --commit C --base M --scope live --stage prototype --step 0 --out acceptance.json

## B1 baseline command (work/glc/B1.md, rows 1 to 6)

    cd compiler/tests && /data/lint/venv/bin/python -m glcv.baseline \
        --bundle /data/lint/ast-store/<job>/b1/bundle.json --rerun <folder> --out <file.json>

Exit 0 only when rows 1 to 6 all pass; a row with nothing to count fails as uncomputed.
Bundle fields read: branch, commit, harness, identity (full commits), eligible, seed, sample,
store (folders relative to b1/, each manifest.json + tables/*.jsonl + blobs/<sha256>, with
manifest.commit = the bundle commit), source_map (JSON lines). Map row: id, tree_id,
source_sha256, path (the held file), shard (one of the store paths), stated_provisions (null
when the source states none), count_kind (optional, default provision). `--rerun` is a folder
holding the same store paths from a second build at the same commit.

| row | what is compared |
|---|---|
| bundle | fields; the three pins exist in the repository; sample = random.Random(seed).sample(eligible, 2000), or all when fewer; store manifests carry the bundle commit |
| exact_source | tree rebuilt from its nodes = its whole text, byte for byte; text = source (NFC, LF) when as_received; source hash = hash of the held file |
| nothing_lost | for every sampled tree (one input can have several): no non-blank text outside every node unless a not-read span covers it; no text owned by two nodes. Report each affected source id, tree id and all faults. The unit is the distinct (shard, tree id) bound to a sampled id: a sampled id with no row and a row whose tree id is not a string or number are one bad unit each; a tree named again is counted once and listed under `repeated_bindings`; `trees_by_loss_class` counts the bad trees as gap, overlap, unbound or other |
| counts | stated_provisions = number of nodes of count_kind, for at least 99% of the ids that state one |
| keys | every node key = node_key(tree, path) of compiler/ids loaded from the repository at the identity pin (root: empty path); every sampled tree has the same keys, parents, order, kinds and spans in the rerun |
| planted | every planted fault kind of the harness rejected on the harness fixture, clean fixture accepted |

Not computed: row 7 (the output lists up to 100 seeded nodes under `spot` for the verifier to read
against the source; require at least 95% correct in address, heading and span, report the
95% confidence interval and number of absorption errors) and row 8 (flags). Limits: packed stores are not read (the command stops;
record the row as failed, unavailable); a text that is not as_received is not re-extracted from
its source; a source file shared by several trees fails exact_source; the tree key is checked
for its written form only, not rebuilt from work, expression, rendition and build specification.
