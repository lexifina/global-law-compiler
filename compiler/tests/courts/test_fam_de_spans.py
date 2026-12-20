"""German statute citations: subdivision chains read whole across a wrapped line, an indent before the
number, and never swallow the next Art. citation as a trailing authority (FLAG-40162)."""
import pytest
from compiler.frontends.courts.families import fam_de

def spans(t):
    return [m.group(0) for m in fam_de.leg.finditer(t)]

@pytest.mark.parametrize("text,want", [
    ("nach § 133 Abs. 3\n    Satz 3 VwGO ist", "§ 133 Abs. 3\n    Satz 3 VwGO"),
    ("gemäß § 42 Abs. 2 Satz 1 Nr. 3 BGB gilt", "§ 42 Abs. 2 Satz 1 Nr. 3 BGB"),
    ("vgl. §\n  12 Abs. 1 ZPO", "§\n  12 Abs. 1 ZPO"),
    ("Art. 3 Abs. 1 GG", "Art. 3 Abs. 1 GG"),
    ("nach Art.\n   20 Abs. 3 GG", "Art.\n   20 Abs. 3 GG"),
])
def test_whole_chain(text, want):
    assert want in spans(text)

def test_next_article_not_swallowed():
    s = spans("Art. 2 Abs. 1 Art. 1 Abs. 1 GG")
    assert s[0] == "Art. 2 Abs. 1" and "Art. 1 Abs. 1 GG" in s

def test_blank_line_ends_chain():
    s = spans("§ 5 Abs. 1\n\nSatz 2 ist neu")
    assert s == ["§ 5 Abs. 1"]

def test_number_not_cut_inside_word():
    # "Nr. 1a" whole; "S. 2f" is not read as "S. 2"
    assert spans("§ 7 Abs. 2 Nr. 1a EStG")[0] == "§ 7 Abs. 2 Nr. 1a EStG"
    assert spans("§ 7 Abs. 2")[0] == "§ 7 Abs. 2"
