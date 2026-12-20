"""The crosswalk (decisions C, R2): flags 10111, 20106, 20107, 20132, 20133, 40104 and the
rules of the two logs. Every refusal is checked by its code and leaves the log unchanged."""
import pytest

from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import ALIAS_FIELDS, OCC_FIELDS, Crosswalk, alias
from compiler.ids.registry import Registry
from compiler.ids.tombstone import tombstone

EV = {"text": "a" * 64, "start": 0, "end": 1}
BAD_DAYS = ("2025-02-29", "2025-02-30", "\u0662\u0660\u0662\u0664-\u0660\u0661-\u0660\u0661",
            "\u0966\u0967\u0968\u0969-01-01", "\u0e52\u0e50\u0e52\u0e54-01-01",
            "\u06f2\u06f0\u06f2\u06f4-01-01", "2024-02-29\n", "2024-2-29", 20240229, "")


def world():
    reg = Registry()
    w, v, v2, a, b, c = [reg.mint(k, "first_seen", "g") for k in
                         ("work", "expression", "expression", "provision", "provision", "provision")]
    return reg, Crosswalk(reg), w, v, v2, a, b, c


def code(fn, *a, **k):
    with pytest.raises(IdentityError) as e:
        fn(*a, **k)
    return e.value.code


def node(n, tree="tree"):
    return hashed_key("node", [tree, n])


def words(s):
    return hashed_key("pexpr", [s])


def occ(**kw):
    row = dict.fromkeys(OCC_FIELDS)
    row.update(flags=[], candidates=[], basis="first_seen")
    row.update(kw)
    return row


def new(w, v, key, n=1, text="words", gen="g", **kw):
    return occ(generation=gen, work=w, version=v, new_occurrence=node(n), address=str(n), pexpr=words(text),
               label=str(n), provision_key=key, outcome="new", **kw)


def step(prev, outcome, n, gen="g2", **kw):
    """A row of the next generation whose old side repeats `prev`."""
    row = occ(generation=gen, previous_generation=prev["generation"], work=prev["work"],
              from_version=prev["version"], version=prev["version"], old_occurrence=prev["new_occurrence"],
              old_address=prev["address"], old_pexpr=prev["pexpr"], new_occurrence=node(n, "tree2"),
              address=prev["address"], pexpr=prev["pexpr"], label=prev["label"],
              provision_key=prev["provision_key"], outcome=outcome, basis="same_words")
    row.update(kw)
    return row


def gone(prev, outcome, gen="g2"):
    return step(prev, outcome, 0, gen, new_occurrence=None, address=None, pexpr=None, label=None,
                basis="not_found")


# ---- aliases
@pytest.mark.parametrize("side", ["input", "output", "collection", "evidence"])
def test_10111_an_alias_cannot_be_redirected_after_it_is_added(side):
    reg, x, w, v, v2, a, b, c = world()
    ev = dict(EV)
    row = alias("pub", "s", "one", a, ev)
    out = x.add_alias(row)
    before = x.alias_snapshot()
    if side == "evidence":
        ev["start"] = 7
    else:
        {"input": row, "output": out, "collection": x.aliases[0]}[side]["target"] = b
    assert x.lookup("s", "one")["targets"] == [a]
    assert x.aliases[0]["evidence"] == EV and x.alias_snapshot() == before


@pytest.mark.parametrize("day", BAD_DAYS)
def test_20106_40104_a_day_is_a_real_day_in_ascii_digits(day):
    reg, x, w, v, v2, a, b, c = world()
    assert code(alias, "pub", "s", "1", a, dict(EV), valid_from=day) == "alias_date"
    assert code(alias, "pub", "s", "1", a, dict(EV), valid_to=day) == "alias_date"
    row = dict(alias("pub", "s", "1", a, dict(EV)), valid_from=day)
    assert code(x.add_alias, row) == "alias_date"
    x.add_alias(alias("pub", "s", "1", a, dict(EV), valid_from="2024-02-29", valid_to="2025-03-01"))
    assert code(x.lookup, "s", "1", day) == "alias_date"
    assert x.lookup("s", "1", "2024-02-29")["targets"] == [a] and len(x.aliases) == 1
    assert code(alias, "pub", "s", "1", a, dict(EV), valid_from="2025-01-02", valid_to="2025-01-01") == "alias_date"


