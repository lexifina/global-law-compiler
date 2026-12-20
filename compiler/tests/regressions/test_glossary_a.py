"""PDF legislative structure: distinguish body labels from glossary and page listings."""
import unittest

import pytest
from importlib.util import find_spec


def labels(text, kind):
    from compiler.frontends.pdffam.adapter import build
    data = text.encode()
    root, _ = build(data, [[1, 0, len(data)]])
    pending, result = [root], []
    while pending:
        node = pending.pop()
        if node.kind == kind:
            result.append(node.label)
        pending.extend(reversed(node.children))
    return result


@unittest.skipUnless(find_spec("compiler.frontends.pdffam"), "requires PDF family")
class Navigation(unittest.TestCase):
    @pytest.mark.xfail(raises=AssertionError, reason="FLAG-10202: PDF definition_senses", strict=True)
    def test_definition_senses(self):
        t = ("Definitions and Abbreviations\nGeneral Definitions\n"
             "Diameter\nDistance through the centre.\n\nElevation\n\n"
             "1. Height above ground.\n2. Height above a reference level.\n\n"
             "Field\nA defined region.\n")
        self.assertEqual(labels(t, "provision"), [])

    @pytest.mark.xfail(raises=AssertionError, reason="FLAG-10203: PDF effective_pages", strict=True)
    def test_effective_pages(self):
        t = ("List of Effective Pages\nPart\nPage\nAmendment\nDate\n"
             "Chapter 1\nDefinitions\n1-1\nIssue: 3.00\n17 Apr 2025\n"
             "Chapter 2\nScope\n2-1 to 2-4\nIssue: 3.00\n17 Apr 2025\n"
             "Chapter 1\nDefinitions\nArticle 1. Words.\nChapter 2\nScope\nArticle 2. Reach.\n")
        self.assertEqual(labels(t, "division"), ["Chapter 1", "Chapter 2"])

    def test_numbered_body(self):
        self.assertEqual(labels("1. Title.\n2. Scope.\n", "provision"), ["1.", "2."])
