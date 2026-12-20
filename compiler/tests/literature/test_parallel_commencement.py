"""Parallel commencement against successive versions (AST design table 6, version).

The design holds valid_from, valid_to (derived from the first day of the next version when
not stated), applies_raw / applies_from / applies_to, purpose_raw and date_basis.

Literature:
- G. Governatori, A. Rotolo, R. Riveret, M. Palmirani, G. Sartor, "Variants of temporal
  defeasible logic for modelling norm modifications", ICAIL 2007, ACM, pp. 155-159,
  doi:10.1145/1276318.1276347: a norm has separate times of force (it belongs to the
  system), efficacy (it produces effects) and applicability (the facts it governs);
  retroactive efficacy is a modification of its own, not an error.
- M. Palmirani, R. Brighi, "Time model for managing the dynamic of normative system",
  EGOV 2006, LNCS 4084, pp. 207-218: parts of one act can enter into force on different
  dates; these intervals run in parallel and are not a sequence of versions.
- OASIS LegalDocML Akoma Ntoso 1.0 (2018), lifecycle / eventRef and temporalData /
  timeInterval (refers, start, end): a period attaches to the element it governs.
- legislation.gov.uk CLML schema, ukm:ComingIntoForce / ukm:DateTime: several dates for one
  instrument, with no statement of which parts each covers.

Measured (EXP-30231, p1-uk gen7): 815 instruments carry 2-7 ComingIntoForce dates (1,716
rows, all ext.parts_unstated); 140 of 165 multi-date documents in 8 shards carry words of
split commencement; a "valid_to = next start" rule would wrongly close 888 rows; effect or
applicability scope wording in 1,380 of 11,610 documents, applies_raw held in 0; 12
instruments in force before they were made (FLAG-30133, risk; operational stage, not B1).
"""
import importlib
import re
from types import SimpleNamespace as NS

import pytest


def derive_valid_to(rows):
    """Reference model: close a version at the start of the next one, but only for
    successive versions. Rows of one subject marked parallel (or parts_unstated) are
    parallel commencement of parts and keep valid_to open. Returns new dicts."""
    out = [dict(r) for r in rows]
    by = {}
    for r in out:
        x = r.get("ext") or {}
        if x.get("parts_unstated") or x.get("commencement") == "parallel":
            continue
        if r.get("assertion") != "in_force" or r.get("valid_to"):
            continue
        by.setdefault(r["subject"], []).append(r)
    for rs in by.values():
        rs.sort(key=lambda r: r["valid_from"])
        for a, b in zip(rs, rs[1:]):
            if b["valid_from"] > a["valid_from"]:
                a["valid_to"] = b["valid_from"]
    return out


def classify_time(made, valid_from):
    """Force before the act was made is retroactive efficacy (or a date slip), to be kept
    and marked, never rejected."""
    return "retroactive" if valid_from < made else "prospective"


def _v(subject, d, **x):
    return {"subject": subject, "assertion": "in_force", "valid_from": d,
            "ext": dict({"native": "ComingIntoForce"}, **x)}


def test_parallel_rows_keep_valid_to_open():
    # uksi/2025/841: whole instrument 2025-09-01, regulation 4(3)(d) 2027-01-01.
    rows = [_v("w:gb/uksi/2025/841", "2025-09-01", parts_unstated=True),
            _v("w:gb/uksi/2025/841", "2027-01-01", parts_unstated=True)]
    assert [r.get("valid_to") for r in derive_valid_to(rows)] == [None, None]


def test_successive_versions_are_closed():
    rows = [{"subject": "s", "assertion": "in_force", "valid_from": "2020-01-01", "ext": {}},
            {"subject": "s", "assertion": "in_force", "valid_from": "2022-04-06", "ext": {}}]
    got = derive_valid_to(rows)
    assert got[0]["valid_to"] == "2022-04-06" and got[1].get("valid_to") is None


def test_out_of_order_rows_are_sorted_before_closing():
    rows = [{"subject": "s", "assertion": "in_force", "valid_from": "2022-04-06", "ext": {}},
            {"subject": "s", "assertion": "in_force", "valid_from": "2020-01-01", "ext": {}}]
    got = {r["valid_from"]: r.get("valid_to") for r in derive_valid_to(rows)}
    assert got == {"2020-01-01": "2022-04-06", "2022-04-06": None}


def test_retroactive_force_is_kept_and_marked():
    # uksi/2005/336: "shall have effect from the first day of January 2005", made 2005-02-15.
    assert classify_time("2005-02-15", "2005-01-01") == "retroactive"
    assert classify_time("2016-12-15", "2016-12-16") == "prospective"


