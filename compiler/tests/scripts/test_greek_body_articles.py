"""FX9 (18 Dec 2026): Greek articles printed in body lines of files whose "#" lines carry other articles."""
from compiler.frontends.scripts import b1

G = "el-Grek/1"


def provs(text):
    A = text.encode("utf-8")
    return [(lab.label, A[a:b].decode("utf-8")[:12]) for a, b, lab in b1.read_marks(G, A, "l:gr-x") if lab.kind == "provision"]


def test_next_article_in_a_body_line():
    t = "## Άρθρο 10\nΚείμενο.\n## Άρθρο 11\nΚείμενο.\nΆρθρο12. Τήρηση Αρχείου\nΚείμενο.\nΆρθρο 7 του ν. 3463/2006 ορίζει.\n## Άρθρο 13\nΤέλος.\n"
    assert [x[0] for x in provs(t)] == ["10", "11", "12", "13"]


def test_table_of_contents_line_is_not_an_article():
    t = "ΑΡΘΡΟ 1.ΣΥΣΤΑΣΗ ΣΚΟΠΟΣ ............ 3\n## Άρθρο 1\nΚείμενο.\n## Άρθρο 2\nΤέλος.\n"
    assert [x[0] for x in provs(t)] == ["1", "2"]


def test_lower_case_reference_head_opens_no_article():
    t = ("ΑΡΘΡΟ 1 – ΠΡΟΟΙΜΙΟ\nΚείμενο.\nΑΡΘΡΟ 2 - ΝΟΜΙΚΟ ΠΛΑΙΣΙΟ\nυποχρέωση, η οποία\n"
         "## άρθρο 7.2, να επισημάνει τα γεγονότα\nτέλος.\nΑΡΘΡΟ 3 - ΠΟΙΝΕΣ\nx\n")
    assert [x[0] for x in provs(t)] == ["1", "2", "3"]
