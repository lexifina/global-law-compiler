"""Check C where a lineage event names an address that a parser change moved (IDENTITY.md, annex A1).

An event names a provision by the address it had when the event was recorded. It is read at that address in the
present tree first; when no provision stands there now, it is the one provision key on record at that address in
that version. No key or several keys on record: refused, and no store changes. The event row is never rewritten.
"""
import pytest

from compiler.ids.canon import IdentityError
from compiler.ids.lineage import event

from .fixtures import run as R

CASES = ("renumbered", "split")
KEPT = ("registry", "aliases", "lineage", "tombstones")      # stores a rebuild must leave byte for byte


def moved(address):
    return "part:1/" + address


def replay(case, stop=None):
    """The world after the first `stop` steps of the fixture (all when None), its steps, the rows per build."""
    fixture, rows = R.load(case), []
    world = R.World(fixture)
    for step in fixture["steps"][:stop]:
        if step["op"] == "build":
            rows.append(world.build(step))
        else:
            world.event(step)
    return world, fixture["steps"], rows


def keys(rows):
    return {r["address"]: r["provision_key"] for r in rows if r["address"] is not None}


def refused(world, step, **how):
    """The build is refused as a lineage endpoint and leaves every store as it was."""
    before = world.blobs()
    with pytest.raises(IdentityError) as refusal:
        world.build(step, **how)
    assert refusal.value.code == "resolver_lineage" and world.blobs() == before
    return str(refusal.value)


def only_appended(before, after):
    assert all(after[name] == before[name] for name in KEPT)
    assert after["occurrences"].startswith(before["occurrences"]) and len(after["occurrences"]) > len(before["occurrences"])


@pytest.mark.parametrize("case", CASES)
def test_a_moved_event_address_is_read_from_the_record(case):
    world, steps, rows = replay(case)
    builds = [s for s in steps if s["op"] == "build"]
    before, minted = world.blobs(), len(world.reg.rows)
    for generation, move in (("g9", moved), ("g10", None)):          # every node moved, then moved back
        for step, first in zip(builds, rows):
            again = world.build(step, generation=generation, tree=generation + "/" + step["tree"], shift=100,
                                flip=True, move=move)
            assert keys(again) == {(move(a) if move else a): k for a, k in keys(first).items()}
            assert not any(r["outcome"] in ("new", "missing", "ambiguous", "retired") for r in again)
    only_appended(before, world.blobs())
    assert len(world.reg.rows) == minted                             # nothing minted twice, nothing lost


@pytest.mark.parametrize("case", CASES)
def test_control_an_address_never_on_record_is_refused(case):
    world, steps, _ = replay(case)
    last = [s for s in steps if s["op"] == "build"][-1]
    world.event(dict(steps[1], before=["art:8"], after=["art:9"] if steps[1]["relation"] == "renumbered"
                     else ["art:9", "art:9a"]))
    assert "endpoint" in refused(world, last, generation="g9", tree="parser-2", shift=100, move=moved)
    assert "endpoint" in refused(world, last, generation="g9", tree="parser-2", shift=100)


def test_control_two_keys_on_record_at_one_address_are_refused():
    world, steps, _ = replay("renumbered")
    v1, v2 = [s for s in steps if s["op"] == "build"]
    swap = {"art:2": "art:2x", "art:3": "art:2"}                     # another provision takes the named address,
    world.build(v1, generation="g9", tree="parser-2", shift=100, move=lambda a: swap.get(a, a))
    world.build(v1, generation="g10", tree="parser-3", shift=200, move=moved)     # then every node moves away
    assert len(world.x.seen_at(world.name["w"], world.name["v1"], "art:2")) == 2
    assert "endpoint" in refused(world, v2, generation="g10", tree="parser-3", shift=200, move=moved)


def test_control_another_provision_at_the_named_address_is_not_read_from_the_record():
    """The present tree is read first. Here it contradicts the words of the earlier build: refused, not guessed."""
    world, steps, rows = replay("renumbered")
    v2 = [s for s in steps if s["op"] == "build"][-1]
    assert world.x.seen_at(world.name["w"], world.name["v2"], "art:2a") == [keys(rows[0])["art:2"]]
    swap = {"art:2a": "art:2b", "art:3": "art:2a"}
    assert "conflicts" in refused(world, v2, generation="g9", tree="parser-2", shift=100,
                                  move=lambda a: swap.get(a, a))


@pytest.mark.parametrize("case", CASES)
def test_a_first_build_reads_a_moved_old_address_from_the_record(case):
    """The old version was built again with the named address moved, before the new version was first built.

    Only the address the event names is moved: a provision no event names is carried by its address alone, so the
    record does not repair it when its address moves between the two versions (annex A1, third limit).
    """
    plain, steps, rows = replay(case)
    world, _, _ = replay(case, stop=2)                               # the old version and the event only
    v1, v2 = [s for s in steps if s["op"] == "build"]
    named = steps[1]["before"][0]
    world.build(v1, generation="g9", tree="parser-2", shift=100, move=lambda a: a + "x" if a == named else a)
    again = world.build(dict(v2, generation="g10"))
    assert keys(again) == keys(rows[1])                              # the keys of the run without a parser change
    assert world.blobs()["tombstones"] == plain.blobs()["tombstones"]
    assert len(world.reg.rows) == len(plain.reg.rows)


@pytest.mark.parametrize("case", CASES)
def test_limit_the_new_side_of_a_first_build_has_no_record(case):
    """Nothing is on record for a version never built: a moved new address is refused, never guessed."""
    world, steps, _ = replay(case, stop=2)
    v2 = [s for s in steps if s["op"] == "build"][-1]
    assert "on record" in refused(world, v2, move=moved)
    assert keys(world.build(v2)) == keys(replay(case)[2][1])         # and the build as recorded still goes through
