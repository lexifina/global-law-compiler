"""FLAG-20258: an identifier carried by the citing decision and by another one never resolves to the other."""
import pytest

from compiler.frontends.p6courts import holdings as h

V = "20-12345"
B = V.encode()


def _tables(local_a, local_b="b"):
    dec = [dict(court_id="fr-cass", decision_id="fr-cass/a", tree_id="a",
                official_ids=[["docket", V]] if local_a else []),
           dict(court_id="fr-cass", decision_id="fr-cass/b", tree_id="b",
                official_ids=[["docket", V]] if local_b else [])]
    ref = dict(from_key="n", span=["s", 0, len(B)], cited_as="docket", resolution="ambiguous")
    return dict(decision=dec, node=[dict(node_key="n", tree_id="a")], reference=[ref]), ref


@pytest.mark.parametrize("cat", [None, "b", (("a", "", ""), ("b", "", ""))])
def test_shared_with_self_is_never_resolved(cat):
    t, ref = _tables(local_a=True)
    h.apply(t, {"s": B}, {"fr-cass": {B: cat}} if cat is not None else {})
    assert ref["resolution"] == "ambiguous" and not ref.get("target_decision")
    assert "fr-cass/b" in ref["candidates"] and ref["explanation"] == h.SHARED


def test_shared_only_in_catalogue():
    t, ref = _tables(local_a=False, local_b=False)
    h.apply(t, {"s": B}, {"fr-cass": {B: (("a", "", ""), ("b", "", ""))}})
    assert ref["resolution"] == "ambiguous" and not ref.get("target_decision")


def test_unique_other_still_resolves():
    t, ref = _tables(local_a=False)
    h.apply(t, {"s": B}, {})
    assert ref["resolution"] == "resolved" and ref["target_decision"] == "fr-cass/b"


def test_own_only_stays_own():
    t, ref = _tables(local_a=True, local_b=False)
    h.apply(t, {"s": B}, {})
    assert ref["explanation"] == h.OWN and not ref.get("target_decision")
