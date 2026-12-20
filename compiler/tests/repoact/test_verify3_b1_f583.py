"""B1 verdict at f583a81 (verify3): line-start article marks followed by a standing dash on long lines
(Jordan, 'المادة N- ...'); a single-section code file whose body sits between its '# ' title and a closing
rule (Detroit, Nashville) is a provision, not a publisher note; text quoted by an amending section
('... is hereby amended as follows:') stays in that section (Philadelphia)."""
import unittest


def _nodes(doc, act="a/1", unit="n:jo"):
    from compiler.frontends.repoact import adapter
    from glcv import keys
    row = dict(unit=unit, act=act, path="1.md", work="w:%s/%s" % (unit, act), expression="current",
               holding=unit, retrieved_from="file:/fixture/1.md", retrieved_at="2026-12-15T00:00:00Z")
    out = {}
    adapter.emit(out, row, doc.encode(), keys, "test")
    return out["node"]


def _paths(doc, **kw):
    return ["/".join(n["ext"]["path"]) for n in _nodes(doc, **kw) if n["kind"] == "provision"]


LONG = "يسمى هذا النظام نظام المساحة ويعمل به من تاريخ نشره في الجريدة الرسمية وفقا للاحكام المقررة في القانون"


def _jo(nums):
    return "# نظام المساحة\n\n" + "".join(f"المادة {n}- {LONG} {n}.\n\n" for n in nums)


class DashMarks(unittest.TestCase):
    def test_long_lines_open_articles(self):          # fails on f583a81: the long lines are text
        self.assertGreater(len(LONG), 80)
        self.assertEqual(_paths(_jo(range(1, 6))), ["art:%d" % n for n in range(1, 6)])

    def test_out_of_sequence_stays_text(self):
        doc = _jo([1, 2, 3]).replace(f"المادة 3- {LONG} 3.", f"المادة 3- {LONG} 3.\nالمادة 17- {LONG} مرجع.")
        self.assertEqual(_paths(doc), ["art:1", "art:2", "art:3"])

    def test_lower_case_reference_is_not_a_mark(self):
        doc = ("# Rules\n\nArticle 1 - " + "x" * 90 + "\n\narticle 2 - " + "y" * 90 + "\n\nArticle 2 - "
               + "z" * 90 + "\n")
        self.assertEqual(_paths(doc, unit="n:xx"), ["art:1", "art:2"])


SINGLE = ("# Sec. 12-110. Submission by Council.\n\nThe City Council may, on its own motion, submit any proposed"
          " ordinance to the voters in the manner provided in this chapter.\n\n---\n")


class SingleSectionBody(unittest.TestCase):
    def test_body_before_closing_rule_is_provision(self):   # fails on f583a81: a publisher_line note
        ns = _nodes(SINGLE, unit="l:us-mi-local")
        self.assertEqual([n["kind"] for n in ns if n["kind"] in ("provision", "note")], ["provision"])

    def test_publisher_line_with_body_after_rule_stays_note(self):
        doc = SINGLE.replace("\n\n---\n", "\n\n---\n\nSec. 1. The body of the section.\n")
        ns = _nodes(doc, unit="l:us-mi-local")
        self.assertIn("note", [n["kind"] for n in ns])


PHL = ("# Philadelphia Bill No. 250212\n\nTo amend Chapter 19-4400.\n\nTHE COUNCIL HEREBY ORDAINS:\n\n"
       "SECTION 1. Chapter 19-4400 of The Philadelphia Code is hereby amended as follows:\n\n"
       "TITLE 19. FINANCE, TAXES AND COLLECTIONS\n\n* * *\n\nCHAPTER 19-4400. DEVELOPMENT IMPACT TAX\n\n"
       "§ 19-4401. Imposition of Tax.\n\n(1) There is hereby imposed a tax on the privilege of constructing.\n\n"
       "* * *\n\nSECTION 2. This Ordinance shall take effect immediately.\n")


class AmendingBody(unittest.TestCase):
    def test_quoted_text_stays_in_amending_section(self):   # fails on f583a81: a division swallows § 19-4401
        ns = _nodes(PHL, unit="l:us-pa-local")
        self.assertEqual([n["kind"] for n in ns if n["kind"] in ("division", "heading")], ["heading"])
        sec1 = [n for n in ns if n["kind"] == "provision" and n["ext"]["path"] == ["sec:1"]]
        self.assertEqual(len(sec1), 1)

    def test_divisions_kept_without_amending_colon(self):
        doc = PHL.replace("is hereby amended as follows:", "is hereby amended.")
        ns = _nodes(doc, unit="l:us-pa-local")
        self.assertIn("division", [n["kind"] for n in ns])