def test_applicability_interval_is_separate_from_force():
    # A rule in force from 2007-04-06 that applies to tax years 2007-08 and later: the
    # applies interval is not the force interval and must not move valid_from.
    row = {"subject": "s", "assertion": "in_force", "valid_from": "2007-03-20",
           "applies_raw": "has effect for the tax year 2007-08 and subsequent tax years",
           "applies_from": "2007-04-06", "ext": {}}
    got = derive_valid_to([row])[0]
    assert got["valid_from"] == "2007-03-20" and got["applies_from"] == "2007-04-06"


# Words of split commencement in several drafting traditions (EXP-30231 transfers).
SPLIT = [
    re.compile(r"\bsubject to (?:paragraphs?|regulations?|articles?|sections?) \(?\d+\)?[^.;]{0,40}"
               r"(?:come|comes) into (?:force|operation)", re.I),
    re.compile(r"\b(?:regulations?|articles?|rules?|paragraphs?|sections?|schedules?|parts?) "
               r"(?!\d{4}\b)\d{1,3}[A-Z]?(?:\(\d+\))?(?:\([a-z]\))?(?:(?!\d{4})[^.;]){0,50}"
               r"(?:come|comes) into (?:force|operation) on", re.I),
    re.compile(r"\bfor (?:all )?(?:other|remaining) purposes\b|\bexcept for the purposes of\b", re.I),
    re.compile(r"ただし、[^。]{0,80}の規定は、[^。]{0,60}から施行する"),
    re.compile(r"z wyjątkiem (?:art\.|§|ust\.)[^.]{0,80}któr\w* wchod(?:zi|zą) w życie", re.I),
    re.compile(r"§[^.]{0,40}jõustu(?:b|vad)\s+\d", re.I),
]


def split_commencement(text):
    return any(rx.search(text) for rx in SPLIT)


POSITIVE = [
    "These Regulations may be cited as the X Regulations 2025 and, subject to paragraph (2), "
    "come into force on 1st September 2025.",
    "Regulation 4(3)(d) comes into force on 1st January 2027.",
    "Section 120(2) comes into force on 1 February 2013 for the purpose of making regulations, "
    "and for all other purposes on 1 April 2013.",
    "この法律は、公布の日から施行する。ただし、第三条の規定は、令和七年四月一日から施行する。",
    "Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia, z wyjątkiem art. 5, który "
    "wchodzi w życie z dniem 1 stycznia 2026 r.",
    "Käesoleva seaduse § 12 jõustub 1. jaanuaril 2026. aastal.",
]
NEGATIVE = [
    "These Regulations come into force on the day after the day on which they are made.",
    "This Order comes into force on 24th July 2025.",
    "この法律は、公布の日から施行する。",
    "Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia.",
]


@pytest.mark.parametrize("text", POSITIVE)
def test_split_words_found(text):
    assert split_commencement(text)


@pytest.mark.parametrize("text", NEGATIVE)
def test_single_commencement_not_split(text):
    assert not split_commencement(text)


def _clml_dates():
    try:
        mod = importlib.import_module("compiler.frontends.clml.meta")
    except Exception:
        pytest.skip("no clml.meta on this base")
    fn = getattr(mod, "dates", None)
    if not callable(fn):
        pytest.skip("clml.meta has no dates()")
    return fn


UKM = "http://www.legislation.gov.uk/namespaces/metadata"


def _metadata(days):
    """Minimal element list as clml.meta.dates() reads it: Metadata > ComingIntoForce > DateTime."""
    # ns: the namespace URI each element is bound to (clml 189a34c9 matches vocabulary by binding)
    els = [NS(name="Metadata", qname="ukm:Metadata", ns=UKM, attrs={}, parent=-1, children=[1], start=0, end=900),
           NS(name="ComingIntoForce", qname="ukm:ComingIntoForce", ns=UKM, attrs={}, parent=0,
              children=list(range(2, 2 + len(days))), start=10, end=800)]
    for i, d in enumerate(days):
        els.append(NS(name="DateTime", qname="ukm:DateTime", ns=UKM, attrs={"Date": d}, parent=1, children=[],
                      start=20 + 40 * i, end=50 + 40 * i))
    return els


def test_clml_marks_several_dates_parts_unstated():
    _, ve, _ = _clml_dates()(_metadata(["2025-09-01", "2027-01-01"]), "sha", "w:gb/uksi/2025/841", "2026-12-01")
    assert len(ve) == 2 and all((r.get("ext") or {}).get("parts_unstated") for r in ve)
    assert all(r.get("valid_to") is None for r in ve)


@pytest.mark.xfail(strict=True, reason="FLAG-30133: parallel commencement rows are not marked or ordered")
def test_clml_parallel_rows_marked_and_ordered():
    _, ve, _ = _clml_dates()(_metadata(["2027-01-01", "2025-09-01", "2025-09-01"]), "sha", "s", "2026-12-01")
    assert [r["valid_from"] for r in ve] == ["2025-09-01", "2027-01-01"]
    assert all((r.get("ext") or {}).get("commencement") == "parallel" for r in ve)


