"""T5: the upstream text of a whole-page node equals the span with every tag replaced by a
space, character references decoded and white space runs joined (a naive tag strip).
Exact only for whole-span equality, in markup mode, on a span with markup."""
import pytest
from compiler.frontends.taxast import spans

PAGE = ("<html><head><title>Tax Act</title><script>if (a<b) x();</script></head>"
        "<body><p>Income tax &amp; duty</p><!-- note --></body></html>")


def test_whole_page_with_script_kept_is_t5():
    t = spans.norm("Tax Act if (a Income tax & duty")
    assert spans.check(t, PAGE, "markup") == "T5"
    assert "T5" in spans.APPROX and "T5" not in spans.EXACT  # FLAG-20168


def test_stray_comment_close_kept_as_text():
    s = "<p>Article 1</p>--><p>Rate 5 %</p>"
    assert spans.check("Article 1 --> Rate 5 %", s, "markup") in spans.EXACT


def test_part_of_page_is_not_t5():
    # equality only: a substring of the naive strip proves nothing about the node
    assert spans.check("if (a Income", PAGE, "markup") != "T5"


@pytest.mark.parametrize("text,src", [("10", "<p>10<![CDATA[00]]></p>"), ("10 00", "<p>10<?meta x?>00</p>"),
                                      ("a", '<p x="> b">a</p>'), ("Tax", "<p>Tax</p><style>p{}</style><p>due</p>")])
def test_naive_strip_hiding_displayed_words_is_refused(text, src):
    assert spans.check(text, src, "markup") != "T5"


@pytest.mark.parametrize("text,src", [("715", '<p x="> 715 ">3</p>'), ("10", "<p><!--10-->20</p>"),
                                      ("10", '<p width="10">20</p>')])
def test_hidden_not_exact(text, src):
    assert spans.check(text, src, "markup") not in spans.EXACT


def test_plain_mode_never_t5():
    s = "<p>a b</p><script>c d</script>"
    assert spans.check("a b c d", s, "plain") != "T5"


def test_no_markup_never_t5():
    assert spans.check("a b", "a  c", "markup") != "T5"


def test_tag_strip_does_not_join_digits():
    assert spans.check("1000", "<p>1</p><p>000</p>", "markup") not in spans.EXACT
