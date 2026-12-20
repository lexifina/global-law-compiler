# F2A landing family: acceptance tools (path-blind counts, coarse-file reconciliation)
Not a parser. The parser is glc-f-land-prov's `compiler/frontends/landprov/` (branch glc-f-land-prov).
- `blind.py`: reads only a file's bytes (never its path, file name or index label) and returns the designation
  that opens it (`first_label`) and the designations of its own level inside it (`inner_labels`).
  `compare(index_label, blind_label)` -> exact / norm / other / none / nonprov (leg review findings 4.5).
  `reconcile_file(rows, data, tree_provisions)` -> one / match / split / coarse / fewer_marks / unmarked /
  rows_without_marks / tree_short.
- `blind_run.py <out> part:unit:root ... [--sample N]`: per unit totals (`<unit>.blind.json`) and the coarse-file list
  (`<unit>.coarse.jsonl.gz`). Output goes to the build store, never into git.
- Layout notes for the units claimed by glc-f-land-prov-2 (cn-gongbao-split, lv-vestnesis-split, lv-local, cr-gaceta):
  `index.txt` gives the reading order (not file-name order; `pt-NNN-dup-K.md` files are repeated numbering in lists
  and annexes); `text.md` is an unsplit act; `meta.json` carries `url` (cn) or `source_url` (cr) and `source_file`;
  lv-local `corpus.json` carries publisher and licence.
