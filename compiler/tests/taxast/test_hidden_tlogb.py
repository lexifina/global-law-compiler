"""FLAG-20168: characters only in non-content markup earn no exact credit (tester's cases)."""
from compiler.frontends.taxast.spans import APPROX, EXACT, check


def test_comment_tail():
    assert check("rate 100 --> 5", "<p>rate</p><!-- hidden > 100 --><p>5</p>") not in EXACT


def test_html_script():
    assert check("Tax 100 5", "<p>Tax</p><script>100</script><p>5</p>") not in EXACT


def test_html_style():
    assert check("rate 100 5", "<p>rate</p><style>100</style><p>5</p>") not in EXACT


def test_t5_is_approximate():
    assert "T5" in APPROX and "T5" not in EXACT


def test_displayed_words_still_exact():
    assert check("Tax 5", "<p>Tax</p><script>100</script><p>5</p>") in EXACT
