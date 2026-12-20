# Belgium and Switzerland: multilingual legislative sources (P9)

The unit of ingestion is a held source file, not an inferred act or a pair of texts.
Each tree points to an acquisition (path, holding, source hash, retrieval and licence)
and rendition. Distinct acquisitions remain distinct even for identical bytes. Offsets
are half-open UTF-8 byte ranges in the text layer; the original source is kept separately
when NFC or line endings differ. Use the acquisition edge, not just the text hash, to
recover provenance.

## Language and identity

* Root `ext.lang` records the expression's BCP 47 tag, including `und` when unknown.
  `ext.lang_basis` distinguishes `publisher_path`, `collection`, `detector` and `und`.
  A differing provision language is recorded in `node.lang`. Belgian `ext.block_lang`,
  when present, distinguishes a parallel language block in the address. It is not
  evidence of authenticity. `ext.authentic` defaults to `unknown` without evidence.
* `labels.py` and `ch_labels.py` distinguish printed designations from canonical keys.
  Belgian scope can include a quoted series, an annex, or an attached instrument.
  A counted suffix `~N` disambiguates occurrences, not legal continuity.
* The adapter emits **candidates**, not provision keys. `ext.identity_pending` can
  mark `no_resolver` or `address_collision`. Its path-qualified expression name is
  provisional too. See `compiler/IDENTITY.md` for the citable pair; neither the
  candidate nor the node key is a substitute.
* `twins.py` compares declared publisher folders for the same instrument, pairing
  identical provision file names across languages. Unverified pairs are not linked.
  Parallel texts are not merged; a French text may have both Dutch and German twins.
  Length and number checks are diagnostic only. This matcher is separate from the
  per-file shard writer and does not mint keys.

## Build and review

`gen1.py` writes `be/sNN` and `ch/sNN` in sorted eligible path order, up to 2,000
files each. Each shard has a manifest, tables, blobs, stats, keys and a shard summary.
Run at a fixed commit with the two held histories and an unused output path.
`preflight.py` streams the same eligible set through the shared detector without
writing a generation. `b1.py` consumes the same-pin report for a seeded double build.
Detector leads count distinct documents (serious before closing); they are **not**
adjudicated defects. Verify both stores and read the source before assigning a verdict.
