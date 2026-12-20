"""B1.7 (verify5, a6acc17): a span edge inside CR LF, a title in a script without word
spaces, and a title with no place in the source (no heading row; the field is kept)."""
import hashlib
import json
import unicodedata

import pytest

from compiler.frontends.taxast import exporter, importer, spans
from compiler.frontends.taxast.align import Alignment


def norm(b):
    s = b.decode().replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode()


def _doc(title, raw, text, span=None):
    n = dict(id="A", kind="section", parent=None, num="1", title=title, text=text,
             text_sha1=importer.sha1_rule(text), span=span or dict(start=0, end=len(raw)),
             repealed=False, in_force_from=None, amended_by=[], refs=[])
    return dict(format="taxast/1", cc="ZZ", act="A",
                source=dict(file="s", sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)),
                nodes=[n])


def _imp(doc, raw):
    b = exporter.dumps(doc)
    out = importer.import_tree(b, "zz/a.json", "v", raw)
    stored = [json.loads(json.dumps(r, ensure_ascii=False)) for r in out["nodes"]]
    assert exporter.dumps(exporter.export_imported(stored, raw)) == b  # nothing lost
    return out


def test_span_end_inside_crlf_is_the_normalised_prefix_length():
    raw = b"x\r\n(1) a\r\nb\r\n"
    a = Alignment(raw)
    r = raw.index(b"a") + 2  # between the CR and the LF after "(1) a"
    assert a.map_line_end(r, end=True) == len(norm(raw[:r]))
    assert a.map_line_end(2, end=True) == 2 and a.map_line_end(2) == 1
    left = raw.index(b"(1)")
    doc = _doc(None, raw, "(1) a", dict(start=left, end=r))
    out = _imp(doc, raw)
    n = out["nodes"][1]
    (h, b, e, _), = n["segments"]
    assert (b, e) == (len(norm(raw[:left])), len(norm(raw[:r])))
    assert a.text[b:e] == norm(raw[left:r])
    assert n["ext"]["tax"]["span_edge"] == "inside_crlf" and n["quality"] == "ok"


def test_span_start_inside_crlf_keeps_its_line_feed():
    raw = b"x\r\n(1) a\r\n"
    a = Alignment(raw)
    out = _imp(_doc(None, raw, "(1) a", dict(start=2, end=len(raw))), raw)
    (h, b, e, _), = out["nodes"][1]["segments"]
    assert a.text[b:e] == norm(raw[2:])


def test_title_in_a_script_without_word_spaces_is_anchored():
    title = "第二項の規定に該当する場合"
    raw = ("第四百八十四条" + title + "\nColumn\n同項に規定する").encode()
    out = _imp(_doc(title, raw, "同項に規定する"), raw)
    h, = [r for r in out["nodes"] if r["kind"] == "heading"]
    (_, b, e, role), = h["segments"]
    assert role == "evidence" and h["quality"] == "ok"
    assert norm(raw)[b:e].decode() == title


@pytest.mark.parametrize("title,span", [("1", "Art 10 x"), ("Scope", "Art 1 Scopes x"),
                                        ("ab", "Art 1 cab x")])
def test_spaced_scripts_keep_the_token_boundary(title, span):
    assert spans.find_title(title, span) == -1
    out = _imp(_doc(title, span.encode(), "x"), span.encode())
    assert not [r for r in out["nodes"] if r["kind"] == "heading"]


@pytest.mark.parametrize("title,gap", [("", "title_empty"), ("  ", "title_empty"),
                                       ("Not printed here", "title_unproved"),
                                       ("Invalid \ufffd", "suspect_decoding")])
def test_title_without_evidence_gives_no_heading_row(title, gap):
    raw = b"# Sch. 1B para. 9\n\n.........\nInvalid \xef\xbf\xbd\n"
    out = _imp(_doc(title, raw, ""), raw)
    assert [r["kind"] for r in out["nodes"]] == ["instrument", "provision"]
    tax = out["nodes"][1]["ext"]["tax"]
    assert tax["title"] == title and tax["title_gap"] == gap


