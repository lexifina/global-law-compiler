"""FLAG-30118: dispatch by expanded name; a foreign element keeps its bytes and gets no native role, nor do
its descendants; a sibling back in the native vocabulary is native again."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.publisher.adapter import scan, kind_of, Ctx, PROFILES, parse

U = b'xmlns="http://xml.house.gov/schemas/uslm/1.0"'


def _units(fmt, data):
    els, _ = scan(data)
    cx = Ctx(PROFILES[fmt], data, els)
    return [e.attrs.get("id") for e in els if kind_of(cx, e) == ("node", "provision")]


def test_uslm_default_scope():
    assert _units("uslm", b"<courtRules " + U + b'><courtRule id="a"/><courtRule xmlns="urn:other" id="b"/>'
                  b'<courtRule id="c"/></courtRules>') == ["a", "c"]


def test_gii_scope_and_descendants():
    c = b"<metadaten><enbez>1</enbez></metadaten></norm>"
    assert _units("gii", b'<dokumente><norm id="a">' + c + b'<norm xmlns="urn:other" id="b">' + c +
                  b'<norm id="c">' + c + b"</dokumente>") == ["a", "c"]


def test_prefix_and_reset():
    d = (b"<courtRules " + U + b' xmlns:o="urn:other"><o:courtRule id="b"><courtRule id="d"/></o:courtRule>'
         b'<courtRule id="a"/><x xmlns=""><courtRule id="e"/></x></courtRules>')
    assert _units("uslm", d) == ["a"]


def test_foreign_kept_as_unparsed_with_bytes():
    d = (b"<courtRules " + U + b'><courtRule><num>Rule 1.</num><content>Scope.</content></courtRule>'
         b'<courtRule xmlns="urn:other"><num>Rule 2.</num><content>Other.</content></courtRule></courtRules>')
    A, root, cx, texts, rng = parse(PROFILES["uslm"], d)
    kinds = []
    def walk(s):
        kinds.append((s.kind, s.reason))
        for c in s.children:
            walk(c)
    walk(root)
    assert [k for k, _ in kinds].count("provision") == 1
    assert any(k == "unparsed" and r and r.startswith("foreign namespace {urn:other}") for k, r in kinds)
    assert b"Rule 2." in A and b"Other." in A


def test_no_namespace_edition_and_xhtml():
    assert _units("uslm", b'<courtRules><courtRule id="a"/></courtRules>') == ["a"]
    els, _ = scan(b"<courtRules " + U + b'><table xmlns="http://www.w3.org/1999/xhtml"><tr><td>x</td></tr></table></courtRules>')
    cx = Ctx(PROFILES["uslm"], b"", els)
    assert cx.foreign == {}
