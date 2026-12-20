"""FLAG-20124/20125/20130/20131 (own cases beside the tester's test_edges_b/test_profile_b)."""
from compiler.frontends.taxast import importer as m


def test_cap_complete_payload_not_capped():
    text = "item " * 3999 + "value"
    assert not m.node_faults({"text": text, "refs": []}, "Section 3 " + text, set(), {})


def test_cap_repeated_tail_capped():
    text = "item " * 3999 + "value"
    assert "capped_payload" in m.node_faults({"text": text, "refs": []}, text + " plus " + text[-200:], set(), {})


def test_offset_types():
    for at, bad in ((1, False), (0, True), (-6, True), (True, True), (False, True), (1.0, True), (None, True)):
        n = {"text": "xArt 2.", "refs": [{"raw": "Art 2", "at": at}]}
        assert ("ref_at_wrong" in m.node_faults(n, None, set(), {})) is bad, at


def test_act_qualified_note_and_local_control():
    for words, noted in (("Section 15 of Act No. 1 of 2009", True), ("Section 15 of the Finance Act", True),
                         ("Section 15 of this Act", False), ("Section 15 and 16", False)):
        t = {}
        n = {"text": words, "refs": [{"raw": "Section 15", "to": "X/A/15", "at": 0, "resolved": True}]}
        assert not m.node_faults(n, words, {"X/A/15"}, t)
        assert any(x["ref_scope"] == "act_qualified" for x in t.get("notes", [])) is noted, words


def test_prefix_leaf_only_and_controls():
    n = {"text": "01 A 3%", "refs": []}
    assert "payload_prefix" in m.node_faults(n, "01 A 3%\n02 B 7%", set(), {})
    assert not m.node_faults(n, "01 A 3%\n02 B 7%", set(), {}, leaf=False)   # parent: children hold the rest
    assert not m.node_faults(n, "01 A 3% .", set(), {})                      # only signs follow
    assert not m.node_faults(n, "Note 01 A 3%", set(), {})                   # words before, none after
