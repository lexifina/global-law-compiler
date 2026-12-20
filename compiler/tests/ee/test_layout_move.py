"""FLAG-10134: a layout record that moves a byte-identical blob is provenance only.
It does not advance legal succession; the moved text keeps its predecessor's date.
Planted inputs only (scored apart from held cases)."""
from ee_git import lineage as ln

P, OLD = "seadused/x/para-031.md", "x/para-031.md"


def _run(steps):
    commits, facts = [], {}
    for i, (kind, day, files, words, blob) in enumerate(steps):
        commits.append(dict(order=i, sha=str(i), subject="event", committed="2026-11-20",
                            trailers=[("Kind", kind), ("Version-valid-from", day)], files=files))
        for st, old, cur in files:
            if st != "D":
                facts[f"{i}:{old}"] = dict(ln.content("# § 31. Test\n" + words), blob=blob)
    return ln.build(commits, facts, planted=True)


def test_identical_move_keeps_date_and_next_change_is_asserted():
    rows = _run([("amendment", "2026-04-01", [("A", OLD, P)], "first", "b1"),
                 ("documentation", "2026-11-17", [("D", OLD, P), ("A", P, P)], "first", "b1"),
                 ("amendment", "2026-06-12", [("M", P, P)], "changed", "b2")])
    mv = [r for r in rows if r["revision"] == "1"]
    assert mv and all(r["relation"] == "same" for r in mv)
    assert all("byte-identical layout move" in r["note"] for r in mv)
    last = rows[-1]
    assert (last["from_date"], last["to_date"], last["relation"]) == ("2026-04-01", "2026-06-12", "text_changed")


def test_normalised_equal_but_different_bytes_is_not_identical():
    # same content key (NBSP and space normalise alike) but another blob: the move
    # is not byte-identical, so the record date is used and chronology holds it
    rows = _run([("amendment", "2026-04-01", [("A", OLD, P)], "first", "b1"),
                 ("documentation", "2026-11-17", [("D", OLD, P), ("A", P, P)], "first", "b1n"),
                 ("amendment", "2026-06-12", [("M", P, P)], "changed", "b2")])
    last = rows[-1]
    assert last["from_date"] == "2026-11-17" and last["relation"] == "unknown"
    assert not any("byte-identical" in (r["note"] or "") for r in rows)


def test_non_layout_move_advances_date():
    rows = _run([("amendment", "2026-04-01", [("A", OLD, P)], "first", "b1"),
                 ("amendment", "2026-05-01", [("D", OLD, P), ("A", P, P)], "first", "b1"),
                 ("amendment", "2026-06-12", [("M", P, P)], "changed", "b2")])
    assert rows[-1]["from_date"] == "2026-05-01"


def test_conflicting_predecessor_dates_leave_no_date():
    a, b = "seadused/x/para-001.md", "seadused/x/para-002.md"
    rows = _run([("amendment", "2026-01-01", [("A", "x/para-001.md", a)], "first", "b1"),
                 ("amendment", "2026-02-01", [("A", "x/para-002.md", b)], "first", "b1"),
                 ("documentation", "2026-11-17", [("D", "x/para-001.md", a), ("D", "x/para-002.md", b),
                                                  ("A", P, P)], "first", "b1"),
                 ("amendment", "2026-06-12", [("M", P, P)], "changed", "b2")])
    assert rows[-1]["from_date"] is None


def test_bytes_equal_kept_apart_from_normalised_relation():
    rows = _run([("amendment", "2026-04-01", [("A", OLD, P)], "first", "b1"),
                 ("amendment", "2026-05-01", [("M", P, P)], "first", "b1n"),
                 ("documentation", "2026-11-17", [("D", P, P), ("A", P, P)], "first", "b1n"),
                 ("amendment", "2026-06-12", [("M", P, P)], "changed", "b2")])
    m, mv, last = rows[1], rows[2], rows[3]
    assert (m["relation"], m["bytes_equal"]) == ("same", False)      # normalised equal only
    assert (mv["relation"], mv["bytes_equal"]) == ("same", True)
    assert (last["relation"], last["bytes_equal"], last["from_date"]) == ("text_changed", False, "2026-05-01")
    assert rows[0]["bytes_equal"] is None                              # no predecessor


def test_recurring_blob_on_unrelated_path_passes_no_date():
    # a contents page and a provision share one recurring blob ("# ."); the layout
    # record deletes the contents page and adds an unrelated provision: blob
    # equality counts only along a pairing, so the new path takes the record date
    toc, new = "seadused/x/preambul.md", "seadused/x/para-040.md"
    commits, facts = [], {}
    steps = [("amendment", "2026-01-01", [("A", "x/preambul.md", toc)]),
             ("documentation", "2026-11-17", [("D", "x/preambul.md", toc), ("A", new, new)])]
    for i, (kind, day, files) in enumerate(steps):
        commits.append(dict(order=i, sha=str(i), subject="event", committed="2026-11-20",
                            trailers=[("Kind", kind), ("Version-valid-from", day)], files=files))
        for st, old, cur in files:
            if st != "D":
                facts[f"{i}:{old}"] = dict(ln.content("# ."), blob="rec")
    commits.append(dict(order=2, sha="2", subject="event", committed="2026-11-20",
                        trailers=[("Kind", "amendment"), ("Version-valid-from", "2026-12-01")],
                        files=[("M", new, new)]))
    facts["2:" + new] = dict(ln.content("# § 40. Test\nchanged"), blob="b2")
    rows = ln.build(commits, facts, planted=True)
    assert not any("byte-identical" in (r["note"] or "") for r in rows)
    last = [r for r in rows if r["revision"] == "2"][-1]
    assert last["from_date"] == "2026-11-17"
