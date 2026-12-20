"""FLAG-20187 (Polish code abbreviations) and FLAG-40150 (list joiners across layout spaces)."""
import pytest
from compiler.frontends.p6courts import cites


def _spans(court, text):
    return [text[a:b] for a, b, _, kind, _ in cites.find(court, text) if kind == "legislation"]


@pytest.mark.parametrize("text", [
    "art. 56 § 2 k.k.s.",
    "art. 13 § 1 k.k.w.",
    "art. 5 k.p.",
    "art. 7 k.k.",
    "art. 10 k.p.a.",
])
def test_pl_code_abbreviation_whole(text):
    assert _spans("pl-nsa", text) == [text]


@pytest.mark.parametrize("court,text", [
    ("fr-cass", "articles 1134\u00a0et 1147 du code civil"),
    ("fr-cass", "articles 1134\u202fet 1147 du code civil"),
    ("pl-nsa", "art. 1\u00a0i art. 2 p.p.s.a."),
    ("de-bverwg", "§ 3\u202fund § 4 VwGO"),
    ("de-bverwg", "§ 3\u00a0und § 4 VwGO"),
    ("nl-hr", "artikel 3:40\u00a0en 3:44 BW"),
])
def test_list_joiner_layout_spaces(court, text):
    assert _spans(court, text) == [text]


@pytest.mark.parametrize("court,text", [
    ("fr-cass", "articles 1134 et 1147 du code civil"),
    ("pl-nsa", "art. 1 i art. 2 p.p.s.a."),
    ("de-bverwg", "§ 3 und § 4 VwGO"),
    ("nl-hr", "artikel 3:40 en 3:44 BW"),
])
def test_ascii_joiner_unchanged(court, text):
    assert _spans(court, text) == [text]


def test_fr_code_title_layout_spaces_all_positions():
    """FLAG-40150 residue (EXP-40241): every space, NBSP or narrow NBSP in all six gaps of
    'articles 1134 et 1147 du code civil' (729 variants) keeps the whole citation."""
    import itertools
    gaps = list(itertools.product((" ", "\u00a0", "\u202f"), repeat=6))
    words = ("articles", "1134", "et", "1147", "du", "code", "civil")
    bad = []
    for g in gaps:
        t = words[0] + "".join(x + w for x, w in zip(g, words[1:]))
        if _spans("fr-cass", t) != [t]:
            bad.append(t)
    assert len(gaps) == 729 and not bad, bad[:3]