def test_every_heading_row_holds_its_title_verbatim(tree):
    raw, src = tree
    out = importer.import_tree(raw, "xx/t.json", "S", src)
    text = norm(src)
    heads = [r for r in out["nodes"] if r["kind"] == "heading"]
    assert heads
    for r in heads:
        (_, b, e, role), = r["segments"]
        assert role == "evidence" and text[b:e].decode() == r["ext"]["tax"]["title"]


def test_two_title_carriers_are_refused(tree):
    raw, src = tree
    out = importer.import_tree(raw, "xx/t.json", "S", src)
    rows = [json.loads(json.dumps(r, ensure_ascii=False)) for r in out["nodes"]]
    h = next(r for r in rows if r["kind"] == "heading")
    par = next(r for r in rows if r["node_key"] == h["parent_key"])
    par["ext"]["tax"]["title"] = "x"
    with pytest.raises(exporter.ExportError):
        exporter.export_imported(rows, src)


# --- empty payloads: a node with no words of its own, proved against its span


def _node(i, num, title, text, a, b, parent=None):
    return dict(id=i, kind="section", parent=parent, num=num, title=title, text=text,
                text_sha1=importer.sha1_rule(text), span=dict(start=a, end=b),
                repealed=False, in_force_from=None, amended_by=[], refs=[])


def _docn(raw, nodes):
    return dict(format="taxast/1", cc="ZZ", act="A",
                source=dict(file="s", sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)),
                nodes=nodes)


def test_empty_payload_with_only_its_label_and_title_left_is_proved():
    raw = b"# 845B Qualifying new residents\n\n(1) one\n\n(2) two\n"
    k1, k2 = raw.index(b"(1)"), raw.index(b"(2)")
    doc = _docn(raw, [_node("P", "845B", "Qualifying new residents", "", 0, len(raw)),
                      _node("P/1", "1", None, "(1) one", k1, k1 + 7, "P"),
                      _node("P/2", "2", None, "(2) two", k2, k2 + 7, "P")])
    out = _imp(doc, raw)
    p = out["nodes"][1]
    assert p["ext"]["tax"]["empty"] == "label_words" and p["quality"] == "ok"
    assert out["tree"]["counters"]["eligible"] is True and out["checks"]["P"] == "empty"
    pieces = spans.own_pieces(raw, doc["nodes"][0]["span"], [n["span"] for n in doc["nodes"][1:]])
    assert spans.empty_rest(pieces, ["845B", "Qualifying new residents"], "plain") == []
    assert spans.empty_rest(pieces, [], "plain") == ["845", "B", "Qualifying", "new", "residents"]


@pytest.mark.parametrize("raw,num,kind", [
    (b"# Sch. 9ZE para. 22\n\n................\n", "Sch.9ZE para.22", "label_words"),
    (b"\n.................\n", None, "no_words")])
def test_empty_leaf_is_proved(raw, num, kind):
    out = _imp(_docn(raw, [_node("L", num, "", "", 0, len(raw))]), raw)
    assert out["nodes"][1]["ext"]["tax"]["empty"] == kind
    assert out["tree"]["counters"]["eligible"] is True


def test_empty_payload_whose_span_holds_other_words_is_a_span_fault():
    raw = b"# 5 Title\n\nThese words are in no node\n\n(1) one\n"
    k1 = raw.index(b"(1)")
    doc = _docn(raw, [_node("P", "5", "Title", "", 0, len(raw)),
                      _node("P/1", "1", None, "(1) one", k1, k1 + 7, "P")])
    out = _imp(doc, raw)
    p = out["nodes"][1]
    assert "empty" not in p["ext"]["tax"] and p["quality"] == "parse_partial"
    assert p["ext"]["tax"]["gap"] == "span_empty_words"
    assert ("P", "span_empty_words") in out["faults"]
    assert out["tree"]["counters"]["span"] == 1 and out["tree"]["counters"]["eligible"] is False
    assert out["checks"]["P"] == "empty_words"