def test_one_identifier_leads_to_one_key_on_a_day():
    reg, x, w, v, v2, a, b, c = world()
    x.add_alias(alias("pub", "s", "1", a, dict(EV), valid_to="2020-12-31"))
    x.add_alias(alias("pub", "s", "1", b, dict(EV), valid_from="2021-01-01"))
    x.add_alias(alias("pub", "s", "1", b, dict(EV), valid_from="2022-01-01"))      # the same key again
    before = x.alias_snapshot()
    for days in ({}, {"valid_from": "2020-06-01", "valid_to": "2021-06-01"},
                 {"valid_from": "2020-12-31", "valid_to": "2020-12-31"}, {"valid_from": "2030-01-01"}):
        assert code(x.add_alias, alias("pub", "s", "1", c, dict(EV), **days)) == "alias_two_targets"
    assert x.alias_snapshot() == before
    assert x.lookup("s", "1", "2020-12-31") == {"outcome": "resolved", "targets": [a], "retired": []}
    assert x.lookup("s", "1", "2021-01-01")["targets"] == [b]
    assert x.lookup("s", "1") == {"outcome": "ambiguous", "targets": sorted([a, b]), "retired": []}
    assert x.lookup("s", "2") == {"outcome": "missing", "targets": [], "retired": []}
    assert x.lookup("t", "1")["outcome"] == "missing"
    assert code(x.lookup, "", "1") == "alias_field" and code(x.lookup, "s", "") == "alias_field"


def test_a_shared_identifier_gives_every_target_and_is_ambiguous():
    reg, x, w, v, v2, a, b, c = world()
    x.add_alias(alias("court", "docket", "1/20", a, dict(EV), shared=True))
    x.add_alias(alias("court", "docket", "1/20", b, dict(EV), shared=True))
    assert x.lookup("docket", "1/20") == {"outcome": "ambiguous", "targets": sorted([a, b]), "retired": []}
    assert code(x.add_alias, alias("court", "docket", "1/20", c, dict(EV))) == "alias_two_targets"
    x.add_alias(alias("court", "docket", "2/20", a, dict(EV)))
    assert code(x.add_alias, alias("court", "docket", "2/20", b, dict(EV), shared=True)) == "alias_two_targets"
    assert len(x.aliases) == 3


@pytest.mark.parametrize("change, want", [
    ({"issuer": ""}, "alias_field"), ({"scheme": None}, "alias_field"), ({"value": ""}, "alias_field"),
    ({"value": 7}, "alias_field"), ({"target": "p:1"}, "alias_field"), ({"target": None}, "alias_field"),
    ({"evidence": None}, "alias_no_evidence"), ({"evidence": {}}, "alias_no_evidence"),
    ({"evidence": {"text": "a" * 64, "start": 3, "end": 3}}, "alias_no_evidence"),
    ({"evidence": {"review": "r1"}}, "alias_no_evidence"), ({"well_formed": 1}, "alias_field"),
    ({"shared": None}, "alias_field"), ({"extra": 1}, "alias_field"), ({"valid_from": 1.5}, "alias_field"),
    ({"valid_from": "2021-01-02", "valid_to": "2021-01-01"}, "alias_date")])
def test_a_bad_alias_row_is_refused_and_nothing_is_stored(change, want):
    reg, x, w, v, v2, a, b, c = world()
    assert code(x.add_alias, dict(alias("pub", "s", "1", a, dict(EV)), **change)) == want
    short = alias("pub", "s", "1", a, dict(EV))
    del short["shared"]
    assert code(x.add_alias, short) == "alias_field" and code(x.add_alias, [short]) == "alias_field"
    assert x.aliases == [] and x.alias_snapshot() == b""


