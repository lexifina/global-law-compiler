from compiler.frontends.pdffam.migrate import classify


def _p(p, seg, nk, lab="1."):
    return (p, lab, ((("h", seg[0], seg[1]),)), nk)


def test_classify_binds_retires_and_adds():
    old = [_p("p:a", (0, 10), "n1"), _p("p:b", (10, 20), "n2"), _p("p:c", (20, 30), "n3"), _p("p:d", (30, 40), "n4")]
    new = [_p("p:a", (0, 10), "m1"), _p("p:b", (10, 25), "m2"), _p("p:x", (20, 30), "m3"), _p("p:y", (50, 60), "m5")]
    rows = list(classify(old, new))
    st = {(r["old_p"], r["status"]) for r in rows}
    assert ("p:a", "same_candidate_key") in st
    assert ("p:b", "same_candidate_key_span_changed") in st
    assert ("p:c", "same_span_new_key") in st
    assert ("p:d", "retired_parser_change") in st
    added = [r for r in rows if r["status"] == "added_parser_change"]
    assert [r["new_p_candidate"] for r in added] == ["p:y"]


def test_every_old_provision_has_a_row():
    old = [_p("p:%d" % i, (i, i + 1), "n%d" % i) for i in range(5)]
    rows = [r for r in classify(old, []) if r["old_p"]]
    assert len(rows) == 5 and all(r["status"] == "retired_parser_change" for r in rows)
