"""Rules a release holds between its five stores (flags 30109, 10190, 10205, 70153, 70154).

Every refused case names its error code and is refused twice: by build, and by check on a
manifest sealed by hand over the same stores. Every rule has an accepted control."""
from hashlib import sha256

import pytest

from compiler.ids import manifest
from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry, mark
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones, tombstone

NOW = "2026-12-10T00:00:00Z"
COUNTED = (("alias", "aliases"), ("occurrence", "occurrences"), ("lineage", "lineage"), ("tombstone", "tombstones"))


class World:
    def __init__(self, works=2, versions=3):
        self.reg, self.lin, self.ts = Registry(), Lineage(), Tombstones()
        self.cw, self.n = Crosswalk(self.reg), 0
        self.works = [self.reg.mint("work", "first_seen", "g1") for _ in range(works)]
        self.versions = [self.reg.mint("expression", "first_seen", "g1") for _ in range(versions)]

    def see(self, work, version, *addresses, generation="g1"):
        items = []
        for a in addresses:
            self.n += 1
            items.append(occurrence(hashed_key("node", [self.n]), a, hashed_key("pexpr", ["same words"])))
        return resolve(self.reg, self.cw, self.lin, self.ts, generation, work, version, None, items, observed_at=NOW)

    def edge(self, work, start, end, old="art:1", new="art:2", candidate=False):
        how = ("text_comparison", {"text": "01" * 32, "start": 0, "end": 2}) if candidate else \
            ("reader_confirmed", {"review": "fixture"})
        return self.lin.add(event(work, start, end, "renumbered", [old], [new], "2020-01-01", *how,
                                  confidence=900 if candidate else None))

    def stores(self):
        return {"registry": self.reg.snapshot(), "aliases": self.cw.alias_snapshot(),
                "occurrences": self.cw.snapshot(), "lineage": self.lin.snapshot(), "tombstones": self.ts.snapshot()}


def sealed(stores, generation="g1"):
    """A manifest that describes `stores` exactly, made without build: only check can refuse it."""
    doc = dict(manifest.PINNED, resolver_version=manifest.RESOLVER_VERSION, generation=generation, previous=None)
    doc.update(mark(stores["registry"]))
    for name, store in COUNTED:
        doc[name + "_snapshot"], doc[name + "_rows"] = sha256(stores[store]).hexdigest(), stores[store].count(b"\n")
    doc["manifest_id"] = manifest.manifest_key(doc)
    return doc


def refused(code, stores, **kw):
    for call in (lambda: manifest.build("g1", stores, **kw), lambda: manifest.check(sealed(stores), stores, **kw)):
        with pytest.raises(IdentityError) as e:
            call()
        assert e.value.code == code


def accepted(stores, **kw):
    made = manifest.build("g1", stores, **kw)
    assert made == sealed(stores)
    manifest.check(made, stores, **kw)
    return made


# 30109: one expression key belongs to one work
@pytest.mark.parametrize("case", ["control", "occurrences", "edge_from", "edge_to", "two_edges", "prior"])
def test_expression_has_one_work(case):
    w = World()
    (a, b), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(b, x if case == "occurrences" else y, "art:1")
    if case in ("control", "two_edges"):
        w.edge(a, x, z)
    if case in ("edge_from", "edge_to", "two_edges"):
        w.edge(*{"edge_from": (a, y, z), "edge_to": (a, x, y), "two_edges": (b, y, z)}[case])
    if case == "prior":
        rows = w.cw.occurrences
        rows[-1]["from_version"] = x
        w.cw = Crosswalk(w.reg, occurrences=rows)
    if case == "control":
        assert accepted(w.stores())["occurrence_rows"] == 2
    else:
        refused("expression_two_works", w.stores())


@pytest.mark.parametrize("work, code", [(0, None), (1, "expression_two_works")])
def test_expression_has_one_work_across_releases(work, code):
    w = World()
    x, y, _ = w.versions
    w.see(w.works[0], x, "art:1")
    w.edge(w.works[0], x, y)
    first = w.stores()
    old = manifest.build("g1", first)
    w.see(w.works[work], y, "art:1", generation="g2")
    if code is None:
        assert manifest.build("g2", w.stores(), old, first)["previous"] == old["manifest_id"]
    else:
        with pytest.raises(IdentityError) as e:
            manifest.build("g2", w.stores(), old, first)
        assert e.value.code == code


# 10190: a tombstone of a minted key names a registered key of that kind; a repealed key is retired
def repeal(kind="provision", reason="repealed", mint=True, retire=True):
    reg = Registry()
    empty = reg.snapshot()
    key = reg.mint(kind, "first_seen", "g1")
    row = tombstone(key, kind, "2026-01-01", NOW, "amending_act", reason, "Act-2", True)
    if retire:
        reg.retire(key, row["tombstone_id"], "g2")
    stores = dict.fromkeys(manifest.STORES, b"")
    stores.update(registry=reg.snapshot() if mint else empty, tombstones=Tombstones([row]).snapshot())
    return stores


@pytest.mark.parametrize("kind", ["provision", "work", "expression"])
def test_tombstone_subject(kind):
    assert accepted(repeal(kind))["tombstone_rows"] == 1
    refused("unregistered_key", repeal(kind, mint=False))
    refused("repeal_not_retired", repeal(kind, retire=False))
    assert accepted(repeal(kind, reason="removed", retire=False))["registry_rows"] == 1


def test_tombstone_of_a_source_needs_no_key():
    row = tombstone("02" * 32, "source", "2021-01-01", NOW, "publisher", "publisher_removed", None, False)
    stores = dict.fromkeys(manifest.STORES, b"")
    stores.update(registry=Registry().snapshot(), tombstones=Tombstones([row]).snapshot())
    assert accepted(stores)["registry_rows"] == 0


