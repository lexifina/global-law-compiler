"""Index reconciliation on grounded whole-line spans (synthetic; no counts used)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from compiler.frontends.landact import reconcile_index as ri  # noqa: E402
from compiler.frontends.landact.adapter import as_text  # noqa: E402

SRC = "Titel\r\n\r\nDe raad besluit:\r\n\r\nArtikel 1\r\nTekst één.\r\n\r\nArtikel 2\r\nTekst.\r\n\r\nBijlage 1\r\nLijst.\r\n".encode()


def spans(text, *pieces):
    """as-received byte spans of the given substrings, as tree segments."""
    out = []
    for p in pieces:
        s = text.index(p.encode())
        out.append((s, s + len(p.encode())))
    return out


def node(key, kind, s, e):
    return dict(node_key=key, kind=kind, segments=[["t", s, e, None]])


def rows():
    return [dict(prov_id="a#pre", path=["pre"], line_start=1, line_end=4),
            dict(prov_id="a#1", path=["art:1"], line_start=5, line_end=7),
            dict(prov_id="a#2", path=["art:2"], line_start=8, line_end=10),
            dict(prov_id="a#b1", path=["ann:1"], line_start=11, line_end=13)]


def test_all_kinds_match_through_crlf_and_blank_lines():
    T = as_text(SRC)
    (p, a1, a2, b1) = spans(T, "Titel\n\nDe raad besluit:", "Artikel 1\nTekst één.", "Artikel 2\nTekst.",
                            "Bijlage 1\nLijst.")
    nodes = [node("n0", "instrument", 0, len(T)), node("np", "preamble", *p), node("n1", "provision", *a1),
             node("n2", "provision", *a2), node("nb", "annex", *b1)]
    ia, na, notes = ri.file_anchors(SRC, T, rows(), nodes, "u/a.md@x")
    c = ri.reconcile(ia, na, "u/a.md@x")
    assert (len(c.matched), len(c.nonbody), c.missing, c.extra, c.ambiguous) == (2, 2, (), (), ())
    m = {x.label: (x.start, x.stop) for x, _ in c.matched}
    assert SRC[m["a#1"][0]:m["a#1"][1]] == "Artikel 1\r\nTekst één.".encode()   # original bytes, CR LF kept


def test_merged_node_is_one_extra_and_two_missing_never_offset():
    T = as_text(SRC)
    (a12,) = spans(T, "Artikel 1\nTekst één.\n\nArtikel 2\nTekst.")
    c = ri.reconcile(*ri.file_anchors(SRC, T, rows()[1:3], [node("n", "provision", *a12)], "s")[:2], "s")
    assert (len(c.matched), len(c.missing), len(c.extra)) == (0, 2, 1)
    assert c.raw_rows == 2 and c.provisions == 1


def test_kind_disagreement_is_not_a_match():
    T = as_text(SRC)
    (b1,) = spans(T, "Bijlage 1\nLijst.")
    c = ri.reconcile(*ri.file_anchors(SRC, T, rows()[3:], [node("n", "provision", *b1)], "s")[:2], "s")
    assert [a.kind for a in c.missing] == ["annex"] and [a.kind for a in c.extra] == ["provision"]


def test_unavailable_readings_raise():
    for bad in ("Artikel 1\u2028Tekst\n".encode(), b"\xff\xfe", "Artikel 1\x1cX\n".encode()):
        try:
            ri.file_anchors(bad, bad, [], [], "s")
        except ValueError:
            continue
        raise AssertionError("expected unavailable for %r" % bad)
    T = as_text(SRC)
    for r in (dict(prov_id="x", path=["art:1"], line_start=None, line_end=3),
              dict(prov_id="x", path=["art:1"], line_start=5, line_end=99)):
        try:
            ri.file_anchors(SRC, T, [r], [], "s")
        except ValueError:
            continue
        raise AssertionError("expected unavailable for %r" % r)


def test_cont_rows_are_reported_not_compared_and_unit_separator_kept():
    T = as_text(SRC)
    ia, na, notes = ri.file_anchors(SRC, T, [dict(prov_id="c", path=["art:1", "cont"], line_start=5,
                                                     line_end=6)], [], "s")
    assert ia == [] and notes["index_cont_rows_not_compared"] == 1
    s = "Artikel 1\nA\x1fB\n".encode()          # U+001F: the engine does not split on it, nor does the tree
    ia, na, _ = ri.file_anchors(s, s, [dict(prov_id="r", path=["art:1"], line_start=1, line_end=2)],
                                [node("n", "provision", 0, len(s) - 1)], "s")
    assert ri.reconcile(ia, na, "s").matched


def test_boundary_pairs_are_diagnostic_never_matched():
    T = as_text(SRC)
    a2 = spans(SRC, "Artikel 2\r\nTekst.\r\n\r\nBijlage 1\r\nLijst.")[0]
    nodes = [node("n2", "provision", *a2)]
    c = ri.reconcile(*ri.file_anchors(SRC, T, rows()[2:3], nodes, "s")[:2], "s")
    assert not c.matched and len(c.missing) == 1 and len(c.extra) == 1
    d = ri.boundary_pairs(c)
    assert [x[0] for x in d] == ["diag_same_start_stop_later"]
    assert d[0][1].label == "a#2" and d[0][2].label == "n2"


def test_explanation_nodes_are_counted_never_compared():
    T = as_text(SRC)
    (a2,) = spans(T, "Artikel 2\nTekst.")
    n = dict(node("n", "provision", *a2), ext={"path": ["expl", "art:2"]})
    ia, na, notes = ri.file_anchors(SRC, T, rows()[2:3], [n], "s")
    assert na == [] and notes["explanation_nodes_not_compared"] == 1
    c = ri.reconcile(ia, na, "s")
    assert (len(c.matched), len(c.missing), len(c.extra)) == (0, 1, 0)


def test_provision_in_pieces_compares_its_hull_and_split_blobs_are_counted():
    T = as_text(SRC)
    (lab, body) = spans(T, "Artikel 1", "Tekst één.")
    n = dict(node_key="n1", kind="provision", segments=[["t", lab[0], lab[1], "lead_in"], ["t", body[0], body[1], "closing"]])
    ia, na, notes = ri.file_anchors(SRC, T, rows()[1:2], [n], "s")
    c = ri.reconcile(ia, na, "s")
    assert (len(c.matched), c.missing, c.extra) == (1, (), ())
    m = {x.label: (x.start, x.stop) for x, _ in c.matched}
    assert SRC[m["a#1"][0]:m["a#1"][1]] == "Artikel 1\r\nTekst één.".encode()
    split = dict(node_key="n2", kind="provision", segments=[["t", lab[0], lab[1], None], ["u", body[0], body[1], None]])
    ia, na, notes = ri.file_anchors(SRC, T, rows()[1:2], [split], "s")
    assert notes["nodes_without_one_span"] == 1 and not na
