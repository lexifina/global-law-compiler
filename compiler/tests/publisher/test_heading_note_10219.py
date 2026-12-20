"""FLAG-10219: an explicit publisher note inside a leaf (a USLM heading) is lifted out into an adjacent
editorial sibling in the same container, spans disjoint; the note call in the heading anchors to it."""
from compiler.tests.publisher.test_flags import _uslm_rows

HN = ('<heading>Scope<ref class="footnoteRef" idref="fn1">1</ref>'
      '<note type="footnote" id="fn1"><num>1</num> Editorial.</note></heading>')


def _nodes(out):
    return {n["node_key"]: n for n in out["node"]}


def _txt(out, n):
    th, a, b, _ = n["segments"][0]
    return out["_blobs"][th][a:b]


def test_heading_note_lifted_and_anchored():
    out, st = _uslm_rows(HN)
    assert not out.get("reference"), out.get("reference")
    an = out.get("anchor", [])
    assert len(an) == 1, st
    a = an[0]
    nodes = _nodes(out)
    note, host = nodes[a["note"]], nodes[a["host"]]
    assert note["kind"] == "editorial" and host["kind"] == "heading"
    assert note["parent_key"] == host["parent_key"]          # same container
    assert _txt(out, host) == b"Scope1"
    assert b"Editorial." in _txt(out, note)
    h, s, e = a["span"]
    assert out["_blobs"][h][s:e] == b"1"
    # disjoint spans among siblings
    sib = sorted((n["segments"][0][1], n["segments"][0][2]) for n in out["node"] if n["parent_key"] == host["parent_key"])
    assert all(x[1] <= y[0] for x, y in zip(sib, sib[1:])), sib


def test_heading_note_text_survives_once():
    out, st = _uslm_rows(HN)
    A = next(iter(b for k, b in out["_blobs"].items() if b.startswith(b"Rule") or b"Scope" in b and b"<" not in b))
    leaves = [n for n in out["node"] if n["kind"] in ("heading", "editorial")]
    covered = b"".join(_txt(out, n) for n in leaves)
    assert covered.count(b"Editorial.") == 1 and covered.count(b"Scope") == 2   # rule heading + content heading


def test_heading_words_after_note_kept():
    out, st = _uslm_rows('<heading>Scope<note type="footnote" id="fn1">Ed.</note> and purpose</heading>')
    hs = [_txt(out, n) for n in out["node"] if n["kind"] == "heading"]
    assert b"Scope" in hs and b"and purpose" in hs, hs


def test_missing_target_still_unresolved_by_kind():
    out, st = _uslm_rows('<heading>Scope<ref class="footnoteRef" idref="fnX">1</ref></heading>')
    assert not out.get("anchor") and not out.get("reference")
    assert st.get("anchor_unresolved") == 1 and st.get("anchor_unresolved_by") == {"heading": 1}, st


def test_href_in_heading_still_citation():
    out, st = _uslm_rows('<heading>Scope <ref href="/us/usc/t5/s552">5 U.S.C. 552</ref></heading>')
    assert len(out.get("reference", [])) == 1 and not out.get("anchor")


def test_heading_without_note_unchanged():
    out, st = _uslm_rows('<heading>Plain heading</heading>')
    hs = [n for n in out["node"] if n["kind"] == "heading"]
    assert any(_txt(out, n) == b"Plain heading" and not (n.get("ext") or {}).get("reason") for n in hs)


def test_note_called_inside_editorial_note_lifted():
    body = ('Text.<notes><note><p>Amended<ref class="footnoteRef" idref="fn9">9</ref>'
            '<note type="footnote" id="fn9">So in original.</note> later.</p></note></notes>')
    out, st = _uslm_rows(body)
    an = out.get("anchor", [])
    assert len(an) == 1 and not st.get("anchor_unresolved"), st
    nodes = _nodes(out)
    assert nodes[an[0]["note"]]["kind"] == "editorial" and an[0]["note"] != an[0]["host"]
    assert b"So in original." in _txt(out, nodes[an[0]["note"]])
    assert b"So in original." not in _txt(out, nodes[an[0]["host"]])


def test_uncalled_note_inside_editorial_stays():
    body = 'Text.<notes><note><p>Amended<note type="x" id="q">inner</note> later.</p></note></notes>'
    out, st = _uslm_rows(body)
    eds = [_txt(out, n) for n in out["node"] if n["kind"] == "editorial"]
    assert any(b"inner" in t and b"Amended" in t for t in eds), eds
