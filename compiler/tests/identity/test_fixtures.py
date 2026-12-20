"""Step 0 acceptance on fixture files (fixtures/<case>.json, frozen rows in fixtures/<case>.rows.json).

A  Two clean runs give identical rows: each case is replayed in separate processes with different hash seeds and
   each output equals the frozen file byte for byte; so does a run with the provisions of every build reversed.
   The order of builds is part of the input (the registry mints in call order) and is not varied.
C  A simulated parser change (every tree built again from other node keys, in another order, and in the second
   test at other addresses) keeps every provision key whose words are unchanged and mints nothing. Control: other
   words at another address do get a new key, so the check can fail.
   Where a lineage event names an address that the parser change moved (cases renumbered and split), the event is
   read from the record of addresses (IDENTITY.md, annex A1); its controls and limits are in test_event_address.py.
"""
import json
import os
import pathlib
import subprocess
import sys

import pytest

from compiler.ids import manifest
from compiler.ids.canon import IdentityError
from compiler.ids.resolver import RESOLVER_VERSION

from .fixtures import run as R

ROOT = pathlib.Path(__file__).resolve().parents[3]
EVENT_CASES = ("renumbered", "split")


def moved(address):
    return "part:1/" + address.replace("p:_1", "p:_9")


def frozen(case):
    return (R.HERE / (case + ".rows.json")).read_bytes()


def keymap(rows):
    return {r["address"]: r["provision_key"] for r in rows if r["address"] is not None}


def process(case, seed, *more):
    env = dict(os.environ, PYTHONHASHSEED=str(seed), PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=os.pathsep.join([str(ROOT)] + [p for p in [os.environ.get("PYTHONPATH")] if p]))
    done = subprocess.run([sys.executable, "-m", "compiler.tests.identity.fixtures.run", case, *more], cwd=ROOT,
                          env=env, capture_output=True, timeout=120)
    assert done.returncode == 0, done.stderr.decode()[-400:]
    return done.stdout


def trees(case):
    """The last build of each tree (work, version, rendition), with the index of the rows that build returned."""
    last = {}
    for i, step in enumerate(s for s in R.load(case)["steps"] if s["op"] == "build"):
        last[(step["work"], step["version"], step.get("rendition"))] = (i, step)
    return sorted(last.values(), key=lambda pair: pair[0])


def parser_change(case, move=None, reword=None):
    """Replays the case, then builds each tree again as generation g9 the way another parser would give it."""
    world, rows = R.run(case)
    minted, out = len(world.reg.rows), []
    for i, step in trees(case):
        again = world.build(step, generation="g9", tree="parser-2/" + step["tree"], shift=100, flip=True,
                            move=move, reword=reword)
        out.append((keymap(rows[i]), keymap(again), again))
    return out, len(world.reg.rows) - minted


@pytest.mark.parametrize("case", R.CASES)
def test_a_two_clean_runs_give_identical_rows(case):
    first, second = process(case, 1), process(case, 4242)
    assert first == second == frozen(case)
    assert process(case, 7, "--flip") == frozen(case)          # the order of provisions inside a build
    assert R.text(case).encode("utf-8") == frozen(case)        # and in this process


@pytest.mark.parametrize("case", R.CASES)
def test_a_the_release_manifest_is_the_same_in_two_runs(case):
    generation = trees(case)[-1][1]["generation"]
    one, two = (manifest.build(generation, R.run(case)[0].blobs()) for _ in range(2))
    assert one == two and one["resolver_version"] == RESOLVER_VERSION
    manifest.check(one, R.run(case)[0].blobs(), None, None)


@pytest.mark.parametrize("case", R.CASES)
def test_c_a_parser_change_keeps_every_provision_key(case):
    out, minted = parser_change(case)
    for before, after, again in out:
        assert after == before and not any(r["outcome"] in ("new", "missing") for r in again)
    assert minted == 0