def test_an_alias_leads_only_to_a_registered_key():
    reg, x, w, v, v2, a, b, c = world()
    other = Registry()
    far = [other.mint("provision", "first_seen", "g") for _ in range(9)][-1]
    assert code(x.add_alias, alias("pub", "s", "1", far, dict(EV))) == "unregistered_key"
    assert x.aliases == []
    for k in (w, v, a):
        x.add_alias(alias("pub", "s", "id of " + k, k, dict(EV)))
    assert [r["target"] for r in x.aliases] == [w, v, a]


def test_the_same_alias_twice_is_one_row_and_a_value_is_matched_in_nfc_only():
    reg, x, w, v, v2, a, b, c = world()
    printed = "Loi n\u00b0 1 cafe\u0301"                    # as published: e and a combining accent
    row = alias("pub", "s", printed, a, dict(EV), well_formed=False)
    x.add_alias(row)
    x.add_alias(dict(row))
    assert len(x.aliases) == 1 and x.aliases[0]["value"] == printed and x.aliases[0]["well_formed"] is False
    assert x.lookup("s", "Loi n\u00b0 1 caf\u00e9")["targets"] == [a] and x.lookup("s", printed)["targets"] == [a]
    assert x.lookup("s", "loi n\u00b0 1 caf\u00e9")["outcome"] == "missing"         # no case folding
    assert x.lookup("s", "Loi n\u00b0 1  caf\u00e9")["outcome"] == "missing"        # no spacing rule
    assert code(x.add_alias, alias("pub", "s", "Loi n\u00b0 1 caf\u00e9", b, dict(EV))) == "alias_two_targets"


def test_a_retired_target_still_resolves_and_is_shown_as_retired():
    reg, x, w, v, v2, a, b, c = world()
    x.add_alias(alias("pub", "s", "1", a, dict(EV)))
    reg.retire(a, hashed_key("tombstone", ["x"]), "g2")
    assert x.lookup("s", "1") == {"outcome": "resolved", "targets": [a], "retired": [a]}
    x.add_alias(alias("pub", "s", "old", a, dict(EV)))      # an old identifier of a retired key
    assert x.lookup("s", "old")["retired"] == [a] and len(x.aliases) == 2


# ---- occurrence rows
def amb(w, v, cands, n=1, text="words", gen="g"):
    return occ(generation=gen, work=w, version=v, new_occurrence=node(n), address=str(n), pexpr=words(text),
               label=str(n), outcome="ambiguous", candidates=sorted(cands), basis="same_words")


@pytest.mark.parametrize("change", [
    lambda r, w, v, a: r.update(work=v, version=w),
    lambda r, w, v, a: r.update(new_occurrence=r["pexpr"], pexpr=r["new_occurrence"]),
    lambda r, w, v, a: r.update(version=a),
    lambda r, w, v, a: r.update(work=a),
    lambda r, w, v, a: r.update(provision_key=w),
    lambda r, w, v, a: r.update(pexpr="e:" + "0" * 63),
    lambda r, w, v, a: r.update(new_occurrence=r["new_occurrence"].upper()),
    lambda r, w, v, a: r.update(rendition=r["pexpr"]),
    lambda r, w, v, a: r.update(from_version=a)])
def test_20132_each_key_is_of_its_own_kind(change):
    reg, x, w, v, v2, a, b, c = world()
    row = new(w, v, a)
    change(row, w, v, a)
    assert code(x.add_occurrence, row) == "crosswalk_row"
    first = x.add_occurrence(new(w, v, a))
    for bad in ({"old_occurrence": first["pexpr"], "old_pexpr": first["new_occurrence"]}, {"from_version": w},
                {"from_version": None}, {"previous_generation": None}, {"previous_generation": "two words"}):
        assert code(x.add_occurrence, step(first, "kept", 1, **bad)) == "crosswalk_row"
    assert len(x.occurrences) == 1


