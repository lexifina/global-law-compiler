"""The lineage log (decision S4): flags 10107, 10108, 40111, 40112 and the event shapes."""
import pytest

from compiler.ids.canon import IdentityError, frozen
from compiler.ids.lineage import Lineage, event, event_key

EV = {"text": "a" * 64, "start": 0, "end": 5}
STEP = ("w", "v1", "v2")
BAD_DAYS = ("2025-02-29", "\u06f2\u06f0\u06f2\u06f4-02-29", "2024-02-29\n", "2024-2-29", 20240229, "")


def code(fn, *a, **k):
    with pytest.raises(IdentityError) as e:
        fn(*a, **k)
    return e.value.code


def ren(a="A", b="B", source="publisher_marks", confidence=None, supersedes=None, step=STEP, date=None):
    return event(*step, "renumbered", [a], [b], date, source, dict(EV), confidence, supersedes)


def cand(a="A", b="B", **k):
    return ren(a, b, source="text_comparison", confidence=1000, **k)


def test_10107_a_correction_stays_inside_its_step():
    r = ren()
    log = Lineage([r])
    assert code(log.add, cand(step=("w2", "v1", "v2"), supersedes=r["event_id"])) == "lineage_supersedes"
    assert code(log.add, ren("A", "C", step=("w", "v1", "v3"), supersedes=r["event_id"])) == "lineage_supersedes"
    assert code(log.add, cand(supersedes=r["event_id"])) == "lineage_supersedes"      # a candidate cancels nothing accepted
    assert code(log.add, ren("A", "C", supersedes="l:" + "0" * 64)) == "lineage_supersedes"   # not on record
    assert log.accepted(*STEP) == [r] and len(log.rows) == 1
    fix = log.add(ren("A", "C", supersedes=r["event_id"]))
    assert log.accepted(*STEP) == [fix] == [ren("A", "C", supersedes=r["event_id"])]
    assert code(log.add, ren("A", "D", supersedes=r["event_id"])) == "lineage_supersedes"     # corrected once only
    assert [x["event_id"] for x in log.rows] == [r["event_id"], fix["event_id"]]              # the old event stays
    for bad in ("l:" + "a" * 63, "x", 5, "l:" + "a" * 64 + "\n", "", "t:" + "a" * 64):
        assert code(ren, supersedes=bad) == "lineage_supersedes"


def test_10107_a_reader_settles_a_candidate():
    c = cand()
    log = Lineage([c])
    assert log.accepted(*STEP) == [] and log.candidates(*STEP) == [c]
    yes = log.add(event(*STEP, "renumbered", ["A"], ["B"], None, "reader_confirmed", {"review": "rv-1"}, None,
                        c["event_id"]))
    assert log.accepted(*STEP) == [yes] and log.candidates(*STEP) == []
    assert code(event, *STEP, "renumbered", ["A"], ["B"], None, "reader_confirmed", dict(EV)) == "lineage_no_evidence"


def test_10108_one_event_in_force_for_each_address():
    first = ren("A", "B")
    log = Lineage([first])
    assert code(log.add, ren("C", "B")) == "lineage_conflict"        # the same successor twice
    assert code(log.add, ren("A", "D")) == "lineage_conflict"        # the same predecessor twice
    assert code(Lineage, [ren("A", "B"), ren("C", "B")]) == "lineage_conflict"
    assert log.accepted(*STEP) == [first] and len(log.rows) == 1
    merged = log.add(event(*STEP, "merged", ["C", "A"], ["B"], None, "amending_act", dict(EV), None,
                           first["event_id"]))
    assert merged["predecessors"] == ["A", "C"] and log.accepted(*STEP) == [merged]
    log.add(ren("B", "E"))                 # the old B moves on: an address of the earlier version, no clash
    log.add(cand("A", "Z"))                # a candidate is not in force
    log.add(ren("A", "B", step=("w", "v2", "v3")))      # another step
    assert len(log.accepted(*STEP)) == 2 and len(log.candidates(*STEP)) == 1 and len(log.rows) == 5
    assert log.add(ren("B", "E")) == ren("B", "E") and len(log.rows) == 5      # the same row again adds nothing


def test_10108_a_conflict_planted_in_the_store_is_caught_on_read():
    log = Lineage([ren("A", "B")])
    other = Lineage([ren("C", "B")])
    log._rows.append(other._rows[0])
    log._ids[other.rows[0]["event_id"]] = 1
    log._by_step[STEP].append(1)
    assert code(log.accepted, *STEP) == "lineage_conflict"


def test_40111_the_log_keeps_its_own_rows():
    row = cand()
    log = Lineage([row])
    row["state"] = "accepted"                       # the caller's row is not the log's row
    assert log.accepted(*STEP) == [] and log.candidates(*STEP) == [cand()]
    forged = dict(cand(), state="accepted")
    assert code(Lineage().add, forged) == "lineage_changed"          # the key covers the state
    forged["event_id"] = "l:" + "0" * 64
    assert code(Lineage().add, forged) == "lineage_changed"
    forged["event_id"] = event_key(forged)
    assert code(Lineage().add, forged) == "lineage_state"          # even with a key that fits
    row = ren()
    log = Lineage([row])
    row["evidence"]["end"] = 0
    row["successors"][0] = "Z"
    assert log.accepted(*STEP) == [ren()]
    got = log.accepted(*STEP)
    got[0]["successors"][0] = "c"
    got[0]["evidence"]["start"] = 3
    log.rows[0]["predecessors"].append("Q")
    log.ids.clear()
    assert log.accepted(*STEP) == [ren()] == log.rows and log.ids == {ren()["event_id"]}
    for bad in (None, 5, "row", [], {}, dict(ren(), extra=1), {k: v for k, v in ren().items() if k != "date"},
                dict(ren(), evidence={"text": "a" * 64, "start": 0.0, "end": 5})):
        assert code(Lineage().add, bad) == "lineage_changed"
    assert code(Lineage, {ren()["event_id"]: ren()}) == "lineage_changed"      # a mapping is not a list of rows