# 10205: one provision key belongs to one work
def test_provision_has_one_work():
    w = World()
    w.see(w.works[0], w.versions[0], "art:1")
    w.see(w.works[1], w.versions[1], "art:1")
    stores = w.stores()
    accepted(stores)
    first, second = [r["provision_key"] for r in w.cw.occurrences]
    assert first != second and stores["occurrences"].count(second.encode()) == 1
    stores["occurrences"] = stores["occurrences"].replace(second.encode(), first.encode())
    refused("provision_two_works", stores)


# 70154: the accepted events in force never run in a circle between versions
@pytest.mark.parametrize("case, code", [("control", None), ("chain", None), ("candidate_back", None),
                                        ("back", "lineage_cycle"), ("three", "lineage_cycle")])
def test_lineage_has_no_cycle(case, code):
    w = World(works=1)
    (a,), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(a, y, "art:2")
    w.edge(a, x, y)
    if case in ("chain", "three"):
        w.edge(a, y, z, "art:2", "art:3")
    if case == "three":
        w.edge(a, z, x, "art:3", "art:1")
    if case in ("back", "candidate_back"):
        w.edge(a, y, x, "art:2", "art:1", candidate=case == "candidate_back")
    if code is None:
        assert accepted(w.stores())["lineage_rows"] == len(w.lin.rows)
    else:
        refused(code, w.stores())


# 70153: for a version declared complete, an accepted event in force names addresses on record
def closure(case):
    w = World(works=1)
    (a,), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(a, y, "art:2")
    if case == "future":
        w.edge(a, y, z, "art:2", "art:3")
    elif case == "corrected":
        wrong = w.edge(a, x, y, "art:1", "art:9")
        w.lin.add(event(a, x, y, "renumbered", ["art:1"], ["art:2"], "2020-01-01", "reader_confirmed",
                        {"review": "fixture"}, supersedes=wrong["event_id"]))
    else:
        old, new = {"gap_to": ("art:1", "art:9"), "gap_from": ("art:9", "art:2")}.get(case, ("art:1", "art:2"))
        w.edge(a, x, y, old, new, candidate=case == "candidate_gap")
    if case == "candidate_gap":
        w.edge(a, x, y, "art:1", "art:9", candidate=True)
    return w


@pytest.mark.parametrize("case, code", [("control", None), ("future", None), ("corrected", None),
                                        ("candidate_gap", None), ("gap_to", "lineage_endpoint_absent"),
                                        ("gap_from", "lineage_endpoint_absent")])
def test_endpoints_of_complete_versions(case, code):
    w = closure(case)
    stores = w.stores()
    whole = manifest.populated(stores)
    assert whole == sorted((w.works[0], v) for v in w.versions[:2])
    if code is None:
        assert accepted(stores, complete=whole) == accepted(stores)
    else:
        refused(code, stores, complete=whole)


def test_open_view_declares_nothing_and_is_not_checked():
    """The limit of the rule, stated: without a declaration an absent endpoint is published."""
    w = closure("gap_to")
    assert accepted(w.stores())["lineage_rows"] == 1
    half = [(w.works[0], w.versions[0])]
    assert accepted(w.stores(), complete=half)["lineage_rows"] == 1
    refused("lineage_endpoint_absent", w.stores(), complete=[(w.works[0], w.versions[1])])


def test_version_declared_complete_with_nothing_on_record():
    w = closure("future")
    refused("lineage_endpoint_absent", w.stores(), complete=[(w.works[0], w.versions[2])])


@pytest.mark.parametrize("complete, code", [("ab", "manifest_complete"), ([("w",)], "manifest_complete"),
                                            ({"a": 1}, "manifest_complete"), ([("w:x", "x:y")], "unregistered_key")])
def test_declaration_form(complete, code):
    refused(code, closure("control").stores(), complete=complete)


def test_declaration_names_a_work_and_a_version():
    w = closure("control")
    refused("unregistered_key", w.stores(), complete=[(w.versions[0], w.works[0])])


def test_declaration_is_not_part_of_the_key():
    w = closure("control")
    stores = w.stores()
    assert manifest.build("g1", stores, complete=manifest.populated(stores)) == manifest.build("g1", stores)


@pytest.mark.parametrize("side", ["occurrence", "successor", "both", "twice"])
def test_declaration_under_another_work(side):
    """A version declared complete is declared under the one work on record for it (flag 20194)."""
    w = World()
    a, b = w.works
    x, y, _ = w.versions
    w.see(a, x, "art:1")
    w.edge(a, x, y)
    stores = w.stores()
    doc = accepted(stores, complete=[(a, x)])
    accepted(stores, complete=[[a, x], (a, x)])
    bad = {"occurrence": [(b, x)], "successor": [(b, y)], "both": [(a, x), (b, x)],
           "twice": [(b, x), (a, x)]}[side]
    refused("expression_two_works", stores, complete=bad)
    with pytest.raises(IdentityError) as err:
        manifest.check(doc, stores, complete=bad)
    assert err.value.code == "expression_two_works"


def test_declaration_of_a_version_not_seen():
    """A registered version with no row on record may be declared under one work only."""
    w = World()
    a, b = w.works
    x, y, z = w.versions
    w.see(a, x, "art:1")
    stores = w.stores()
    accepted(stores, complete=[(b, z)])
    refused("expression_two_works", stores, complete=[(b, z), (a, z)])
    assert manifest.build("g1", stores, complete=[(b, z)]) == manifest.build("g1", stores)
