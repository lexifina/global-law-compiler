"""indent_fast: the engine's classify_line on a deeply indented line gives the same result without the indentation."""
import os
import sys

from compiler.frontends.landact import shims, adapter as A   # noqa: F401  (adapter puts the engine on sys.path)
from lawlint.adapters import core as C

BODIES = ("Art. 5. Treść", "§ 3", "Article ١٢ x", "4 .6", "١٢ Article 3", "## Pasal 2", "**Art. 1**",
          "Pasal 7", "2 §", "Section 4 - Objet", "regulation 2 of the principal regulations", "", "x" * 300)
PREFIXES = ("", " " * 3, " " * 39, " " * 40, " " * 45, "\t" * 50, "\u3000" * 41, " " * 4000)


def test_same_result():
    f = shims.indent_fast(C.classify_line)
    for p in PREFIXES:
        for b in BODIES:
            assert f(p + b) == C.classify_line(p + b), repr((len(p), b))


def test_restored():
    base = C.classify_line
    with shims.fast_lines(C):
        assert C.classify_line is not base and C.classify_line.base is base
    assert C.classify_line is base


def test_long_indent_fast():
    import time
    f = shims.indent_fast(C.classify_line)
    t = time.time()
    for _ in range(20):
        f(" " * 4800 + "4 .6" + " " * 100)
    assert time.time() - t < 1.0
