# The build store (`compiler/store`)

A content-addressed store for syntax trees and other generated output. Trees never go
into git; they go here. Status: accepted by the independent verifier at `9cbbe028` on synthetic
fixtures (ACCEPTANCE.md); releases have been promoted in the live root since 18 December 2026.

## Where
- Live root: `/data/lint/ast-store/glc-core-store` (made with `Store.init`). Its
  parent `/data/lint/ast-store` is shared with other jobs and is not a store: never
  initialise, sweep or collect there. `Store.init` refuses a folder that holds anything
  other than a store, and a root inside a tree named in `protected`.
- In the root: `STORE.json` (format), `current` (the pointer file: current, previous,
  staging, retired), `.lock`, `objects/`, `releases/`, `revocations/`, `inputs/`,
  `ledger/`, `tmp/`, `drafts/`.

## Keys
- An object's key is the SHA-256 (hex) of its bytes: `put_blob`, `put_file`, `put_stream`.
- A tree is an object that lists table name -> key in canonical JSON: `put_tree(tables)`.
  The same tables in any order give the same key, and writing them again adds nothing.
- `build_key(source id, adapter version, schema version)` names a unit's build.
- The manifest carries the identity contract's versions and a registry snapshot
  (`REQUIRED_IDENTITY_FIELDS`). The store keeps these as given; it derives no
  provision or expression key itself.
- A five-store identity record also names `alias_snapshot`, `occurrence_snapshot`,
  `lineage_snapshot` and `tombstone_snapshot`, each with its `_rows` count: all four
  or none (`FURTHER_STORES`). Every field ending in `_snapshot` is a pinned object
  (`identity_snapshots`): staging, promotion and roll-back refuse a release when one
  is absent, does not hash to its key or holds another number of rows than stated,
  and collection keeps them for the current, previous and staging releases. The store
  does not read the rows: whether the five stores agree with one another is the
  identity package's check. A record that names the registry only stays valid.

## A release
One manifest per release: `REQUIRED_MANIFEST_FIELDS`, and per unit `REQUIRED_UNIT_FIELDS`
(source, adapter version, build key, tree, source list, licence, counts);
`validate_manifest` checks one. A complete small example is `_manifest` in `smoke.py`.

    store = Store.init(root)                    # or Store(root) for an existing one
    store.stage_release(manifest)               # seals the manifest; one staging release at a time
    store.sign_off(release, role, statement)    # staging only, for the sealed manifest
    store.promote(release)                      # refused without that sign-off
    store.rollback()                            # the previous release is current again
    store.gc(dry_run=True)                      # lists what collection would remove

Two complete generations are kept, current and previous. An older one is listed as
retired in the pointer file, and `gc` removes the objects no kept release needs; an
unreferenced object younger than `grace_seconds` (default one hour) is spared.
`verify()` re-hashes every object. Withdrawals: `revoke(tombstones)`, `revocations()`,
`check_tombstone`; see `compiler/tests/store/test_revocation.py`.

## Reading (what a pilot uses)

    r = Store(root, read_only=True).release("current")     # or a release id
    r.id, r.manifest_sha256, r.role, r.manifest
    r.units(); r.tables(unit); r.read(unit, table, check=True); r.open(unit, table)

A reader keeps the release it opened when a later one is promoted. A staging release is
readable by its id from a read-only store, without promotion: to try a build, make a
store root of your own in an empty folder, stage there and read it by id.

## Checks
- `python -m compiler.store.smoke [--base DIR]`: twelve named checks on a synthetic store
  in a throw-away folder; exit status 0 only when all hold. Importable: `smoke.run()`.
- `python -m pytest compiler/tests/store -q`. `GLC_STORE_TEST_BASE=DIR` places the
  throw-away roots under DIR. No test opens the live root.

## Known limits
- The pointer file and the files in `revocations/` are plain files and the ledger is not
  hash-chained: whoever can write them decides what is current and what is withdrawn.
- `Release.read` re-hashes table bytes only with `check=True` (`open` never does);
  `verify()` covers every object. Trees and source lists are re-hashed on every read.
- One staging release at a time: several builds cannot stage in one store at once.
- `stage_release` keeps 30 GiB free by default (`min_free_bytes`).
- A store made by an earlier revision that never promoted has no pointer file and is
  refused; make it again with `Store.init`.
- The unit record has no field for dependency or context evidence (FLAG-30101, open).
- Never run at scale: a generation of about 26 GB has not been written or collected.
