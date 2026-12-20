"""FLAG-40197 (dash-joined compound number) and FLAG-40198 (quoted label) for enacted_spans."""
import pytest

from compiler.frontends.common.enacted_spans import enacted_spans


def run(text, label):
    data = text.encode()
    return data, enacted_spans(data, "t", ("t", 0, len(data)), label)


@pytest.mark.parametrize("dash", ["-", "\u2011", "\u2013", "\u2010"])
def test_dash_digit_continues_number(dash):
    data, sp = run(f"Article 1017{dash}12 The rule.\nBody.\n", "Article 1017")
    assert sp == [("t", 0, len(data))]


def test_complete_compound_label_still_removed():
    data, sp = run("Article 1017-12 The rule.\nBody.\n", "Article 1017-12")
    assert b"".join(data[a:b] for _, a, b in sp) == b"The rule.Body.\n"


@pytest.mark.parametrize("text", ["Article 3.- The rule.\n", "Article 3 - The rule.\n", "Article 3- The rule.\n"])
def test_terminal_dash_forms_stay_a_lead(text):
    data, sp = run(text, "Article 3")
    assert len(sp) == 2 and sp[0][1] > len("Article 3") - 1


@pytest.mark.parametrize("q", ["\u00ab", "\"", "\u201c", "\u201e", "\u300c"])
def test_quoted_label_is_not_a_lead(q):
    data, sp = run(f"{q}Article 3\u00bb is replaced.\n", "Article 3")
    assert sp == [("t", 0, len(data))]


def test_markup_before_label_still_a_lead():
    data, sp = run("## Article 3. Scope\nBody.\n", "Article 3")
    assert b"".join(data[a:b] for _, a, b in sp) == b"ScopeBody.\n"
