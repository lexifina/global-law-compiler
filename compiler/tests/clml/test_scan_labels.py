"""Scanner and label grammar of the CLML adapter (regressions FLAG-10102 and FLAG-10109)."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import pytest
from compiler.frontends.clml.scan import scan, el_text, ScanError
from compiler.frontends.clml.labels import canon, roundtrip_ok, unescape, split_range


def _idx(texts):
    d = {}
    for t in texts:
        d.setdefault(t[2], []).append(t)
    return d


@pytest.mark.parametrize("xml,want", [
    (b"<Text>before <Emphasis>not</Emphasis> after</Text>", "before not after"),
    (b"<P><Text>a <Strong>b <Emphasis>c</Emphasis> d</Strong> e</Text>f</P>", "a b c d ef"),
    (b"<Text>x &amp; <![CDATA[<y>]]> z</Text>", "x & <y> z"),
])
def test_mixed_content_in_byte_order(xml, want):
    els, texts = scan(xml)
    assert el_text(xml, els, _idx(texts), 0) == want


def test_inner_element_text_only():
    xml = b"<Text>a <Emphasis>b</Emphasis> c <Emphasis>d</Emphasis></Text>"
    els, texts = scan(xml)
    assert el_text(xml, els, _idx(texts), 1) == "b"
    assert el_text(xml, els, _idx(texts), 2) == "d"


@pytest.mark.parametrize("bad", [b"<a><b></a></b>", b"<a></a><b></b>", b"<a>", b"x<a></a>"])
def test_strict(bad):
    with pytest.raises(ScanError):
        scan(bad)


@pytest.mark.parametrize("raw,lab", [("Section 12A", "12a"), ("(3)", "3"), ("Schedule 2", "2"),
                                     ("(ii)", "ii"), ("1.", "1"), ("é", "%C3%A9"), ("a/b", "a%2Fb")])
def test_canon(raw, lab):
    assert canon(raw) == lab
    assert roundtrip_ok(raw, lab)


@pytest.mark.parametrize("s", ["a/b", "1-2", "é", "一", "§", "a%20", "12ZA"])
def test_escape_utf8_once(s):
    lab = canon(s)
    assert roundtrip_ok(s, lab)
    assert canon(unescape(lab)) == lab
    assert "%25" not in lab or "%" in s


def test_escape_octets():
    assert bytes.fromhex(canon("é").replace("%", "")) == "é".encode("utf-8")
    assert not roundtrip_ok("é", "%E9")


def test_range():
    assert split_range("1 to 3") == ("1", "3")
    assert split_range("2\u20134") == ("2", "4")
    assert split_range("12") == ("12", None)
