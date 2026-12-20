import unicodedata

import pytest

from compiler.frontends.taxast import spans
from compiler.frontends.taxast.align import Alignment, Unaligned


def test_identity_ascii():
    a = Alignment(b"abc\ndef")
    assert a.identity and a.text == b"abc\ndef" and a.map(4) == 4 and a.unmap(4) == 4


def test_crlf_and_nfc():
    raw = "x\r\nRe\u0301sume\u0301\r\ny".encode()
    a = Alignment(raw)
    assert a.text == unicodedata.normalize("NFC", "x\nRe\u0301sume\u0301\ny").encode()
    assert not a.identity
    y = raw.index(b"y")
    assert a.text[a.map(y):] == b"y" and a.unmap(a.map(y)) == y
    assert a.map(1) == 1  # before the CR: a boundary
    assert a.map_line_end(2) == 1  # between CR and LF: before the LF
    with pytest.raises(Unaligned):
        a.map(2)
    with pytest.raises(Unaligned):
        a.map(raw.index(b"R") + 2)  # inside the UTF-8 bytes of the combining mark


def test_not_utf8():
    with pytest.raises(Unaligned):
        Alignment(b"caf\xe9")


def test_bom_kept():
    a = Alignment("\ufeffabc".encode())
    assert a.text.startswith("\ufeff".encode())


@pytest.mark.parametrize("text,span,res", [
    ("abc", "abc", "T0"),
    ("b", "abc", "fail"),
    ("b", "a b c", "T1"),
    ("a b", "a \n  b", "T2"),
    ("a b", "<p>a</p><p>b</p>", "T3"),
    ("ab", "<b>a</b>b", "T4"),
    ("", "abc", "empty"),
    ("zzz", "abc", "fail"),
])
def test_span_ladder(text, span, res):
    assert spans.check(text, span) == res


def test_exact_set():
    assert "U9" not in spans.EXACT and "fail" not in spans.EXACT


def test_t3_unwraps_cdata():
    from compiler.frontends.taxast import spans
    span = '<sisuTekst><viide><kuvatavTekst><![CDATA[Valdkonna minister]]></kuvatavTekst>' \
           '<viideURI><![CDATA[./../vaheleht.html]]></viideURI></viide> võib</sisuTekst>'
    assert spans.check("Valdkonna minister ./../vaheleht.html võib", span) == "T3"
    assert spans.check("Valdkonna minister võib x", span) == "fail"


def test_t7_empty_cells_split_before_normalising():
    from compiler.frontends.taxast import spans
    span = "<row><entry>12</entry><entry/><entry>6</entry></row><row><entry>16</entry>" \
           "<entry/><entry>8</entry></row>"
    assert spans.check("12 |  | 6; 16 |  | 8", span) == "T7"
    assert spans.check("12 |  | 8; 16 |  | 6", span) == "fail"
    assert spans.check("< 250 m2 | 1,24", "<entry>&lt; 250 m2</entry><entry>1,24</entry>") == "T7"
