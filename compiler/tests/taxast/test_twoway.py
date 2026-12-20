import hashlib
import json
import os

import pytest

from compiler.frontends.taxast import exporter, handoff, ids, importer
from compiler.frontends.taxast.profile import LISTING_FIELDS

FIXTURE_DIR = "/data/lint/ast-store/_fixtures/p7"


def built_tree():
    """A small tree as our own builder makes it: core rows over one text."""
    text = "Tax Act\n\u00a7 1\nScope\n(1) Income is taxed.\n(1) Also this.\n".encode()
    th = hashlib.sha256(text).hexdigest()

    def seg(s):
        a = text.index(s.encode()); return [(th, a, a + len(s.encode()), "own")]
    tk = "t:demo"
    rows = [{"node_key": "n:r", "parent_key": None, "ord": 1, "kind": "instrument", "label_raw": "TA", "segments": []},
            {"node_key": "n:1", "parent_key": "n:r", "ord": 1, "kind": "provision", "label_raw": "\u00a7 1", "segments": seg("\u00a7 1")},
            {"node_key": "n:1h", "parent_key": "n:1", "ord": 1, "kind": "heading", "label_raw": "", "segments": seg("Scope")},
            {"node_key": "n:11", "parent_key": "n:1", "ord": 2, "kind": "paragraph", "label_raw": "(1)", "segments": seg("(1) Income is taxed.")},
            {"node_key": "n:12", "parent_key": "n:1", "ord": 3, "kind": "paragraph", "label_raw": "(1)", "segments": seg("(1) Also this."),
             "state_printed": "repealed_marker"}]
    return tk, rows, {th: text}


def test_core_to_taxast_readable():
    tk, rows, texts = built_tree()
    doc = exporter.export_built(rows, texts, "XX", "TA", lang="en")
    ns = doc["nodes"]
    assert [n["id"] for n in ns] == ["XX/TA/\u00a71", "XX/TA/\u00a71/1", "XX/TA/\u00a71/1~2"]
    assert [n["kind"] for n in ns] == ["section", "subsection", "subsection"]
    assert ns[0]["title"] == "Scope" and ns[2]["repealed"] is True
    raw = exporter.dumps(doc)
    # the tax effort's own rules: base fields in order, ids unique, parent first
    importer.integrity(json.loads(raw))
    # and back into core through the import path, lossless
    r = importer.import_tree(raw, "xx/ta.json", "built", None)
    again = exporter.dumps(exporter.export_imported(json.loads(json.dumps(r["nodes"], ensure_ascii=False)), None))
    assert again == raw
    kinds = [n["kind"] for n in r["nodes"] if n["kind"] != "heading"][1:]
    assert kinds == ["provision", "paragraph", "paragraph"]


def test_listing_contract(tmp_path):
    ls = [handoff.line("XX/TA", "en", "2026-01-01", "t:b", "built", "ast-store/g1/built/xx/ta"),
          handoff.line("XX/TA", "en", "2026-01-01", "t:i", "imported", "ast-store/g1/imported/tax/xx/ta.json")]
    p = tmp_path / "ast_trees.jsonl"
    handoff.write(str(p), ls)
    back = handoff.read(str(p))
    assert [l["origin"] for l in back] == ["imported", "built"]
    assert all(list(l) == LISTING_FIELDS for l in back)
    with pytest.raises(handoff.ListingError):
        handoff.write("/data/lint/work/tax_handoff/ast_trees.jsonl", ls)
    with pytest.raises(handoff.ListingError):
        handoff.line("XX/TA", "en", None, "t:x", "guessed", "p")


@pytest.mark.skipif(not os.path.isdir(FIXTURE_DIR), reason="build store fixture folder not present")
def test_listing_fixture_in_store():
    back = handoff.read(os.path.join(FIXTURE_DIR, "ast_trees.jsonl"))
    assert back and all(l["origin"] in ("imported", "built") for l in back)
    assert [l["origin"] for l in back if l["act_address"] == back[0]["act_address"]][0] == "imported"


def test_built_own_text_excludes_children():
    """A parent segment that covers its children keeps only its own words (FORMAT.md)."""
    text = "Reg 3\nTitle\nIn this regulation (a) first; and (b) second. End words.".encode()
    th = hashlib.sha256(text).hexdigest()

    def rng(s):
        a = text.index(s.encode()); return [th, a, a + len(s.encode()), None]
    rows = [{"node_key": "n:r", "parent_key": None, "ord": 1, "kind": "instrument", "segments": []},
            {"node_key": "n:p", "parent_key": "n:r", "ord": 1, "kind": "provision", "label_raw": "3",
             "segments": [[th, 0, len(text), None]]},
            {"node_key": "n:h", "parent_key": "n:p", "ord": 1, "kind": "heading", "segments": [rng("Title")]},
            {"node_key": "n:a", "parent_key": "n:p", "ord": 2, "kind": "point", "label_raw": "(a)",
             "segments": [rng("(a) first; and")]},
            {"node_key": "n:b", "parent_key": "n:p", "ord": 3, "kind": "point", "label_raw": "(b)",
             "segments": [rng("(b) second.")]}]
    doc = exporter.export_built(rows, {th: text}, "XX", "R", lang="en")
    ns = doc["nodes"]
    assert ns[0]["text"] == "Reg 3 In this regulation End words."
    assert ns[0]["title"] == "Title"
    assert [n["text"] for n in ns[1:]] == ["(a) first; and", "(b) second."]
    assert ns[0]["text_sha1"] == importer.sha1_rule(ns[0]["text"])
    importer.integrity(json.loads(exporter.dumps(doc)))


@pytest.mark.parametrize("args,want", [
    (("provision", "\u00a7 1"), "\u00a71"),
    (("paragraph", "(1)"), "1"),
    (("paragraph", "1."), "1"),
    (("point", "(a)"), "a"),
    (("point", "(ii)"), "ii"),
    (("provision", "Article 1"), "art.1"),
    (("provision", "Article 12a"), "art.12a"),
    (("provision", "12A", "text", 1, "uk"), "s12A"),
    (("provision", "5", "text", 1, "eu"), "art.5"),
    (("provision", "5", "text", 1, None), "5"),
    (("annex", "SCHEDULE 2"), "sch2"),
    (("annex", "Schedule 1A"), "sch1A"),
    (("division", "PART 1"), "pt1"),
    (("division", "CHAPTER I"), "chI"),
    (("division", "1.2.3."), "1.2.3"),
    (("subparagraph", "", "counted", 4), "4"),
    (("subparagraph", None, None, 2), "2"),
])
def test_id_part_format(args, want):
    """Path parts follow FORMAT.md "Provision ids": art. for Article, s for UK sections,
    sch for schedules, no brackets or trailing full stop, counted labels by ordinal."""
    assert exporter.id_part(*args) == want
