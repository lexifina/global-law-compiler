# Example B1 submission (legislative, illustrative only)

A transport example for the interim direct checks, not a new gate or a harness specification. Equivalent layouts are welcome; document any differences. Freeze `ast-store/<branch>/b1/bundle.json` **last** by atomic rename. Do not update in place. Use actual full pushed commits and unclaimed branch pin. Notify the verifier on freeze.

```json
{
  "branch": "glc-f-example",
  "commit": "<40 hex branch commit>",
  "harness": "c51594e51da5d22c6aeb3757f2eefa9ed7556108",
  "identity": "6675c9d3df66487db15295d4ee920ee578570330",
  "eligible": ["unit:a", "unit:b"],
  "eligible_method": "<scope, frozen inventory and exclusions, command>",
  "seed": 12345,
  "sample_method": "random.Random(seed).sample(eligible, 2000) if len(eligible)>2000 else eligible",
  "sample": ["unit:a", "unit:b"],
  "store": ["sample/s00"],
  "source_map": "sources.jsonl",
  "rerun": "<exact pinned entry point and arguments; write only to a fresh output directory>"
}
```

* Branch-relative to `b1/` above. A path to one ID per line in fixed order (give encoding, format, digest) works for long lists. IDs must be distinct. Document population, strata if any, seed type, ordering and draw code. Exclude sealed inputs before listing. Do not transfer personal data to the repository.
* Prefer ordinary `manifest.json` (actual commit), `tables/*.jsonl`, `blobs/<sha256>` at each store path. For a packed sample document exact reader, inventory and digests. Include the reproducible second run or provide safe local replay steps and dependencies (no network). For a hook, include pinned consumer, hook commit and commands actually used.
* Example map row: `{"id":"unit:a","tree_id":"t:<hex>","source_sha256":"<hex>","path":"<original held file beneath /data/lint>","shard":"sample/s00","stated_provisions":3,"count_basis":"<visible evidence or independent publisher field>"}`. One row per binding/component; explain shared trees. If derivable from existing tables, document that derivation instead. State coverage of counts and explain absent declarations; list every discrepancy. Include extraction recipe/version, page map, unparsed marks and reasons where applicable.
* Pin the actual identity implementation; `node_key(tree, [])` at root, `node_key(tree, [ord, ...])` below root. A matching digest of two runs is not a substitute for checking the contract. Operational-only measures are separate.
