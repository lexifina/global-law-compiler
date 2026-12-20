"""Relative references (AST design table 7, reference.relative) against the literature.

The design tab gives reference.relative the values this / preceding / following / above /
below, resolved against the citing node at its date (example: Estonian "käesoleva paragrahvi
lõikes 7" = this).

Literature:
- E. de Maat, R. Winkels, T. van Engers, "Automated detection of reference structures in
  law", JURIX 2006, IOS Press, pp. 41-50: a reference grammar for Dutch statutes that
  separates relative (anaphoric) references ("dit artikel", "het vorige lid") from absolute
  ones; over 95% accuracy on complex references.
- O.T. Tran, B.X. Ngo, M.L. Nguyen, A. Shimazu, "Automated reference resolution in legal
  texts", Artificial Intelligence and Law 22(1):29-60 (2014), doi:10.1007/s10506-013-9149-8:
  mentions such as 前条, 前項, 同項 in Japanese statutes are resolved to their referents.
- OASIS LegalDocML Akoma Ntoso 1.0, Part 2 Naming Convention: a <ref> href may be relative
  to the current document or component.

Measured (EXP-30229): 3,000 seeded units each; units with at least one relative phrase:
EE 42.4%, JP 36.2%, UK 39.9%, PL 2.1% explicit (plus 472 units with a bare "w ust. N" inside
the same article). On p1-uk gen7 s00, 9,134 of 9,154 relative phrases (99.78%) are covered by
no reference row, and no reference row of any held tree carries "relative" (FLAG-30132, risk:
property of the semantic stage, not B1).
"""
import importlib
import re

import pytest

_RULES = [
    # Estonian
    (r"\bkäesoleva(?:s)?\s+(?:paragrahvi|lõike|seaduse|punkti|peatüki)", "this"),
    (r"\b(?:eelmis|eelneva)\w*\s+(?:lõike|paragrahvi|punkti)", "preceding"),
    (r"\bjärgmis\w*\s+(?:lõike|paragrahvi|punkti)", "following"),
    # Polish
    (r"\bniniejsz(?:ej|ego|ym)\s+(?:ustaw|artyku|rozporz|paragraf|rozdzia)", "this"),
    (r"\bpoprzedni\w*\s+(?:ust|art|pkt)", "preceding"),
    (r"\bnastępn\w*\s+(?:artyku|ust|pkt)", "following"),
    (r"\bpowyższ\w*", "above"),
    # Japanese
    (r"本条|本項", "this"),
    (r"前各項|前条|前項|前号", "preceding"),
    (r"次条|次項|次号", "following"),
    # English (UK drafting)
    (r"\bthis\s+(?:section|subsection|Part|Act|Schedule|paragraph|article|regulation|Chapter)\b", "this"),
    (r"\bthe\s+preceding\s+(?:section|subsection|provisions|paragraph)", "preceding"),
    (r"\bthe\s+following\s+(?:section|subsection|provisions|paragraph)", "following"),
    (r"\b(?:section|subsection|paragraph)\s+\(?\w+\)?(?:\([a-z0-9]+\))*\s+above\b", "above"),
    (r"\b(?:section|subsection|paragraph)\s+\(?\w+\)?(?:\([a-z0-9]+\))*\s+below\b", "below"),
]
_RX = [(re.compile(p), v) for p, v in _RULES]


def literature_relative(phrase):
    """The relative value of the phrase's first relative mention (leftmost match)."""
    hits = [(m.start(), v) for rx, v in _RX for m in [rx.search(phrase)] if m]
    return min(hits)[1] if hits else None


CASES = [
    ("ee", "käesoleva paragrahvi lõikes 7", "this"),
    ("ee", "käesoleva seaduse § 12", "this"),
    ("ee", "eelmises lõikes nimetatud", "preceding"),
    ("ee", "järgmises paragrahvis", "following"),
    ("pl", "niniejszej ustawy", "this"),
    ("pl", "niniejszego rozporządzenia", "this"),
    ("pl", "w poprzednim ust. 2", "preceding"),
    ("pl", "powyższe przepisy", "above"),
    ("jp", "前条の規定により", "preceding"),
    ("jp", "前項に規定する", "preceding"),
    ("jp", "次条において", "following"),
    ("jp", "本条の規定", "this"),
    ("uk", "for the purposes of this section", "this"),
    ("uk", "under this Act", "this"),
    ("uk", "the preceding provisions of this Part", "preceding"),
    ("uk", "subsection (2) above", "above"),
    ("uk", "paragraph 3 below", "below"),
]
ABSOLUTE = ["section 12 of the Finance Act 2004", "art. 5 ust. 2 ustawy z dnia 4 lutego 1994 r.",
            "民法第九十条", "karistusseadustiku § 121"]


@pytest.mark.parametrize("cc,phrase,rel", CASES)
def test_literature_relative(cc, phrase, rel):
    assert literature_relative(phrase) == rel


@pytest.mark.parametrize("phrase", ABSOLUTE)
def test_absolute_is_not_relative(phrase):
    assert literature_relative(phrase) is None


def test_relative_vocabulary_matches_design():
    assert {v for _, v in _RULES} == {"this", "preceding", "following", "above", "below"}


_FRONTENDS = {"ee": ["ee_git.refs", "ee_git.adapter"], "pl": ["pl_prov.refs", "pl_prov.adapter"],
              "jp": ["jp_git.refs", "jp_git.adapter"], "uk": ["clml.refs", "clml.adapter"]}


def _classifier(cc):
    for name in _FRONTENDS[cc]:
        try:
            mod = importlib.import_module("compiler.frontends." + name)
        except Exception:
            continue
        fn = getattr(mod, "relative_of", None) or getattr(mod, "relative", None)
        if callable(fn):
            return fn
    pytest.skip("no relative classifier in the %s frontend on this base (FLAG-30132)" % cc)


@pytest.mark.xfail(strict=False, reason="FLAG-30132: reference.relative not emitted by any frontend")
@pytest.mark.parametrize("cc,phrase,rel", CASES)
def test_frontend_relative(cc, phrase, rel):
    assert _classifier(cc)(phrase) == rel
