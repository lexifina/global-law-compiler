"""P8 UN treaty PDF front end: page map, decode, heading and shallow-tree behaviour on synthetic text layers.
No PDF tool is needed: extract.split() takes the bytes pdftotext would write."""
import hashlib

import pytest

from glcv import keys
from glcv.bundle import Bundle
from glcv import checks
from compiler.frontends.un_pdf import adapter
from compiler.frontends.un_pdf import extract as X
from compiler.frontends.un_pdf.run import finish

BODY = "The Parties agree that the provisions of this instrument apply to all of their territories.\n"


def page(*lines):
    return ("\n".join(lines) + "\n").encode()


def test_separator_bytes_and_contiguous_map():
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    ex = X.split(raw)
    assert ex["stream_pages"] == 2 and ex["blank"] == []
    assert b"\f" not in ex["text"]
    pm = ex["page_map"]
    assert [p for p, _, _ in pm] == [1, 2]
    assert pm[0][1] == 0 and pm[0][2] == pm[1][1] and pm[-1][2] == len(ex["text"])
    assert ex["raw_sha256"] == hashlib.sha256(raw).hexdigest()
    assert ex["text_sha256"] == hashlib.sha256(ex["text"]).hexdigest()


def test_empty_final_page_counted_by_pdfinfo():
    raw = page("ARTICLE 1", BODY) + b"\f"
    ex = X.split(raw, pages=2)          # pdfinfo counts a second page the stream does not carry
    assert ex["pages"] == 2 and ex["blank"] == [2]
    assert [p for p, _, _ in ex["page_map"]] == [1]


def test_blank_middle_page_listed_not_mapped():
    raw = page("ARTICLE 1", BODY) + b"\f" + b"   \n\n" + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    ex = X.split(raw)
    assert ex["blank"] == [2]
    pm = ex["page_map"]
    assert [p for p, _, _ in pm] == [1, 3]
    assert pm[0][2] == pm[1][1]


def test_multibyte_at_page_cut_kept_whole():
    raw = page("ARTÍCULO 1", "Los Estados Partes convienen en la aplicación é") + b"\f" + \
        page("État partie à l'accord", BODY) + b"\f"
    ex = X.split(raw)
    assert ex["replaced"] == 0
    for _, a, z in ex["page_map"]:
        ex["text"][a:z].decode("utf-8")   # every page slice decodes on its own


def test_decode_error_counted_not_lossless():
    raw = page("ARTICLE 1", BODY) + b"\xff\xfe broken\n" + b"\f"
    ex = X.split(raw)
    assert ex["replaced"] > 0                     # replacement is recorded, never silent
    assert ex["text_sha256"] != hashlib.sha256(raw.replace(b"\f", b"")).hexdigest()


def _build(texts, instant=True, held=None):
    """texts: list of (id, path, raw) -> (bundle, stats). instant=False gives a day-only receipt; held
    replaces the retrieval fields of the source record."""
    out, stats = {}, []
    for i, path, raw, data in texts:
        rec = {"id": i, "path": path, "identifiers": {"registered_on": "1960-01-01"},
               "document_source": {"url": "https://example.invalid/" + i, "retrieved_date_utc": "2026-12-01",
                                   "retrieved_at_utc": "2026-12-01T09:00:00Z"}}
        if not instant:
            del rec["document_source"]["retrieved_at_utc"]
        if held is not None:
            rec["document_source"] = {"url": "https://example.invalid/" + i, **held}
        tid, st = adapter.emit(out, rec, data, keys, "run-test", ex=X.split(raw))
        st["tree_id"] = tid
        stats.append(st)
    blobs = out.pop("_blobs", {})
    return finish(Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": "run-test",
                                   "inventory": [s["source_sha256"] for s in out.get("source", [])]},
                         tables=out, blobs=blobs)), stats


def _nodes(b, tid=None):
    return [n for n in b.rows("node") if tid is None or n["tree_id"] == tid]


def _checks_ok(b):
    res, _ = checks.run_all(b)
    bad = [r["check"] for r in res if not r["ok"]]
    assert bad == [], bad