def test_40111_the_event_takes_its_arguments_once():
    ev = dict(EV)
    pre, suc = ["A"], ["B"]
    row = event(*STEP, "renumbered", pre, suc, None, "publisher_marks", ev)
    ev["end"] = 0
    pre[0] = suc[0] = "Q"
    assert row == ren() and row["evidence"] == EV and row["evidence"] is not ev
    assert event(*STEP, "renumbered", iter(["A"]), iter(["B"]), None, "publisher_marks", dict(EV)) == ren()
    assert event(*STEP, "split", ["A"], iter(["C", "B"]), None, "publisher_marks", dict(EV))["successors"] == ["B", "C"]
    for bad in ({"A"}, {"A": 1}, "A", None, 5, [1], [""], ["A", "A"], [], ["A", "B"], ["A\ud800"]):
        assert code(event, *STEP, "renumbered", bad, ["B"], None, "publisher_marks", dict(EV)) == "lineage_shape"
        assert code(event, *STEP, "renumbered", ["B"], bad, None, "publisher_marks", dict(EV)) == "lineage_shape"


def test_40112_the_date_is_a_civil_day():
    assert ren(date="2024-02-29")["date"] == "2024-02-29" and ren()["date"] is None
    for bad in BAD_DAYS:
        assert code(ren, date=bad) == "lineage_date", bad
    assert code(Lineage().add, dict(ren(), date="2025-02-29")) in ("lineage_changed", "lineage_date")


def test_event_shapes_sources_and_evidence():
    mk = lambda rel, p, s: event(*STEP, rel, p, s, None, "amending_act", dict(EV))
    assert mk("split", ["A"], ["A", "B"])["relation"] == "split"          # one part may keep the old address
    assert mk("merged", ["B", "A"], ["A"])["predecessors"] == ["A", "B"]
    assert mk("moved", ["A"], ["B"])["state"] == "accepted"
    for rel, p, s in (("split", ["A"], ["B"]), ("merged", ["A"], ["B"]), ("renumbered", ["A"], ["A"]),
                      ("moved", ["A"], ["A"]), ("split", ["A", "B"], ["C", "D"]), ("merged", ["A", "B"], ["C", "D"])):
        assert code(mk, rel, p, s) == "lineage_shape", (rel, p, s)
    for rel in ("same", "removed", "replaced", "withdrawn", "unknown", None, 5, ["split"]):
        assert code(mk, rel, ["A"], ["B"]) == "lineage_relation", rel       # a repeal retires the key instead
    for src in ("guess", None, 5, ["publisher_marks"]):
        assert code(event, *STEP, "renumbered", ["A"], ["B"], None, src, dict(EV)) == "lineage_source"
    for conf in (None, True, 1.0, -1, 1001, "999"):
        assert code(ren, source="text_comparison", confidence=conf) == "lineage_confidence"
    assert code(ren, confidence=5) == "lineage_confidence"
    assert ren(source="text_comparison", confidence=0)["state"] == "candidate"
    ok = ({"scheme": "eli", "value": "x"}, {"scheme": "eli", "value": "x", "provision": "art 2"}, EV)
    for ev in ok:
        assert event(*STEP, "renumbered", ["A"], ["B"], None, "publisher_marks", ev)["evidence"] == ev
    for ev in (None, {}, {"text": "a" * 63, "start": 0, "end": 1}, {"text": "a" * 64, "start": 1, "end": 1},
               {"text": "a" * 64, "start": -1, "end": 1}, {"text": "a" * 64, "start": True, "end": 2},
               {"text": "a" * 64, "start": 0, "end": 1.0}, {"scheme": "", "value": "x"}, {"scheme": "eli", "value": 5},
               {"review": ""}, {"review": "r", "more": 1}, [("review", "r")], "review", {"review": "r"}):
        assert code(event, *STEP, "renumbered", ["A"], ["B"], None, "publisher_marks", ev) == "lineage_no_evidence", ev
    for bad in (("", "v1", "v2"), ("w", None, "v2"), ("w", "v1", 5), ("w", "v1", "v1"), ("w\ud800", "v1", "v2")):
        assert code(ren, step=bad) == "lineage_step", bad


def test_snapshot_round_trip_and_strict_reading():
    r = ren()
    log = Lineage([r, ren("C", "D", date="2024-02-29"), cand("E", "F")])
    blob = log.snapshot()
    again = Lineage.from_blob(blob)
    assert again.snapshot() == blob == Lineage(log.rows).snapshot() and again.rows == log.rows
    assert Lineage.from_blob(b"").rows == [] and Lineage().snapshot() == b""
    lines = blob.split(b"\n")[:-1]
    bad = (blob[:-1], blob + b"\n", lines[0] + b"\n" + lines[0] + b"\n", b" " + blob, blob.replace(b'"A"', b'"Q"', 1),
           b"[]\n", b"{}\n", b"\xff\n", blob.replace(b"candidate", b"accepted"))
    for b in bad:
        assert code(Lineage.from_blob, b) == "lineage_changed", b[:40]
    for b in (None, 5, "text"):
        assert code(Lineage.from_blob, b) == "lineage_changed"
    fix = ren("A", "Z", supersedes=r["event_id"])
    assert code(Lineage.from_blob, frozen(fix) + b"\n") == "lineage_supersedes"     # the corrected event is missing