# EXP-30232: the pattern transfers to EE, PL, JP and EU. Sentences are from held provisions
# (store blob ids given); split detector precision on a seeded hand-read sample: 38/40.
SPLIT_EU = [
    # EE: "välja arvatud ... mis jõustub" (the EXP-30231 pattern needed a § before jõustub)
    re.compile(r"välja arvatud[^.]{0,120}jõustu(?:b|vad)", re.I),
    # JP: "ただし、...改正規定は、...から施行する" (the EXP-30231 pattern needed の規定は)
    re.compile(r"施行する。ただし、[^。]{0,120}規定(?:は|については)、[^。]{0,80}から施行する"),
    re.compile(r"\b(?:Article|Articles|point|points|paragraph)\s+[^.;]{0,80}shall apply (?:as )?from", re.I),
    re.compile(r"\bHowever,[^.;]{0,80}shall apply (?:as )?from", re.I),
]
TRANSFER_POSITIVE = [
    # EE c3fb5d806ced
    "Käesolev seadus jõustub Riigi Teatajas avaldamisele järgneval päeval, välja arvatud käesoleva "
    "seaduse paragrahv 3, mis jõustub 1995. aasta 1. juulil.",
    # EE d308fa09d08b
    "Käesoleva seaduse § 32 jõustub 2007. aasta 1. jaanuaril.",
    # PL 91cb78b8fd93
    "Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia, z wyjątkiem art. 9 i 10, które "
    "wchodzą w życie z dniem 1 czerwca 2005 r.",
    # PL c1fc96e1c5cb
    "Rozporządzenie wchodzi w życie z dniem następującym po dniu ogłoszenia, z wyjątkiem § 1 pkt 2, "
    "który wchodzi w życie z dniem 1 września 2024 r.",
    # JP ff9d3ac6e61c
    "この省令は、昭和五十七年六月一日から施行する。ただし、第二十八条の三第一項の改正規定は、"
    "昭和五十七年二月一日から施行する。",
    # EU 4d45fb72df05
    "Article 1, point (65), shall apply from 11 May 2026 and Article 1, points (44)(b) and (c), "
    "shall apply from 12 May 2028.",
    # EU a275e0937517
    "This Decision shall apply from 1 January 2021. However, Article 3(1) and (2) shall apply from "
    "its entry into force.",
]
TRANSFER_NEGATIVE = [
    "Käesolev seadus jõustub 2008. aasta 1. juulil.",
    "Rozporządzenie wchodzi w życie z dniem następującym po dniu ogłoszenia.",
    "この省令は、公布の日から施行する。",
    "This Regulation shall enter into force on the twentieth day following that of its publication.",
    # EU 7ad0bc801287: a rule applied by analogy is not a commencement (false hit of a loose pattern)
    "Articles 37 and 38 of the Staff Regulations shall apply by analogy to the temporary staff.",
]


def split_any(text):
    return split_commencement(text) or any(rx.search(text) for rx in SPLIT_EU)


@pytest.mark.parametrize("text", TRANSFER_POSITIVE)
def test_transfer_split_found(text):
    assert split_any(text)


@pytest.mark.parametrize("text", TRANSFER_NEGATIVE)
def test_transfer_single_not_split(text):
    assert not split_any(text)


def times_of(text):
    """Force and application as separate times (Governatori et al. 2007; AKN timeInterval refersTo)."""
    force = re.search(r"shall enter into force on ([^.]+?)(?: following|\.|$)", text)
    appl = re.search(r"shall apply (?:as )?from ([^.]+)", text)
    return {"force": force and force.group(1), "application": appl and appl.group(1)}


def test_eu_force_and_application_kept_apart():
    t = ("This Regulation shall enter into force on the twentieth day following that of its "
         "publication in the Official Journal of the European Union. It shall apply from 1 April 2016.")
    got = times_of(t)
    assert got["force"] and got["application"] == "1 April 2016"
    assert got["force"] != got["application"]


@pytest.mark.xfail(strict=True, reason="FLAG-30134: no frontend emits part-scoped commencement or application events")
def test_part_scoped_commencement_events():
    """Proposed interface: compiler.frontends.common.commencement.parts(text, lang) -> list of
    {"kind": "force" | "application", "scope": cited parts as written, "date_raw": as written}."""
    mod = importlib.import_module("compiler.frontends.common.commencement")
    rows = mod.parts(TRANSFER_POSITIVE[2], "pl")
    assert {"kind": "force", "scope": "art. 9 i 10", "date_raw": "1 czerwca 2005 r."} in rows
    rows = mod.parts(TRANSFER_POSITIVE[5], "en")
    assert [r["kind"] for r in rows] == ["application", "application"]
