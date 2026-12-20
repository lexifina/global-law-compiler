# Row schemas of the identity contract, version 1

These files give the written form of every row the identity core stores or releases. They belong to the
contract `identity/1` (compiler/IDENTITY.md). The form is JSON Schema, draft 2020-12.

| File | Row | Written by |
|---|---|---|
| `defs.schema.json` | shared forms: keys, hashes, days, times, generations, evidence | |
| `registry_row.schema.json` | one line of the key registry (mint or retire) | `compiler/ids/registry.py` |
| `occurrence_row.schema.json` | one line of the crosswalk: where a provision was seen in one build | `compiler/ids/crosswalk.py`, `resolver.py` |
| `alias_row.schema.json` | one official identifier and the key it names | `compiler/ids/crosswalk.py` |
| `lineage_event.schema.json` | one event between two versions of a work | `compiler/ids/lineage.py` |
| `tombstone_row.schema.json` | one withdrawal of a source or retirement of a key | `compiler/ids/tombstone.py` |
| `manifest.schema.json` | the manifest of one release of the five stores | `compiler/ids/manifest.py` |
| `text_record.schema.json` | one text that spans point into, with its page map | `compiler/ids/spans.py` |

## What a schema checks, and what it does not

A schema checks the written form only: the fields a row has, their types, the form of each key, the closed lists,
and which fields go together. Everything that needs the other rows, the bytes or the calendar is checked by
`compiler/ids` and stated in each schema's description: that a key is registered, that a row hashes to its own key,
that the registry chain is unbroken, that a day exists, that a name is in NFC, that a list is sorted, that a page
map covers its text. A row that fits its schema is therefore not yet a valid row. The schemas are meant to be no
narrower than the code; the test tries that only on the rows named under Test.

## Stores

A store is its rows as canonical JSON (keys sorted, no spaces, UTF-8, NFC), one row a line, each line ended by LF.
The registry, the occurrences, the aliases, the lineage and the tombstones are five stores; a manifest describes
one release of the five. Text records are not one of the five stores, and a manifest does not count them.

## Versions

The folder `v1` belongs to `contract_version` `identity/1`. A change of a field, of a closed list or of a key form
is a new contract version and a new folder; the files here are then left as they are.

The lineage schema gives the released form of an event. `lineage.event()` alone accepts any NFC name as an address
and any plain evidence that its source allows; the schema is as wide as that.

## Test

`compiler/tests/identity/test_schema_v1.py`, read with `compiler/tests/identity/schema_check.py`:

1. every schema file is read whole, and the reader refuses a schema that uses a keyword it does not implement;
2. every row of every frozen fixture file fits (registry, occurrence, lineage and tombstone rows; the fixtures
   hold no alias), and each stored line is the canonical form of its row;
3. rows the fixture files do not hold fit too: the manifest of each fixture's stores, one text record of each
   method, one alias;
4. planted wrong rows are refused: one fitting row of each of the seven row schemas is changed in one way at a
   time (a field dropped, an unknown field added, a value of no allowed type, a key or hash cut short, a constant
   or listed value replaced). The test pins the number planted and lists every changed row that still fits, with
   its reason.

Not tested: that the closed lists and key forms written here equal those in `compiler/ids`, and that every row the
code accepts fits. Until that is tested, the code decides and a difference is a fault of the schema.
