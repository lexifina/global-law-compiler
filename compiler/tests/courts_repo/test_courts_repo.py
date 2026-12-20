"""Acceptance tests for the courts_repo front end (India High Courts, actfile layout) on synthetic texts.

Run with pytest, or as a script (exit 1 on a failure). Tree checks are the glcv verifier's own
(run_all, c04_determinism), never a self-comparison. Party names must be the published bytes."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all, c04_determinism  # noqa: E402

R.install()

FM = ('---\ncourt: "%s High Court"\nbench: "x"\ncnr: "ABCD010000012024"\ndecided: "2024-01-08"\n'
      'source: "eCourts judgments portal (judgments.ecourts.gov.in)"\npages: 1\n---\n\n# %s High Court, 1/2024, 2024-01-08\n\n')

ALL = FM % ("Allahabad", "Allahabad") + """Neutral Citation No. - 2024:AHC:1
Court No. - 14
Case :- CRIMINAL MISC. BAIL APPLICATION No. - 1 of 2024
Applicant :- Sumit Kumar
Opposite Party :- State Of U.P. Thru. Prin. Secy. Home Lko.
Counsel for Applicant :- Some Advocate
Counsel for Opposite Party :- G.A.
Hon'ble Some Judge,J.
1.Heard learned counsel for the applicant and perused the record.
2.The application is rejected.
"""

BOM = FM % ("Bombay", "Bombay") + """IN THE HIGH COURT OF JUDICATURE AT BOMBAY
WRIT PETITION NO. 12 OF 2024
Ramesh Shankar Patil ...Petitioner
V/s.
The State of Maharashtra & Ors. ...Respondents
Mr. A. B. Advocate for the Petitioner.
ORDER
1. Heard. Rule. The petition is allowed.
"""

DEL = FM % ("Delhi", "Delhi") + """IN THE HIGH COURT OF DELHI AT NEW DELHI
W.P.(C) 5/2024
M/S ALPHA TRADERS ..... Petitioner
Through: Mr. X, Advocate
versus
UNION OF INDIA ..... Respondent
JUDGMENT
1. The petition is dismissed.
"""

PAT = FM % ("Patna", "Patna") + """IN THE HIGH COURT OF JUDICATURE AT PATNA
Civil Writ Jurisdiction Case No.3 of 2024
......Petitioner/s
Versus
......Respondent/s
ORDER
Heard the parties.
"""

MAD = FM % ("Madras", "Madras") + """IN THE HIGH COURT OF JUDICATURE AT MADRAS
W.P.No.7 of 2024
K. Murugan
S/o Kandasamy, No.12, Gandhi Nagar, Salem District 636 001 .. Petitioner
Vs.
1.The District Collector,
Salem District .. Respondents
ORDER
The writ petition is closed.
"""

NOCUE = FM % ("Gauhati", "Gauhati") + "Some text without any cue line.\nMore text.\n"

COURT = {"ALL": "in-hc-allahabad", "BOM": "in-hc-bombay", "DEL": "in-hc-delhi", "PAT": "in-hc-patna",
         "MAD": "in-hc-madras", "NOCUE": "in-hc-gauhati"}
TEXTS = {"ALL": ALL, "BOM": BOM, "DEL": DEL, "PAT": PAT, "MAD": MAD, "NOCUE": NOCUE}


def rec(name, text):
    court = COURT[name]
    key = "x/2024/" + name.lower()
    return court, dict(decision_id=key, court_id=court, decided="2024-01-08",
                       _path="courts/high-courts/%s/%s.md" % (court[6:], key), _text=text)


def build(name, run="run-courts-repo-test"):
    court, r = rec(name, TEXTS[name])
    return CR.build_shard(court, [r], run)


def parties(b):
    return sorted((p["role"], p["name_raw"]) for p in b.rows("party"))


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


def test_every_fixture_passes_all_checks():
    for name in TEXTS:
        b, st = build(name)
        res, _ = run_all(b)
        assert not failed(res), (name, failed(res))
        assert st[0]["valid"] and st[0]["replay"], (name, st[0])


def test_allahabad_inline_roles_and_counsel_not_a_party():
    assert parties(build("ALL")[0]) == [("applicant", "Sumit Kumar"),
                                        ("respondent", "State Of U.P. Thru. Prin. Secy. Home Lko.")]


def test_bombay_dotted_after_header_and_separator():
    assert parties(build("BOM")[0]) == [("applicant", "Ramesh Shankar Patil"),
                                        ("respondent", "The State of Maharashtra & Ors.")]


def test_delhi_dotted_leaders():
    assert parties(build("DEL")[0]) == [("applicant", "M/S ALPHA TRADERS"), ("respondent", "UNION OF INDIA")]


def test_patna_role_without_name_is_no_party():
    assert parties(build("PAT")[0]) == []


def test_address_and_continuation_lines_are_no_party():
    # 'S/o ..., Salem District 636 001 .. Petitioner' is an address; 'Salem District .. Respondents' continues a block
    assert parties(build("MAD")[0]) == []


def test_names_are_the_published_bytes():
    for name in TEXTS:
        b, _ = build(name)
        for p in b.rows("party"):
            assert p["name_raw"].encode("utf-8") in TEXTS[name].encode("utf-8"), (name, p)


def test_no_cue_file_header_is_front_matter_and_heading():
    b, st = build("NOCUE")
    kinds = [n["kind"] for n in b.rows("node")] if "node" in b.tables else []
    assert st[0]["valid"], st[0]
    assert "reasoning" in kinds or "header" in kinds, kinds


def test_determinism_two_builds():
    for name in TEXTS:
        b1, _ = build(name, run="run-a")
        b2, _ = build(name, run="run-b")
        r = c04_determinism(b1, b2)
        assert r["ok"], (name, r["examples"][:3])


def test_key_is_the_whole_path_below_the_court():
    court, r = rec("ALL", ALL)
    assert R.record(court, r)["key"] == "x/2024/all"
    assert R.record(court, r)["path"] == "courts/high-courts/allahabad/x/2024/all.md"


def test_licence_and_retrieval_on_every_record():
    for name in TEXTS:
        court, r = rec(name, TEXTS[name])
        x = R.record(court, r)
        assert x["licence"] and x["commit"] == R.IN_COMMIT and x["retrieval_basis"], x


def test_judgement_spelling_is_a_cue():
    """FLAG-20216: the spelling JUDGEMENT (also spaced, ORAL / COMMON) is a judgment cue."""
    from courts_repo import rules_in
    for cue in ("JUDGEMENT", "J U D G E M E N T", "ORAL JUDGEMENT", "COMMON JUDGEMENT", "JUDGMENT", "J U D G M E N T"):
        src = (FM % ("Delhi", "Delhi") + "Some header line\n\n%s\n\n1. Reasons follow.\n" % cue).encode()
        assert rules_in.decision_type(src) == "judgment", cue
    for cue in ("ORDER", "ORAL ORDER"):
        src = (FM % ("Delhi", "Delhi") + "Some header line\n\n%s\n\n1. Reasons follow.\n" % cue).encode()
        assert rules_in.decision_type(src) == "order", cue
    src = (FM % ("Delhi", "Delhi") + "Some header line\n\nJUDGEMENTS ARE REPORTED\n\n1. Text.\n").encode()
    assert rules_in.decision_type(src) == "other"


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok  ", k)
            except AssertionError as e:
                bad += 1; print("FAIL", k, str(e)[:300])
    sys.exit(1 if bad else 0)
