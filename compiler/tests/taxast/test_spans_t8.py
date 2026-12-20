"""T8 (block tags as optional space): positive gii samples and negative controls."""
import pytest

from compiler.frontends.taxast import spans


@pytest.mark.parametrize("text,src", [
    ("1.an", "<DT>1.</DT><DD>an"),                                   # block join without a space
    ("Folgendes: 1.Aufwendungen im Sinne", "Folgendes:</P><DL><DT>1.</DT><DD><P>Aufwendungen im Sinne"),
    ("A. Die 1.an", "A.</P><P>Die</P><DL><DT>1.</DT><DD>an"),   # space at one tag, none at another
    ("werden, b)a)", "werden,</DD><DT>b)</DT><DD><DL><DT>a)</DT>"),
    ("Euro.^2Voraussetzung", 'Euro.<SUP class="Rec">2</SUP>Voraussetzung'),   # caret and a block join
    ("Euro. 2Voraussetzung ist, dass aa)der", 'Euro.<SUP class="Rec">2</SUP>Voraussetzung ist, dass</P><DL><DT>aa)</DT><DD>der'),
    ("und 2.am", "und</DD><DT>2.</DT><DD>am"),
])
def test_t8_exact(text, src):
    assert spans.check(text, src) == "T8"
    assert "T8" in spans.EXACT


@pytest.mark.parametrize("text,src", [
    ("1000", "1</DT>000"),                 # digits never joined across a tag
    ("12", "1<SUP>2</SUP>"),               # nor across a superscript
    ("1 000 20", "100020"),                # no white space removed between digits
    ("1.ab", "<DT>1.</DT><DD>an"),         # a changed word
    ("A.Die", "A. Die"),                   # ordinary white space is not a tag position
    ("<b>a</b> x", "<b>a</b>x"),           # markup in the text is text
    ("a b", "a\x01b"),                     # a control character in the span is not a mark
    ("an", "<DT>1.</DT><DD>and"),          # token boundary at the end
    ("1^2", "12"),                         # the caret must be in the span
])
def test_t8_not_exact(text, src):
    assert spans.check(text, src) not in spans.EXACT


def test_t8_order():
    # T8 is tried after T0-T7, so an earlier exact transform is reported first
    assert spans.check("1. an", "<DT>1.</DT><DD>an") == "T3"
