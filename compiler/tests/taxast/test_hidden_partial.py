"""FLAG-20171: clipped or non-canonical script/style end tags, and windows split inside a body."""
import pytest

from compiler.frontends.taxast.spans import EXACT, check, hide_raw_text


@pytest.mark.parametrize("tag", ["script", "style", "SCRIPT"])
@pytest.mark.parametrize("end", ["", "</{t}", "</{t}/>", "</{t} data-x>", "</{t}\n>", "</{t}  >"])
def test_partial_noncontent(tag, end):
    close = end.format(t=tag)
    assert check("100", "<p>rate</p><" + tag + ">100" + close) not in EXACT
    assert check("rate 100", "<p>rate</p><" + tag + ">100" + close) not in EXACT


def test_clipped_open_tag():
    assert check("100", "<p>rate</p><script type=x 100") not in EXACT
    assert check("100", "<p>rate</p><script") not in EXACT


def test_window_starts_inside_body():
    assert check("100", "100</script><p>5</p>") not in EXACT
    assert check("100 5", "var a=100;</style ><p>5</p>") not in EXACT
    assert check("5", "100</script><p>5</p>") in EXACT


def test_displayed_prefix_and_suffix_kept():
    assert check("rate", "<p>rate</p><script>100") in EXACT
    assert check("rate 5", "<p>rate</p><script>100</script/><p>5</p>") in EXACT
    assert check("100", "<p>100</p>") in EXACT


def test_not_a_raw_text_tag():
    # <scripture> and <styles> are ordinary elements: their content is displayed
    assert check("100", "<scripture>100</scripture>") in EXACT
    assert hide_raw_text("<p>a</p><stylesheet>b</stylesheet>").count("b") == 1


def test_body_ends_at_first_end_tag():
    assert check("5", "<script>x='</script>'</script><p>5</p>") in EXACT
    assert check("Tax 5", "<p>Tax</p><script>100</script><p>5</p>") in EXACT
