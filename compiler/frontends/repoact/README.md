# repoact: family adapter for repositories with one file per act (family B)

The list of collections this front end reads is not in this repository. `n:ee` is the P2 pilot and is skipped here.
Gazette-like units (`2:hu-kozlony`, `2:tr-gazette`) are shared with the gazette
family: claimed here only until the reviewers split them.

## Interface (milestone 1)
- `parse.parse(data: bytes, path: str) -> list[Line]`: classify each line
  (front matter, heading, designation, quotation span, contents list, table, body).
- `adapter.build(unit, rel_path, data, source) -> dict[str, list]`: tables for one
  source file in the core row shapes (acquisition, source, text, rendition, tree,
  node, reference, stated_count, index_act) and `_blobs`.
- `run.py --unit U --shard N --out DIR`: writes `sNN/{manifest.json, tables/,
  blobs/, stats.jsonl}` as the UK pilot does; one stats line per tree with id,
  nodes, provisions, stated, sha_ok, unparsed, references, tree_id.

## Dependency pins (cores not merged; keys provisional)
- glcv (reference keys and checks): origin/glc-verify c2e0eeb, copied into compiler/tests
- compiler/ids: origin/glc-core-id 8a53f00 (WIP); store: origin/glc-core-store 2ce28a5
- patterns: glc-p1-uk e5f24c8 (store layout), glc-p2-ee 3a6eafe (adapter rows)
- main: f6bcb2b

## Gaps
- Keys come from `glcv.keys` until compiler/ids M1 is frozen; rebase when it merges.
- No bulk parse until capacity is cleared by the reviewers.
- Native history inputs: the repositories hold the consolidated text as published by
  each repository; versions come from the repository history (not read in gen1).
