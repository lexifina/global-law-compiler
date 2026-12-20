"""The source's declared type selects how a span is read (plain text or markup)."""
import pytest
from compiler.frontends.taxast import spans


@pytest.mark.parametrize("path,mode", [
    ("global/europe/be/law/x.txt", "plain"), ("a/b.md", "plain"), ("a/b.pdf", "plain"),
    (None, "plain"), ("a/b.xml", "markup"), ("a/b.HTML", "markup"), ("a/b.htm", "markup")])
def test_source_mode(path, mode):
    assert spans.source_mode(path) == mode


def test_plain_angle_text_is_text():
    src = "[Actes de notaires] <Intitul\u00e9 ins\u00e9r\u00e9 par L\n2006-12-19/33\n, art. 6>"
    txt = "[Actes de notaires] <Intitul\u00e9 ins\u00e9r\u00e9 par L 2006-12-19/33 , art. 6>"
    assert spans.check(txt, src, "plain") in spans.EXACT
    assert spans.check(txt, src, "markup") not in spans.EXACT


def test_plain_literal_sup():
    src = "Evropsk\u00e9 unie<sup>1</sup>) a upravuje"
    assert spans.check(src, src, "plain") == "T0"
    assert spans.check("unie^1) a", src, "plain") in spans.EXACT


@pytest.mark.parametrize("text,src", [("10", '<p width="10">20</p>'), ("10", "<p><!--10-->20</p>"),
                                      ("715", '<p x="> 715 ">3</p>')])
def test_markup_hidden(text, src):
    assert spans.check(text, src, "markup") not in spans.EXACT


def test_unknown_mode():
    with pytest.raises(ValueError):
        spans.check("a", "a", "auto")
