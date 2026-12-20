"""Article classifiers must be cheap on wide, blank-indented print extracts."""
import itertools
import re
from time import process_time

from compiler.frontends.landact.adapter import ORD_ART, ORD_O


def test_captures():
    old = [re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?i:Art)(?:igo|\.)?\s?(\d+))(?:\s?[º°]|o(?=[\s\-–.]|$))"
                      r"(?:\s?-\s?([A-Z]{1,2})\b)?\.?"),
           re.compile(r"^\s*(?:\*\*)?\s*Art(?:igo|\.)?\s?\d+o(?=[\s\-–.]|$)")]
    for parts in itertools.product(("", "  ", "\t "), ("", "#", "##  "), ("", "**", "**  ", "   "),
                                   ("Art. ", "Artigo", "art ", "Art", "At"),
                                   ("1º", "2° - A.", "3o", "3out", "3o.", "5", "2 º")):
        s = "".join(parts)
        for a, b in zip(old, (ORD_ART, ORD_O)):
            x, y = a.match(s), b.match(s)
            assert (x and x.regs) == (y and y.regs)


def test_wide_columns():
    line = " " * 2400 + "Artistic"
    start = process_time()
    for _ in range(10):
        assert not ORD_O.match(line) and not ORD_ART.match(line)
    assert process_time() - start < 0.1
