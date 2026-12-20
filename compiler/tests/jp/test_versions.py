"""Dated corrections stay separate records; recorded and corrected dates stay apart (P5)."""
from jp_git import versions as V

LAW = "131AC0000000014"


def commit(sha, kind, committed, authored=None, in_force="", corrects="", supersedes="", order=0):
    return dict(sha=sha * 40 if len(sha) == 1 else sha, parents="", authored=authored or committed,
                committed=committed, kind=kind, in_force=in_force, corrects=corrects,
                supersedes=supersedes, revision="", act_path=LAW + " act/1898/014", reason="r",
                source="", consolidated="", files=["act/1898/014/art-001.md"], subject="s", order=order)


def history():
    return [
        commit("a", "baseline", "2026-10-02T10:00:00Z", in_force="2016-04-01", order=0),
        commit("b", "day_law", "2026-10-02T11:00:00Z", in_force="2023-04-01", order=1),
        commit("c", "correction", "2026-11-20T09:00:00Z", corrects=f"{LAW} 2016-04-01..2023-03-31",
               supersedes="a" * 40, order=2),
        commit("d", "correction", "2026-11-21T09:00:00Z", corrects=f"{LAW} 2016-04-01..2023-03-31",
               supersedes="c" * 40, order=3),
        commit("e", "documentation", "2026-11-22T09:00:00Z", order=4),
    ]


def test_every_correction_is_its_own_record():
    C = history()
    T = V.build(C)
    corr = [v for v in T["version"] if v["record_kind"] == "correction"]
    assert len(corr) == 2 and len({v["revision"] for v in corr}) == 2
    assert {v["expression"] for v in corr}.isdisjoint({v["expression"] for v in T["version"]
                                                       if v["record_kind"] != "correction"})
    assert corr[1]["supersedes_record"] == "git:" + "c" * 40
    R = V.reconcile(C, T)
    assert R["sources"] == R["commits"] == 5 and R["sources_unique"]
    assert R["corrections_separate"] is True and R["quarantine"] == 0


def test_recorded_and_corrected_dates_apart():
    T = V.build(history())
    v = [v for v in T["version"] if v["record_kind"] == "correction"][0]
    assert v["valid_from"] == "2016-04-01" and v["valid_to"] == "2023-03-31"
    assert v["recorded_on"] == "2026-11-20T09:00:00Z" and v["date_basis"] == "commit_time"
    assert V.reconcile(history(), T)["corrections_dates_separate"] == 2


def test_backdated_commit_has_no_recorded_date():
    C = [commit("f", "baseline", "2016-04-01T00:00:00Z", in_force="2016-04-01")]
    v = V.build(C)["version"][0]
    assert v["recorded_on"] is None and v["date_basis"] == "commit_backdated"
    assert v["committed_raw"] == "2016-04-01T00:00:00Z"


def test_correction_of_other_law_quarantined():
    C = history()[:1] + [commit("g", "correction", "2026-11-20T09:00:00Z",
                                corrects="999AC0000000001 2016-04-01..", supersedes="a" * 40)]
    T = V.build(C)
    assert [q["reason"] for q in T["quarantine"]] == ["corrects_other_law"]


def test_supersedes_outside_history_quarantined():
    C = [commit("h", "correction", "2026-11-20T09:00:00Z", corrects=f"{LAW} 2016-04-01..",
                supersedes="9" * 40)]
    assert "supersedes_not_in_history" in [q["reason"] for q in V.build(C)["quarantine"]]


def test_documentation_has_source_but_no_version():
    T = V.build(history())
    assert any(s["record_kind"] == "documentation" for s in T["source"])
    assert all(v["record_kind"] != "documentation" for v in T["version"])


def test_withheld_correction_counted_in_reconcile():
    C = history() + [commit("i", "correction", "2026-11-23T09:00:00Z",
                            corrects=f"{LAW} 2024-02-30..", supersedes="a" * 40, order=5)]
    T = V.build(C)
    R = V.reconcile(C, T)
    assert R["corrections_withheld"] == 1 and R["corrections_separate"] is True
    assert any(s["revision"] == "i" * 40 for s in T["source"])     # source kept
    assert all(v["revision"] != "i" * 40 for v in T["version"])    # no version for it
