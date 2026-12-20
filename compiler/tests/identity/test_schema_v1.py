"""The row schemas of the identity contract (compiler/schema/identity/v1).

1  Every schema file is read whole: no keyword is skipped, every reference is found.
2  Every row of every frozen fixture file fits its schema, and each stored line is the canonical form of its row.
3  Rows the fixture files do not hold fit too: the manifest of each fixture's stores, a text record of each
   method, one alias.
4  Planted wrong rows are refused. For each of the seven row schemas a row that fits (the control) is changed in
   one way at a time: a field dropped, an unknown field added, a field given a value of no allowed type, a key or
   hash cut short, a constant or listed value replaced. PLANTED pins how many rows of each kind are planted and
   OPEN lists the changed rows that still fit, each with its reason.
5  The reader refuses a schema with a keyword it does not implement.

Not tested here: that the closed lists and key forms written in the schemas equal those of compiler/ids, and that
every row compiler/ids accepts fits (only the rows of 2 and 3 are tried). A schema checks the written form only.
"""
import json
import pathlib
import re

import pytest

from compiler.ids import crosswalk, manifest, registry, spans
from compiler.ids.canon import canonical_json, hashed_key, sha256_hex

from . import schema_check as S
from .fixtures import run as R

HERE = pathlib.Path(__file__).resolve().parent
NAMES = ("alias_row", "defs", "lineage_event", "manifest", "occurrence_row", "registry_row", "text_record",
         "tombstone_row")
SCHEMA_OF = {"registry": "registry_row", "aliases": "alias_row", "occurrences": "occurrence_row",
             "lineage": "lineage_event", "tombstones": "tombstone_row"}
P1 = registry.key_token("provision", 4)
Q, SHA = hashed_key("acquisition", ["a"]), sha256_hex(b"x")
KEYLIKE = re.compile(r"([a-z]:)?[0-9a-f]{64}|[a-z]:[0-9a-z]{9}")
PLANTED = {"unknown": 7, "dropped": 83, "no_type": 83, "short_key": 29, "not_listed": 11}
# `by` names a key or an official identifier in any one-line form (tombstone._by_ok): a key cut short fits.
OPEN = [["tombstone_row", "short_key", "by"]]


def frozen(case):
    return json.loads((HERE / "fixtures" / (case + ".rows.json")).read_text(encoding="utf-8"))


def text_records():
    return [spans.text_record(b"abc", b"abc", "identity@1", SHA, "as_received"),
            spans.text_record(b"abc", b"<p>abc</p>", "strip@1", SHA, "markup_stripped"),
            spans.text_record(b"a\nb\n", b"%PDF-1.4", "layer@1.0", SHA, "text_layer", [(1, 0, 2), (2, 2, 4)], Q),
            spans.text_record(b"ab", b"II*\x00", "reader@5", SHA, "page_reading", [(1, 0, 2)])]


def controls():
    """One fitting row for each of the seven row schemas."""
    world, _ = R.run("split")
    out = {SCHEMA_OF[s]: json.loads(frozen("split")["stores"][s][-1]) for s in R.STORES if s != "aliases"}
    out["alias_row"] = crosswalk.alias("oj", "eli", "v/1", P1, {"scheme": "eli", "value": "v"})
    out["manifest"] = manifest.build("g1", world.blobs())
    out["text_record"] = text_records()[2]
    return out


def plants(name, row):
    """(kind, field, changed row) for every planted fault of one control row."""
    doc = S.load(name + ".schema.json")
    closed = [f for f, s in doc.get("properties", {}).items() if "enum" in s or "const" in s]
    yield "unknown", "zz", dict(row, zz=1)
    for f, v in row.items():
        yield "dropped", f, {k: x for k, x in row.items() if k != f}
        yield "no_type", f, dict(row, **{f: 1.5})
        if type(v) is str and KEYLIKE.fullmatch(v):
            yield "short_key", f, dict(row, **{f: v[:-1]})
        if f in closed:
            yield "not_listed", f, dict(row, **{f: "zz not listed"})


def plant_summary():
    count, still = {}, []
    for name, row in sorted(controls().items()):
        assert S.fits(name, row) == [], name
        for kind, field, changed in plants(name, row):
            count[kind] = count.get(kind, 0) + 1
            if S.fits(name, changed) == []:
                still.append([name, kind, field])
    return count, still


def test_every_schema_file_is_read_whole():
    assert sorted(p.name for p in S.FOLDER.iterdir()) == sorted([n + ".schema.json" for n in NAMES] + ["README.md"])
    for name in NAMES:
        assert S.audit(name) >= 15, name


def test_every_fixture_row_fits():
    seen = dict.fromkeys(("files", "builds", "build_rows") + R.STORES, 0)
    for case in R.CASES:
        doc = frozen(case)
        assert sorted(doc) == ["case", "rows", "stores"] and doc["case"] == case
        assert sorted(doc["stores"]) == sorted(R.STORES)
        seen["files"] += 1
        for build in doc["rows"]:
            seen["builds"] += 1
            for row in build:
                seen["build_rows"] += 1
                assert S.fits("occurrence_row", row) == [], (case, row)
        for store, lines in doc["stores"].items():
            for line in lines:
                row = json.loads(line)
                seen[store] += 1
                assert canonical_json(row).decode("utf-8") == line, (case, store)
                assert S.fits(SCHEMA_OF[store], row) == [], (case, store, line)
    assert seen == {"files": 7, "builds": 19, "build_rows": 45, "registry": 60, "aliases": 0, "occurrences": 45,
                    "lineage": 2, "tombstones": 1}


def test_rows_outside_the_fixture_files_fit():
    for case in R.CASES:
        world, _ = R.run(case)
        assert S.fits("manifest", manifest.build("g1", world.blobs())) == [], case
    records = text_records()
    assert [r["method"] for r in records] == list(spans.METHODS)
    for r in records:
        assert S.fits("text_record", r) == [], r["method"]
    assert S.fits("alias_row", controls()["alias_row"]) == []


def test_planted_wrong_rows_are_refused():
    assert sorted(controls()) == sorted(n for n in NAMES if n != "defs")
    count, still = plant_summary()
    assert count == PLANTED
    assert still == OPEN


def test_reader_refuses_a_keyword_it_does_not_implement():
    assert S.errors({"type": "string"}, "2021-07-01", {}) == []
    with pytest.raises(S.SchemaError):
        S.errors({"type": "string", "format": "date"}, "2021-07-01", {})
