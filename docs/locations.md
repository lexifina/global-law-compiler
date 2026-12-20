# Locations of proofs and error records

Every proof and every published error record has a stable id that does not depend on where its file sits.

| What | Where | Id |
|---|---|---|
| Lean proof file | `proofs/lean/<source>/<family>/...` | first line `-- proof-id: pf-<12 hex>`; a theorem is `<file id>#<name>` |
| Python or SMT-LIB proof file | `proofs/z3/<source>/<family>/...` | `# proof-id: pf-...` (Python, after a shebang line) or `; proof-id: pf-...` (SMT-LIB) |
| Z3 question record | `proofs/z3/questions/<family>/<check>.jsonl` | field `proof_id` (`zq-<12 hex>`), one record per line |
| Error record | `errors/<country>/<key>.json` | field `key`, with `"record": "error"` |

Sources: `pipeline` (theorems and solver files of the checking pipeline), `defect` (one Lean theorem per error), `stream`,
`exploratory` and `improver`. Families follow the error explorer's proof families.

An error record holds the key, country, kind, act and its title, provision, the quoted words, the reason, the official page,
the status and confirmation route, and the ids of the proofs that back it. Only counted errors are published; errors in tax acts
are not.

## The manifest

`manifest/locations.json` maps each proof id to its path, git blob id and, for Lean files, the line of each theorem, and each
error key to its path and blob id. A link is `https://github.com/<owner>/<repo>/blob/main/<path>#L<line>`, or the same with a
commit in place of `main` for a permanent link.

After moving or renaming any of these files, rebuild the manifest with one command and commit it:

```sh
python3 tools/rebuild_manifest.py
python3 tools/rebuild_manifest.py --check   # exit 1 when the manifest is out of date
```

The script finds every file by its id line or key, so no path is written anywhere else.
