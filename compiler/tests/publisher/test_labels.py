import pytest
from compiler.frontends.publisher import labels


@pytest.mark.parametrize("raw,want", [
    ("Rule 12", "12"), ("Art. 12", "12"), ("SEC. 12.", "12"), ("\u00a7 3a", "3a"), ("(a)", "a"),
    ("Section 1(12)", "1%2812%29"), ("Section 11(2)", "11%282%29"), ("Sec. 2(a)", "2%28a%29"),
    ("Sec. 2a", "2a"), ("2 a", "2%20a"), ("(a)(b)", "%28a%29%28b%29"), ("Art. 12-bis", "12%2Dbis"),
])
def test_canon(raw, want):
    got = labels.canon(raw)
    assert got == want
    assert labels.roundtrip_ok(raw, got)


def test_composite_boundaries_distinct():
    raws = ["Section 1(12)", "Section 11(2)", "Sec. 2(a)", "Sec. 2a", "2 a", "12", "1.2", "(1)(2)", "12(a)", "1(2a)"]
    got = [labels.canon(r) for r in raws]
    assert len(set(got)) == len(got), got


def test_injective_on_escaped_alphabet():
    # canon is the identity on its own outputs after unescape: no two different printed strings that survive
    # the lead-word and enclosing-pair rules can share a label.
    for raw in ["1(12)", "11(2)", "2(a)", "2a", "a b", "x%y", "\u00fc1"]:
        lab = labels.canon(raw)
        assert labels.unescape(lab).lower() == raw.lower()
