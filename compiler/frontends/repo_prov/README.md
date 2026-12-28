# repo_prov: family adapter for repositories with one folder per act (family A, "repositories per provision")

Scope: `docs/families/repo-prov-units.tsv` (1,038 units, 22,359,543 provisions by the
index census, largest first; sha256 652bb0de7737e1bb1295554444baa8009cde1bd471ac37eee01aebfb89e8764e).
Built by `docs/families/repo-prov-units.py` from `<part>/index/<unit>/META.json` "adapter"
(lawlint.adapters.provfolder 1,037 units, actfile 1). Excluded before listing: sealed folders
(coe-ecthr, any SEALED.md), Austria's RIS units (`n:at`, `s:at-*`, collected by one fetcher),
`n:jp` (P5 pilot), `n:ee` (P2 pilot).

## Interface (milestone 1)
- `run.act_files(e, cp) -> list[path]`: the source files of one act folder in path order, as
  the lint engine lists them (read only).
- `folder.emit_act(out, rec, keys, run, cfg, act) -> (tree_id, stats)`: rows of one act folder
  (one tree per act folder; its root covers every file's text) in the core row shapes
  (source, acquisition, text, rendition, tree, node) plus `_blobs`; `adapter.emit(out, rec, data,
  keys, run)` does the same for an act held as one file.
  Provisions are the engine's chunks (path, label_raw, heading, line_start, line_end, file);
  line spans become utf-8 byte offsets in the file's normalised text (NFC, LF).
- Labels: `ext.label_key` is the engine's path-assisted key; `ext.blind_label` is read from the
  node's own words only. `label_raw` is set only when the bytes stand in the node's text
  (`label_source` text), else `counted`. Both counts go to the shard stats (path vs blind).
- Identity: `provision_key = "p:<unit>-" + sha256(work|label_key)[:20]`; a repeated address in one
  expression withholds the key from every row of the group (`ext.identity_pending = address_collision`).
- Acquisition is bound at the tree (one per act folder and file set), not at the text, so the same
  bytes under two paths give two acquisitions and two trees.
- `run.py scope --out DIR`, then `run.py build --scope DIR --shards A-B [--workers N]`: writes `sNN/{manifest.json, tables/,
  blobs/, stats.jsonl}` as the UK pilot does; one stats line per tree with id, nodes, provisions,
  stated, sha_ok, unparsed, references, tree_id, path_labels, blind_labels, errors.

## Dependency pins
- glcv (reference keys and checks): tracked from main (glc-verify f523c07, merged in 67f000b)
- compiler/ids: tracked from main c60e59f (glc-core-id 95b771b merged; last change 3cc4614); keys.py and canon.py
  are identical to glc-core-id 97e42aa (the earlier pin), so keys are unchanged. fetch_ids.sh never deletes: it does nothing when compiler/ids
  is tracked (core landed), checks an existing untracked copy, and only extracts when none exists. Store: compiler/store on main (0e17bb7)
- patterns: glc-p1-uk e5f24c8 (store layout), glc-p2-ee 3a6eafe / 24c5e20 (adapter rows, finish)
- lint engine (read only, PYTHONPATH): /data/lint/engine lawlint.adapters.families
- main: c60e59f (merged)

## Commencement evidence
The instrument root belongs to the current expression. For a Korean `buchik-*.md` (also `buchik.md` with a standalone 부칙 title) first
clause or Taiwan final numbered `article/*.md` with a part-specific exception to
commencement, `ext.parts_unstated=true` warns against a single force date.
`ext.commencement_members` identifies the supporting one-based members. This is not a
force event or a finding about the latest amendment. Absence is unknown. No dates
are derived from authorship or from application clauses.

## Gaps
- Keys come from compiler.ids as merged on main (c60e59f).
- Versions and lineage: the held corpora are shallow one-commit clones, so each unit gives one
  expression (the held consolidation). No history input exists for this family (only
  estonia-law.git has full history in /data/lint/ast-inputs). Versions/lineage acceptance is
  blocked by this missing input, not by code.
- `stated` is 0: the repositories carry no independent stated count of provisions.
- Tax acts: units are checked against the P7 ownership map before parse; owned acts are routed
  (profile), not parsed twice.
- No bulk parse until the reviewers clear capacity.
