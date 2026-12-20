# Gazette family adapter (job glc-f-gazette)

Status: WORK IN PROGRESS. Not a pass; acceptance unmet; core M1 not frozen.

## Scope
The list of collections this front end reads is not in this repository.

## Interface
- run.py --unit <prefix:unit> --shard-root <dir> [--limit N] : one unit into shards
  s00, s01, ... of at most 2,000 source files; each shard holds manifest.json,
  tables/, blobs/, stats.jsonl (id, nodes, provisions, stated, sha_ok, unparsed,
  references, tree_id, ms).
- adapter.py: detect_layout(text, unit) -> layout name; parse(text, layout) -> items
  (issue split into published items, headings, provisions, furniture).
- split.py: issue -> item boundaries from publisher item markers first.

## Dependency pins
- glcv (validator): origin/glc-verify 66654f1 (copied into compiler/tests/glcv)
- ids: origin/glc-core-id ba0c469 (WIP); store: origin/glc-core-store b0d2cbc
- pattern: origin/glc-p1-uk e5f24c8 (compiler/frontends/clml/run.py)
- branch base: merged with main c60e59fd (16 Dec 10:27Z, identity core on main).
- template: glc-f-land-act 8355522 (compiler/frontends/landact)

## Gaps
- Keys from the identity core on main (compiler/ids, main c60e59fd; idkeys.IDS_PIN). canon.py,
  keys.py, context.py and __init__.py are byte-identical to glc-core-id 97e42aad, so keys of
  trees built at 97e42aad are unchanged.
