"""Greek: a quoted name that opens and closes on one line ("«ΑΘΛΗΤΙΚΟ ... ΚΕΝΤΡΟ»   και με") does not
start an inserted-text span; before this fix the span ran to the next line ending with », and the
articles in between were dropped (absorb census at 0c5fd568: l:gr-alexandroupolis, ΑΡΘΡΟ 2 took in
ΑΡΘΡΟ 3 to 14). A heading printed with a Latin A or O ("AΡΘΡΟ 22") is still an article heading.
A real inserted article (a line opening with « up to the line ending with ») stays words of the act."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64


def provs(text):
    A = text.encode("utf-8")
    m = b1.read_marks("el-Grek/1", A, None, "x.md")
    out = {"tree": []}
    st = b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file="x.md", gid="el-Grek/1"), "w:a")
    return st, [(n.get("ext") or {}).get("label") for n in out["node"][1:] if n["kind"] == "provision"]


GR = ("## ΑΡΘΡΟ 1\n\nΚείμενο.\n\n## ΑΡΘΡΟ 2\n\nαποφασίστηκε η κατάργηση του ΝΠΔΔ με την επωνυμία\n"
      "«ΑΘΛΗΤΙΚΟ ΠΟΛΙΤΙΣΤΙΚΟ ΚΕΝΤΡΟ ΔΗΜΟΥ»                   και με\n"
      "διακριτικό τίτλο «ΑΠΟΚΔΑ»        στο οποίο ανήκαν.\n\n## ΑΡΘΡΟ 3\n\nΚείμενο.\n\n"
      "## AΡΘΡΟ 4\n\nΚείμενο.\n\nτο άρθρο αντικαθίσταται ως εξής:\n«Άρθρο 9\nνέο κείμενο.»\n\n## ΑΡΘΡΟ 5\n\nΤέλος.\n")


def test_balanced_quote_does_not_run_on():
    st, labs = provs(GR)
    assert labs == ["1", "2", "3", "4", "5"], labs
    assert st["provisions"] == 5


GR_AMEND = ("## ΑΡΘΡΟ 1\n\nΤροποποιείται ως εξής:\n\n## Άρθρο 24: «(+25,00 € ατομικό)».\n\n"
            "## Άρθρο 25:\n\n«Μουσική Προπαιδεία        40,00 €»\n\n## ΑΡΘΡΟ 2\n\nΚείμενο.\n")


def test_amended_article_reference_with_quoted_words():
    st, labs = provs(GR_AMEND)
    assert labs == ["1", "2"], labs