def test_a_row_cites_only_registered_keys_of_the_right_kind():
    reg, x, w, v, v2, a, b, c = world()
    other = Registry()
    far = {k: [other.mint(k, "first_seen", "g") for _ in range(9)][-1] for k in ("work", "expression", "provision")}
    for bad in (new(far["work"], v, a), new(w, far["expression"], a), new(w, v, far["provision"]),
                amb(w, v, [a, far["provision"]])):
        assert code(x.add_occurrence, bad) == "unregistered_key"
    first = x.add_occurrence(new(w, v, a))
    assert code(x.add_occurrence, step(first, "kept", 1, from_version=far["expression"])) == "unregistered_key"
    assert len(x.occurrences) == 1


@pytest.mark.parametrize("side", ["input", "output", "generation", "occurrences", "sightings"])
def test_20133_a_row_cannot_be_changed_after_it_is_added(side):
    reg, x, w, v, v2, a, b, c = world()
    row = new(w, v, a)
    out = x.add_occurrence(row)
    before = x.snapshot()
    held = {"input": row, "output": out, "generation": x.generation("g")[0], "occurrences": x.occurrences[0],
            "sightings": x.sightings(w, v)[a]}[side]
    held.update(provision_key=b, address="9", pexpr=words("other"))
    held.setdefault("flags", []).append("edited")
    assert list(x.sightings(w, v)) == [a] and x.sightings(w, v)[a]["address"] == "1"
    assert x.snapshot() == before and x.occurrences[0]["flags"] == [] and x.generation("g")[0]["address"] == "1"


def test_20106_one_occurrence_has_one_row_in_a_generation():
    reg, x, w, v, v2, a, b, c = world()
    x.add_occurrence(new(w, v, a))
    before = x.snapshot()
    assert code(x.add_occurrence, new(w, v, b)) == "crosswalk_conflict"             # under another key
    assert code(x.add_occurrence, amb(w, v, [b, c])) == "crosswalk_conflict"        # or as ambiguous
    assert code(x.add_occurrence, new(w, v, a, 2)) == "crosswalk_conflict"          # a key bound twice in a tree
    assert code(x.add_occurrence, new(w, v2, b, 1)) == "crosswalk_conflict"         # a node in two trees
    assert x.snapshot() == before and list(x.sightings(w, v)) == [a]
    x.add_occurrence(new(w, v, a))                                                  # the same row again
    x.add_occurrence(new(w, v, b, 2))
    assert len(x.occurrences) == 2


def test_20140_generations_have_one_order_in_every_tree():
    reg, x, w, v, v2, a, b, c = world()
    w2 = reg.mint("work", "first_seen", "g")
    first, second = new(w, v, a, 1, "one", "g"), new(w, v, b, 2, "two", "h")
    for row in (first, second, step(first, "kept", 1, "h")):                        # g before h
        x.add_occurrence(row)
    before = x.snapshot()
    assert code(x.add_occurrence, step(second, "kept", 2, "g")) == "crosswalk_order"         # h before g
    assert code(x.add_occurrence, step(first, "kept", 3, "g")) == "crosswalk_order"          # g before g
    third = x.add_occurrence(step(second, "kept", 2, "i"))                                   # h before i
    assert code(x.add_occurrence, step(third, "kept", 5, "g")) == "crosswalk_order"          # i before g: a circle
    other = x.add_occurrence(new(w2, v2, c, 7, "three", "i"))
    assert code(x.add_occurrence, step(other, "kept", 8, "h")) == "crosswalk_order"          # in another tree too
    x.add_occurrence(step(first, "kept", 4, "i"))                                            # g before i: a skip
    x.add_occurrence(step(other, "kept", 8, "j"))
    assert len(x.occurrences) == len(before.splitlines()) + 4
    assert Crosswalk.from_blobs(reg, occurrences=x.snapshot()).snapshot() == x.snapshot()
    lines = x.snapshot().splitlines(keepends=True)
    circle = Crosswalk(reg)
    for row in (first, second, step(second, "kept", 2, "g")):
        circle.add_occurrence(row)
    assert code(Crosswalk.from_blobs, reg, occurrences=circle.snapshot()
                + b"".join(l for l in lines if b'"generation":"h"' in l and b'"kept"' in l)) == "crosswalk_order"