def test_heading_spanning_two_pages():
    raw = page("ARTICLE 1", BODY) + b"\f" + page(BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, st = _build([("t1", "a/t1.pdf", raw, b"%PDF-t1")])
    prov = [n for n in _nodes(b) if n["kind"] == "provision"]
    assert [n["label_raw"] for n in prov] == ["ARTICLE 1", "ARTICLE 2"]
    assert prov[0]["ext"]["page"] == [1, 2] and prov[1]["ext"]["page"] == [3, 3]
    assert st[0]["provisions"] == 2 and not st[0].get("shallow")
    _checks_ok(b)


def test_roman_labels_whole():
    for word in ("ARTICLE", "ARTÍCULO", "ARTIGO", "Article"):
        labels = [word + " " + x for x in ("I", "II", "III", "IV", "V")]
        text = "\n".join("    " + lab + "\nÉtat et droit." for lab in labels).encode()
        rows = adapter.headings(text, lambda _: False)
        assert [lab for _, lab, _, _ in rows] == labels
        assert all(text[s:].startswith(lab.encode()) for s, lab, _, _ in rows)


def test_every_node_has_page_pointer():
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, _ = _build([("t2", "a/t2.pdf", raw, b"%PDF-t2")])
    for n in _nodes(b):
        p = n["ext"]["page"]
        assert p[0] is not None and 1 <= p[0] <= p[1] <= 2


def test_shallow_tree_without_headings():
    raw = page("Exchange of letters constituting an agreement", BODY) + b"\f" + \
        page("No. 1234", "Volume 500, I-1234") + b"\f" + page("Letter two", BODY) + b"\f"
    b, st = _build([("t3", "a/t3.pdf", raw, b"%PDF-t3")])
    t = b.rows("tree")[0]
    assert t["ext"]["shallow"] is True and st[0]["shallow"] is True
    kids = [n for n in _nodes(b) if n["parent_key"] is not None]
    assert [n["kind"] for n in kids] == ["paragraph", "furniture", "paragraph"]
    assert [n["ext"]["page"] for n in kids] == [[1, 1], [2, 2], [3, 3]]
    assert kids[1]["quality"] == "unread"
    assert any(r.get("reason") == "no_text_layer" and r.get("ext", {}).get("pages") == [2]
               for r in b.rows("notread"))
    assert st[0]["provisions"] == 0 and st[0]["unread_pages"] == 1
    _checks_ok(b)


def test_two_paths_same_bytes_either_order():
    raw = page("ARTICLE 1", BODY) + b"\f"
    data = b"%PDF-same"
    one = [("t4", "a/x.pdf", raw, data), ("t4", "b/x.pdf", raw, data)]
    b1, s1 = _build(one)
    b2, s2 = _build(list(reversed(one)))
    for b in (b1, b2):
        assert len(b.rows("source")) == 1
        assert len({r["acquisition_id"] for r in b.rows("acquisition")}) == 2
    assert {s["tree_id"] for s in s1} == {s["tree_id"] for s in s2}
    assert len({s["tree_id"] for s in s1}) == 1
    assert sorted(r["acquisition_id"] for r in b1.rows("acquisition")) == \
        sorted(r["acquisition_id"] for r in b2.rows("acquisition"))


def test_textless_page_inside_article_run():
    raw = page("ARTICLE 1", BODY) + b"\f" + page("[ 12 ]") + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, st = _build([("t5", "a/t5.pdf", raw, b"%PDF-t5")])
    assert st[0]["unread_pages"] == 1
    fur = [n for n in _nodes(b) if n["kind"] == "furniture"]
    assert len(fur) == 1 and fur[0]["ext"]["pages"] == [2]


def test_shallow_page_with_lone_heading_marked():
    # a lone annex heading forms no article run: the tree is shallow, and the page that holds the heading
    # line is marked parse_partial (heading_lines_inside), the page without one stays print_derived
    raw = page("Exchange of notes constituting an agreement", BODY) + b"\f" + \
        page("ANNEX", "Article IV", "JURISDICTION", BODY) + b"\f"
    b, st = _build([("t9", "a/t9.pdf", raw, b"%PDF-t9")])
    assert b.rows("tree")[0]["ext"]["shallow"] is True
    kids = [n for n in _nodes(b) if n["parent_key"] is not None]
    assert [n["kind"] for n in kids] == ["paragraph", "paragraph"]
    assert [n["quality"] for n in kids] == ["print_derived", "parse_partial"]
    assert kids[1]["ext"]["heading_lines_inside"] == 1
    assert st[0]["provisions"] == 0 and st[0].get("partial") == 1
    _checks_ok(b)


def test_day_only_receipt_is_a_day():
    """Where the corpus holds only the day of retrieval, the row states that day and its precision; no
    time is made from it, and every check passes."""
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, _ = _build([("t9", "a/t9.pdf", raw, b"%PDF-t9")], instant=False)
    a = b.rows("acquisition")[0]
    assert (a["retrieved_on"], a["retrieved_precision"]) == ("2026-12-01", "day") and "retrieved_at" not in a
    res, _ = checks.run_all(b)
    assert not sorted({r["check"] for r in res if not r["ok"]})


NO_DAY = [{}, {"retrieved_date_utc": ""}, {"retrieved_date_utc": "2026-12"}, {"retrieved_date_utc": "2026-02-30"},
          {"retrieved_date_utc": "14 December 2026"}, {"retrieved_date_utc": "2026-12-14T00:00"},
          {"retrieved_date_utc": "2026-12-14", "retrieved_at_utc": "2026-12-14T10:00"}]


@pytest.mark.parametrize("held", NO_DAY)
def test_missing_or_malformed_day_still_fails_c01(held):
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, _ = _build([("t9", "a/t9.pdf", raw, b"%PDF-t9")], held=held)
    a = b.rows("acquisition")[0]
    assert not {"retrieved_on", "retrieved_precision", "retrieved_at"} & set(a)
    res, _ = checks.run_all(b)
    assert sorted({r["check"] for r in res if not r["ok"]}) == ["C01_acquisition"]


DAY = {"retrieved_on": "2026-12-14", "retrieved_precision": "day"}


@pytest.mark.parametrize("change", [
    {"holding": "/data/lint/intl/corpora/other"}, {"retrieved_precision": None}, {"retrieved_precision": "month"},
    {"retrieved_on": None}, {"retrieved_on": "2026-02-30"}, {"retrieved_on": "2026-12-14T00:00:00Z"},
    {"retrieved_on": "\u0662026-12-14"}, {"retrieved_at": "2026-12-14T00:00:00Z"}, {"retrieved_at": "2026-12-14"}])
def test_day_rule_is_narrow(change):
    """The day is accepted for the UN treaty holding only, as a real day marked as a day, and never beside a time."""
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, _ = _build([("t9", "a/t9.pdf", raw, b"%PDF-t9")], instant=False)
    c01 = lambda: next(r for r in checks.run_all(b)[0] if r["check"] == "C01_acquisition")
    a = b.rows("acquisition")[0]
    assert {k: a[k] for k in DAY} == DAY | {"retrieved_on": "2026-12-01"} and c01()["ok"]
    a.update(change)
    assert not c01()["ok"]


def test_refetch_time_states_its_basis():
    raw = page("ARTICLE 1", BODY) + b"\f" + page("ARTICLE 2", BODY) + b"\f"
    b, _ = _build([("t9", "a/t9.pdf", raw, b"%PDF-t9")],
                  held={"retrieved_at_utc": "2026-12-26T21:02:00Z", "retrieval_basis": "re-fetch"})
    a = b.rows("acquisition")[0]
    assert a["retrieved_at"] == "2026-12-26T21:02:00Z" and a["ext"]["retrieval_basis"] == "re-fetch"
    assert "retrieved_on" not in a and all(r["ok"] for r in checks.run_all(b)[0])
