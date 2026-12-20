"""FLAG-20118 (titles need proof before quality ok) and FLAG-20119 (text-side cells are literal)."""
import hashlib
import json

import pytest

from compiler.frontends.taxast import exporter, importer, spans


def _doc(title, raw, text=None):
    text = raw.decode() if text is None else text
    n = dict(id="A", kind="section", parent=None, num="1", title=title, text=text,
             text_sha1=importer.sha1_rule(text), span=dict(start=0, end=len(raw)),
             repealed=False, in_force_from=None, amended_by=[], refs=[])
    return dict(format="taxast/1", cc="ZZ", act="A",
                source=dict(file="s", sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)),
                nodes=[n])


def _imp(doc, raw):
    b = exporter.dumps(doc)
    return b, importer.import_tree(b, "zz/a.json", "v", raw)


@pytest.mark.parametrize("title,gap", [("Not printed here", "title_unproved"),
                                       ("Invalid \ufffd", "suspect_decoding")])
def test_unproved_title_withheld(title, gap):
    # B1.7 (FLAG-20224): no heading row without a proved place; the field stays on the node
    raw = b"Art 1"
    b, out = _imp(_doc(title, raw), raw)
    assert not [r for r in out["nodes"] if r["kind"] == "heading"]
    tax = out["nodes"][1]["ext"]["tax"]
    assert tax["title"] == title and tax["title_gap"] == gap  # kept as received
    assert exporter.dumps(exporter.export_imported(out["nodes"], raw)) == b


def test_proved_title_has_segment_and_roundtrips():
    raw = "1 Scope é\nThe act applies.".encode()
    doc = _doc("Scope é", raw)
    b, out = _imp(doc, raw)
    h, = [r for r in out["nodes"] if r["kind"] == "heading"]
    assert h["quality"] == "ok"
    (_, a, e, role), = h["segments"]
    assert raw[a:e].decode() == "Scope é" and role == "evidence"
    assert exporter.dumps(exporter.export_imported(out["nodes"], raw)) == b


def test_title_word_inside_longer_word_not_proved():
    raw = b"1 Scoped text"
    _, out = _imp(_doc("Scope", raw), raw)
    assert not [r for r in out["nodes"] if r["kind"] == "heading"]
    assert out["nodes"][1]["ext"]["tax"]["title_gap"] == "title_unproved"


def test_gap_file_instrument_withheld():
    raw = b"Art 1"
    doc = _doc(None, raw)
    rows = importer.import_tree(json.dumps(doc).encode(), "zz/a.json", "v", None)["nodes"]
    assert rows[0]["kind"] == "instrument" and rows[0]["quality"] != "ok"
    assert all(r["quality"] != "ok" for r in rows)


@pytest.mark.parametrize("text", ["a | <5%> | b", "a | <x and y> | b", "a | <rate> | b"])
def test_cell_text_literal(text):
    assert spans.check(text, "a b") not in spans.EXACT
    assert spans.check(text, "a b") not in ("A7",)


def test_cell_markup_in_span_only():
    assert spans.check("a | b", "<td>a</td><td>b</td>") == "T7"
    assert spans.check("a | <rate> | b", "<td>a</td><td>&lt;rate&gt;</td><td>b</td>") == "T7"
