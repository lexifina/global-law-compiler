"""Effect records (report table 9) against the Akoma Ntoso 3.0 modification classes.

Literature:
- OASIS LegalDocML, Akoma Ntoso 3.0 schema akomantoso30.xsd (csprd02 part 2, 2016-05-04),
  simple types textualModType, meaningModType, scopeModType, forceModType,
  efficacyModType, legalSystemModType (lines 1331-1482): 6 classes, 37 types. Each
  modification keeps its force, efficacy and application periods apart.
- Gianfelice, Lesmo, Palmirani, Perlo, Radicioni (ICAIL 2013), "Modificatory Provisions
  Detection: a Hybrid NLP Approach"; Palmirani and Radicioni (2011), FrameNet model of
  the suspension of norms.

Ours: table 9 "effect", action = choice of 14 (report 9557fab), one optional "effective".
Measured (EXP-30226), 8000 random units per language:
- one sentence with two clocks: pl 20, it 41 + 78, es 28, de 8;
- no matching action: it authentic interpretation 43 cited, it postponement 30 cited,
  UK exclusion or disapplication 73 of 4235 effects.
The xfails are tied to FLAG-30127 (risk, design question).
"""
import re

import pytest

ACTIONS = {"repeal", "substitute", "insert", "omit", "renumber", "commence", "extend",
           "suspend", "apply_with_modifications", "ratify", "save", "transitional",
           "correct", "other"}

AKN = {
    "textual": ["repeal", "substitution", "insertion", "replacement", "renumbering",
                "split", "join"],
    "meaning": ["variation", "termModification", "authenticInterpretation"],
    "scope": ["exceptionOfScope", "extensionOfScope"],
    "force": ["entryIntoForce", "endOfEnactment", "postponementOfEntryIntoForce",
              "prorogationOfForce", "reEnactment", "unconstitutionality"],
    "efficacy": ["entryIntoEfficacy", "endOfEfficacy", "inapplication", "retroactivity",
                 "extraefficacy", "postponementOfEfficacy", "prorogationOfEfficacy"],
    "legal_system": ["staticReference", "implementation", "ratification", "application",
                     "legislativeDelegation", "deregulation", "conversion", "expiration",
                     "reiteration", "remaking", "republication", "coordination"],
}

# AKN type -> our action, where one of the 14 has the same meaning
MAP = {
    "repeal": "repeal", "substitution": "substitute", "replacement": "substitute",
    "insertion": "insert", "renumbering": "renumber",
    "entryIntoForce": "commence", "entryIntoEfficacy": "commence",
    "extensionOfScope": "extend", "prorogationOfForce": "extend",
    "endOfEnactment": "repeal", "expiration": "repeal",
    "ratification": "ratify", "variation": "apply_with_modifications",
    "termModification": "substitute",
}
# AKN types with no action of their own: they fall into "other"
UNMAPPED = {
    "authenticInterpretation": "it 43 cited in 8000 units (6/6 by eye)",
    "postponementOfEntryIntoForce": "it prorogat/differit 30 cited (4/4)",
    "postponementOfEfficacy": "as above",
    "prorogationOfEfficacy": "as above",
    "exceptionOfScope": "UK exclude/disapply 73 of 4235",
    "inapplication": "UK exclude/disapply 73 of 4235",
    "retroactivity": "pl 'z mocą od dnia' 20 in 8000",
    "split": "structural split; planted tests listed as untested",
    "join": "structural join; planted tests listed as untested",
}
SKIPPED = {"reEnactment", "unconstitutionality", "endOfEfficacy", "extraefficacy",
           "staticReference", "implementation", "application", "legislativeDelegation",
           "deregulation", "conversion", "reiteration", "remaking", "republication",
           "coordination"}  # legal-system and court effects: semantic layer, not table 9


def test_akn_enumeration_complete():
    allt = [t for v in AKN.values() for t in v]
    assert len(allt) == 37 and len(set(allt)) == 37
    assert set(MAP) | set(UNMAPPED) | SKIPPED == set(allt)
    assert not (set(MAP) & set(UNMAPPED)) and not (set(MAP) & SKIPPED)


def test_map_targets_are_table9_actions():
    assert set(MAP.values()) <= ACTIONS


@pytest.mark.xfail(reason="FLAG-30127: no table 9 action for these AKN types", strict=True)
@pytest.mark.parametrize("akn", sorted(UNMAPPED))
def test_unmapped_akn_type_has_action(akn):
    assert akn in MAP


def test_pl_verbs_within_table9():
    E = pytest.importorskip("pl_prov.effects")
    assert {v[1] for v in E.VERBS} <= ACTIONS


TWO_CLOCKS_PL = ("Ustawa wchodzi w życie z dniem ogłoszenia, "
                 "z mocą od dnia 24 października 2002 r.")


def _dates(rec):
    out = set()
    for k, v in rec.items():
        if k.startswith("effective") and v:
            out.add(str(v))
    return out


@pytest.mark.xfail(reason="FLAG-30127: one 'effective' field; force and effect dates", strict=True)
def test_two_clocks_pl():
    E = pytest.importorskip("pl_prov.effects")
    r = E.extract(TWO_CLOCKS_PL)
    recs = r.get("effects", []) + [r]
    got = set().union(*[_dates(x) for x in recs])
    assert any("2002-10-24" in d or "24 października 2002" in d for d in got)
    assert len(got) >= 2


def test_two_clock_cue_grammar():
    """The cue measured in EXP-30226 separates the two dates in the sentence itself."""
    m = re.search(r"wchodzi\s+w\s+życie\s+(?P<force>.+?),\s+z\s+mocą\s+od\s+dnia\s+(?P<eff>[^.]+)",
                  TWO_CLOCKS_PL)
    assert m and m.group("force") == "z dniem ogłoszenia"
    assert m.group("eff").startswith("24 października 2002")