def test_empty_rest_reads_markup_through_its_projection():
    raw = b'<art id="These"><num>5</num><p>one</p></art>'
    k = raw.index(b"<p>")
    pieces = spans.own_pieces(raw, dict(start=0, end=len(raw)), [dict(start=k, end=k + 10)])
    assert spans.empty_rest(pieces, ["5"], "markup") == []
    assert spans.empty_rest(pieces, ["5"], "plain") != []


def test_empty_rest_label_markup_inside_cdata():
    # Estonian layout: the number stands twice (paragrahvNr and kuvatavNr), the second
    # inside CDATA with literal <sup> markup; num as received is "5.1".
    raw = (b'<paragrahv><paragrahvNr ylaIndeks="1">5</paragrahvNr><kuvatavNr>'
           b'<![CDATA[\xc2\xa7 5<sup>1</sup>. ]]></kuvatavNr><sisu>x</sisu></paragrahv>')
    k = raw.index(b"<sisu>")
    e = raw.index(b"</paragrahv>")
    pieces = spans.own_pieces(raw, dict(start=0, end=len(raw)), [dict(start=k, end=e)])
    assert spans.empty_rest(pieces, ["5.1", None], "markup") == []
    # a word that is not the label is still reported
    raw2 = raw.replace(b"<sisu>", b"kehtetu <sisu>")
    k2 = raw2.index(b"<sisu>")
    e2 = raw2.index(b"</paragrahv>")
    p2 = spans.own_pieces(raw2, dict(start=0, end=len(raw2)), [dict(start=k2, end=e2)])
    assert spans.empty_rest(p2, ["5.1", None], "markup") == ["kehtetu"]


def test_empty_rest_number_split_at_letter_digit():
    lab = ["Sch.43Pt1 para.1", None]
    assert spans.empty_rest([b"# Sch. 43 Pt 1 para. 1"], lab, "plain") == []
    assert spans.empty_rest([b"# Sch. 43 Pt 1 para. 1 Amended"], lab, "plain") == ["Amended"]


def test_empty_rest_title_words_taken_once():
    # number tokens go wherever they stand; title words once per time they stand in the title
    assert spans.empty_rest([b"7 Rates 7 Rates"], ["7", "Rates"], "plain") == ["Rates"]


def test_empty_rest_number_split_at_case_change():
    # legislation.gov.uk schedule paths: "Sch.8PtIICh10" is printed "Sch. 8 Pt. II Ch. 10"
    assert spans.empty_rest([b"# Sch. 8 Pt. II Ch. 10 para. 2\n\n"], ["Sch.8PtIICh10 para.2", ""], "plain") == []
    assert spans.empty_rest([b"# Sch. 7A Pt. 2 Ch. 1 para. 1n1\n"], ["Sch.7APt2Ch1 para.1n1", ""], "plain") == []


def test_empty_rest_designator_of_own_kind_once():
    raw = (b'<peatykk id="ptk1"><peatykkNr>1</peatykkNr><kuvatavNr><![CDATA[1. peat\xc3\xbckk]]>'
           b'</kuvatavNr><peatykkPealkiri>\xc3\x9cLDS\xc3\x84TTED</peatykkPealkiri></peatykk>')
    lab = ["1", "\u00dcLDS\u00c4TTED"]
    assert spans.empty_rest([raw], lab, "markup", kind="chapter") == []
    assert spans.empty_rest([raw], lab, "markup") == ["peat\u00fckk"]
    assert spans.empty_rest([b"# SCHEDULE I2\n"], ["I2", None], "plain", kind="schedule") == []
    # a designator of another kind is not taken
    assert spans.empty_rest([b"# SCHEDULE I2\n"], ["I2", None], "plain", kind="chapter") == ["SCHEDULE"]
    # nor taken twice
    assert spans.empty_rest([b"SCHEDULE SCHEDULE I2"], ["I2", None], "plain", kind="schedule") == ["SCHEDULE"]
