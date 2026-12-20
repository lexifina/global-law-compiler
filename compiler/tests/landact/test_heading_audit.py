"""Heading audit classes (mechanical)."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from compiler.frontends.landact import heading_audit as ha  # noqa: E402


def test_classify_title_struct_numbered_other_empty():
    assert ha.classify("# Wet op de belasting", "title") == ("title", False)
    assert ha.classify("Hoofdstuk 2 Algemeen", None) == ("struct", False)
    assert ha.classify("4. Anwendung", None) == ("numbered", False)
    assert ha.classify("Considerations of the council", None) == ("other", False)
    assert ha.classify("  ** ", None)[0] == "empty"


def test_classify_long_heading_flagged():
    c, long_ = ha.classify("Hoofdstuk 1\n" + "tekst " * 80, None)
    assert c == "struct" and long_
    assert ha.classify("Afdeling 3\na\nb\nc", None)[1]
