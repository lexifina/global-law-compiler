"""Regressions for FLAG-10154 (range repeal) and FLAG-10155 (renumber subject)."""
from compiler.frontends.pl_prov.effects import extract


def test_repeal_range_keeps_both_endpoints_and_mode():
    e, = extract("uchyla się art. 4\u20136.")["effects"]
    assert e["action"] == "repeal"
    assert e["targets"] == [[("art.", "4-6")]]
    assert e["ranges"] == [{"component": "art.", "from": "4", "to": "6", "mode": "inclusive"}]


def test_repeal_list_with_range():
    e, = extract("uchyla się art. 4, 7-9 i 12.")["effects"]
    assert e["targets"] == [[("art.", "4,7-9,12")]]
    assert e["ranges"] == [{"component": "art.", "from": "7", "to": "9", "mode": "inclusive"}]


def test_renumber_old_subject_and_new_designation():
    t = "art. 4 otrzymuje oznaczenie art. 6."
    e, = extract(t)["effects"]
    assert e["action"] == "renumber"
    assert e["targets"] == [[("art.", "4")]]
    assert e["new_designation"] == [[("art.", "6")]]
    s, f = e["new_designation_span"]
    assert t[s:f] == "art. 6"
    assert t[e["action_span"][0]:e["action_span"][1]] == "otrzymuje oznaczenie"


def test_renumber_inherits_article():
    e, = extract("w art. 5 ust. 3 otrzymuje oznaczenie ust. 4")["effects"]
    assert e["targets"] == [[("art.", "5"), ("ust.", "3")]]
    assert e["new_designation"] == [[("art.", "5"), ("ust.", "4")]]


def test_instruction_inside_replacement_not_read():
    e, = extract("art. 3 otrzymuje brzmienie: \u201eArt. 3. uchyla si\u0119 art. 5.\u201d")["effects"]
    assert e["action"] == "substitute" and e["targets"] == [[("art.", "3")]]


def test_target_span_renumber_is_old_subject_only():
    t = "art. 4 otrzymuje oznaczenie art. 6."
    e, = extract(t)["effects"]
    s, f = e["target_span"]
    assert t[s:f] == "art. 4"


def test_target_span_range_repeal():
    t = "uchyla się art. 4\u20136."
    e, = extract(t)["effects"]
    s, f = e["target_span"]
    assert t[s:f] == "art. 4\u20136"
