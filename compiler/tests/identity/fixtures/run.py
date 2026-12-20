"""Identity fixtures: one JSON file per hard case (input only) beside its frozen rows.

A fixture lists the keys to mint, in order, and then its steps: a build (one work, one version, its provisions as
address, words, label) or a lineage event. `run` replays it in a fresh world with compiler.ids only; `text` gives
canonical JSON: the five stores and the rows each build returned. The order of mints and of steps is part of the
input (the registry is append-only and mints in call order).

  python -m compiler.tests.identity.fixtures.run <case> [--flip]   print the rows (--flip: provisions reversed)
  python -m compiler.tests.identity.fixtures.run --freeze          write <case>.rows.json once, by hand; a test never does
"""
import argparse
import json
import pathlib
import sys

from compiler.ids.canon import hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones

HERE = pathlib.Path(__file__).resolve().parent
NOW = "2026-12-15T00:00:00Z"
CASES = ("same_day_correction", "seven_identical_files", "two_forms", "renumbered", "split",
         "duplicate_sibling_label", "unlabelled_paragraph")
STORES = ("registry", "aliases", "occurrences", "lineage", "tombstones")


def load(case):
    return json.loads((HERE / (case + ".json")).read_text(encoding="utf-8"))


def plain(v):
    """JSON's own types only: bytes as text, tuples as lists; anything else is refused, never printed by repr."""
    if isinstance(v, bytes):
        return v.decode("utf-8").splitlines()       # a store: its rows, one line each, exactly as stored
    if isinstance(v, dict):
        return {str(k): plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [plain(x) for x in v]
    if v is None or isinstance(v, (str, int)):
        return v
    raise TypeError("not a plain value: %r" % (v,))


def ordered(rows):
    return sorted((plain(r) for r in rows), key=lambda r: json.dumps(r, sort_keys=True))


class World:
    def __init__(self, fixture):
        self.reg = Registry()
        self.name = {name: self.reg.mint(kind, "first_seen", fixture["generation"]) for kind, name in fixture["mint"]}
        self.x, self.lin, self.tomb = Crosswalk(self.reg), Lineage(), Tombstones()

    def build(self, step, generation=None, tree=None, shift=0, flip=False, move=None, reword=None):
        """One build. tree and shift give other node keys, move another address, reword other words (by address)."""
        occs = [occurrence(hashed_key("node", [tree or step["tree"], i + 1 + shift]), move(a) if move else a,
                           hashed_key("pexpr", [(reword or {}).get(a, words)]), label)
                for i, (a, words, label) in enumerate(step["items"])]
        n, form = self.name, step.get("rendition")
        return resolve(self.reg, self.x, self.lin, self.tomb, generation or step["generation"], n[step["work"]],
                       n[step["version"]], None if form is None else hashed_key("rendition", [form]),
                       occs[::-1] if flip else occs, from_version=n.get(step.get("from_version")), observed_at=NOW)

    def event(self, step):
        n = self.name
        self.lin.add(event(n[step["work"]], n[step["from_version"]], n[step["version"]], step["relation"],
                           step["before"], step["after"], step["on"], step["basis"], step["evidence"]))

    def blobs(self):
        return dict(zip(STORES, (self.reg.snapshot(), self.x.alias_snapshot(), self.x.snapshot(),
                                 self.lin.snapshot(), self.tomb.snapshot())))

    def stores(self):
        return plain(self.blobs())


def run(case, flip=False):
    """Replays a fixture; returns the world and, per build, the rows it returned."""
    fixture, rows = load(case), []
    world = World(fixture)
    for step in fixture["steps"]:
        if step["op"] == "build":
            rows.append(ordered(world.build(step, flip=flip)))
        else:
            world.event(step)
    return world, rows


def text(case, flip=False):
    world, rows = run(case, flip)
    return json.dumps({"case": case, "stores": world.stores(), "rows": rows}, sort_keys=True, ensure_ascii=False,
                      indent=1) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("case", nargs="?", choices=CASES)
    p.add_argument("--flip", action="store_true")
    p.add_argument("--freeze", action="store_true")
    a = p.parse_args(argv)
    if a.freeze:
        for case in CASES:
            path = HERE / (case + ".rows.json")
            if path.exists():
                raise SystemExit("already frozen, not rewritten: " + path.name)
            path.write_text(text(case), encoding="utf-8")
        return 0
    if not a.case:
        p.error("a case is required")
    sys.stdout.write(text(a.case, a.flip))
    return 0


if __name__ == "__main__":
    sys.exit(main())