@pytest.mark.parametrize("case", R.CASES)
def test_c_a_parser_change_that_moves_every_node_keeps_every_provision_key(case):
    out, minted = parser_change(case, move=moved)
    for before, after, again in out:
        assert after == {moved(a): k for a, k in before.items()}
    assert minted == 0


@pytest.mark.parametrize("case", [c for c in R.CASES if c not in EVENT_CASES])
def test_c_control_other_words_at_another_address_get_a_new_key(case):
    target = trees(case)[-1][1]["items"][0][0]
    out, minted = parser_change(case, move=moved, reword={target: "other words"})
    for before, after, again in out:
        for address, key in before.items():
            assert (after[moved(address)] == key) == (address != target)
    assert minted >= 1


def test_registries_kept_apart_are_not_one_release():
    """Two registries started apart give the same tokens to different things. Their stores joined are refused:
    one release has one registry (flag 70278 was raised on keys minted per partition)."""
    a, b = (R.run(case)[0] for case in ("duplicate_sibling_label", "unlabelled_paragraph"))
    assert a.name == b.name and a.blobs()["occurrences"] != b.blobs()["occurrences"]
    with pytest.raises(IdentityError):
        manifest.build("g2", dict(a.blobs(), occurrences=a.blobs()["occurrences"] + b.blobs()["occurrences"]))
    with pytest.raises(IdentityError) as refusal:
        manifest.build("g2", {name: a.blobs()[name] + b.blobs()[name] for name in R.STORES})
    assert refusal.value.code == "registry_chain"


def facts(case):
    doc = json.loads(frozen(case))
    return doc["rows"], doc["stores"]


def at(rows):
    return {r["address"]: r for r in rows if r["address"] is not None}


def test_the_frozen_rows_say_what_each_case_requires():
    """Read from the frozen files alone, so a frozen mistake is not passed by comparing it with itself."""
    rows, _ = facts("same_day_correction")
    one, two = at(rows[0]), at(rows[1])
    assert keymap(rows[0]) == keymap(rows[1]) and one["art:2"]["pexpr"] != two["art:2"]["pexpr"]
    assert one["art:1"]["pexpr"] == two["art:1"]["pexpr"] and one["art:2"]["version"] != two["art:2"]["version"]
    rows, _ = facts("seven_identical_files")
    flat = [r for build in rows for r in build]
    assert len(flat) == 7 and len({r["provision_key"] for r in flat}) == 7 and len({r["work"] for r in flat}) == 7
    assert len({r["pexpr"] for r in flat}) == 1
    rows, _ = facts("two_forms")
    assert keymap(rows[0]) == keymap(rows[1]) and len(set(keymap(rows[0]).values())) == 3
    assert not {r["rendition"] for r in rows[0]} & {r["rendition"] for r in rows[1]}
    rows, _ = facts("renumbered")
    assert keymap(rows[1])["art:2a"] == keymap(rows[0])["art:2"] and "art:2" not in keymap(rows[1])
    assert at(rows[1])["art:2a"]["pexpr"] != at(rows[0])["art:2"]["pexpr"]
    rows, stores = facts("split")
    old, new = keymap(rows[0]), keymap(rows[1])
    assert new["art:3a"] != new["art:3b"] and not {new["art:3a"], new["art:3b"]} & set(old.values())
    assert any(old["art:3"] in line for line in stores["tombstones"]) and new["art:1"] == old["art:1"]
    rows, _ = facts("duplicate_sibling_label")
    first = at(rows[0])
    assert first["art:5~1"]["label"] == first["art:5~2"]["label"] == "5"
    assert first["art:5~1"]["provision_key"] != first["art:5~2"]["provision_key"]
    assert keymap(rows[0]) == keymap(rows[1])
    rows, _ = facts("unlabelled_paragraph")
    first = at(rows[0])
    assert first["art:1/p:_1"]["label"] is None and first["art:1/p:_2"]["label"] is None
    assert len(set(keymap(rows[0]).values())) == 3 and keymap(rows[0]) == keymap(rows[1])
