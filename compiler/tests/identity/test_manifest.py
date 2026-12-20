"""The release manifest: it describes exactly the five identity stores, holds no clock time,
and a release is refused when its stores disagree or do not extend the release before."""
import pytest

from compiler.ids import manifest as M
from compiler.ids.canon import IdentityError, hashed_key, is_key
from compiler.ids.crosswalk import Crosswalk, alias
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import RESOLVER_VERSION, occurrence, resolve
from compiler.ids.tombstone import Tombstones, tombstone

T = "2026-12-15T00:00:00Z"
ACT = [("art:1", "one"), ("art:2", "two"), ("art:3", "three")]
GONE = "ab" * 32


class World:
    def __init__(self, first="work"):
        self.reg = Registry()
        kinds = ("work", "expression", "expression") if first == "work" else ("expression", "expression", "work")
        made = [self.reg.mint(k, "first_seen", "g1") for k in kinds]
        self.w, self.v1, self.v2 = made if first == "work" else (made[2], made[0], made[1])
        self.x, self.lin, self.tomb = Crosswalk(self.reg), Lineage(), Tombstones()

    def build(self, gen, items, version=None, **kw):
        occs = [occurrence(hashed_key("node", ["tree-" + gen, i + 1]), a, hashed_key("pexpr", [words]))
                for i, (a, words) in enumerate(items)]
        return resolve(self.reg, self.x, self.lin, self.tomb, gen, self.w, version or self.v1, None, occs,
                       observed_at=T, **kw)

    def stores(self):
        return {"registry": self.reg.snapshot(), "aliases": self.x.alias_snapshot(),
                "occurrences": self.x.snapshot(), "lineage": self.lin.snapshot(),
                "tombstones": self.tomb.snapshot()}


def first_release(first="work"):
    """One act, one alias, one accepted lineage event and one withdrawn source."""
    a = World(first)
    rows = a.build("g1", ACT)
    a.x.add_alias(alias("publisher", "eli", "act/1/art/1", rows[0]["provision_key"],
                        {"text": GONE, "start": 0, "end": 5}))
    a.lin.add(event(a.w, a.v1, a.v2, "renumbered", ["art:2"], ["art:2a"], "2021-07-01", "reader_confirmed",
                    {"review": "fixture"}))
    a.tomb.add(tombstone(GONE, "source", "2021-01-01", T, "publisher", "publisher_removed", None, False))
    s = a.stores()
    return a, s, M.build("g1", s)


def second_release():
    a, s1, m1 = first_release()
    a.build("g2", [("art:1", "one"), ("art:2a", "two")], version=a.v2, from_version=a.v1,
            repeals=[{"address": "art:3", "on": "2021-07-01", "by": "act/2", "date_basis": "amending_act"}])
    s2 = a.stores()
    return a, s1, m1, s2, M.build("g2", s2, m1, s1)


def refused_any(fn, *args, **kw):
    """The call must fail with an identity error; the code depends on which reader meets the fault first."""
    with pytest.raises(IdentityError) as e:
        fn(*args, **kw)
    return e.value.code


def refused(code, call, *args, **kw):
    with pytest.raises(IdentityError) as e:
        call(*args, **kw)
    assert e.value.code == code, (e.value.code, str(e.value))


def test_the_manifest_names_the_stores_and_holds_no_clock_time():
    a, s, m = first_release()
    assert set(m) == set(M.FIELDS) | {"manifest_id"} and is_key(m["manifest_id"], "manifest")
    assert m["resolver_version"] == RESOLVER_VERSION and m["previous"] is None
    assert (m["registry_rows"], m["alias_rows"], m["occurrence_rows"], m["lineage_rows"], m["tombstone_rows"]) \
        == (6, 1, 3, 1, 1)
    assert not [f for f in m if "time" in f or f.endswith("_at")]
    assert M.check(m, s) is None


def test_two_clean_runs_give_the_same_manifest_key():
    (_, s1, m1), (_, s2, m2) = first_release(), first_release()
    assert s1 == s2 and m1 == m2
    assert M.build("g1", s1, resolver_version="resolver/2")["manifest_id"] != m1["manifest_id"]
    assert M.build("g9", s1)["manifest_id"] != m1["manifest_id"]


def test_a_release_extends_the_one_before():
    a, s1, m1, s2, m2 = second_release()
    assert m2["previous"] == m1["manifest_id"] and M.check(m2, s2, m1, s1) is None
    assert m2["registry_rows"] > m1["registry_rows"] and m2["tombstone_rows"] == 2
    same = M.build("g3", s2, m2, s2)                    # a release with nothing new is still a successor
    assert same["previous"] == m2["manifest_id"]


def test_the_stores_are_exactly_five_byte_strings():
    _, s, _ = first_release()
    refused("manifest_stores", M.build, "g1", {k: v for k, v in s.items() if k != "lineage"})
    refused("manifest_stores", M.build, "g1", dict(s, extra=b""))
    refused("manifest_stores", M.build, "g1", dict(s, aliases=s["aliases"].decode()))
    refused("manifest_stores", M.build, "g1", list(s.items()))


def test_a_manifest_without_a_resolver_version_is_refused():
    _, s, m = first_release()
    for v in (None, ""):
        refused("manifest_no_resolver", M.build, "g1", s, resolver_version=v)
        refused("manifest_no_resolver", M.check, dict(m, resolver_version=v), s)
    refused("manifest_no_resolver", M.check, {k: v for k, v in m.items() if k != "resolver_version"}, s)
    refused("manifest_field", M.build, "g1", s, resolver_version="resolver/x")
    refused("manifest_field", M.build, "g1", s, resolver_version=1)


def test_fields_are_exact_and_no_clock_field_is_taken():
    _, s, m = first_release()
    refused("manifest_field", M.check, dict(m, built_at=T), s)
    refused("manifest_field", M.check, {k: v for k, v in m.items() if k != "lineage_rows"}, s)
    refused("manifest_field", M.build, "has space", s)
    refused("manifest_field", M.build, -1, s)
    refused("manifest_field", M.check, dict(m, previous="not a key"), s)
    for f, v in (("unicode_version", "14.0.0"), ("hash_encoding", "glc-hash/0"), ("contract_version", "identity/0")):
        refused("manifest_version", M.check, dict(m, **{f: v}), s)


def test_a_manifest_must_describe_exactly_these_stores():
    a, s, m = first_release()
    for f in ("registry_rows", "alias_rows", "occurrence_rows", "lineage_rows", "tombstone_rows"):
        refused("manifest_mismatch", M.check, dict(m, **{f: m[f] + 1}), s)
        refused("manifest_mismatch", M.check, dict(m, **{f: True}), s)
    for f in ("registry_snapshot", "registry_head", "alias_snapshot", "occurrence_snapshot", "lineage_snapshot",
              "tombstone_snapshot"):
        refused("manifest_mismatch", M.check, dict(m, **{f: "0" * 64}), s)
    a.build("g2", ACT)
    refused("manifest_mismatch", M.check, m, a.stores())
    refused("manifest_key", M.check, dict(m, generation="g7"), s)
    refused("manifest_key", M.check, dict(m, manifest_id=hashed_key("manifest", ["other"])), s)
    refused("manifest_key", M.check, {k: v for k, v in m.items() if k != "manifest_id"}, s)


def test_a_release_names_the_one_before_with_its_stores_or_neither():
    a, s1, m1, s2, m2 = second_release()
    refused("manifest_previous", M.check, m2, s2)                       # names one, none given
    refused("manifest_previous", M.check, m2, s2, m1)                   # its stores are missing
    refused("manifest_previous", M.check, m1, s1, None, s1)             # stores of a release it does not name
    refused("manifest_previous", M.check, m1, s1, m1, s1)               # the first release names none
    refused("manifest_previous", M.build, "g2", s2, "g1", s1)
    other = M.build("g0", s1)
    refused("manifest_previous", M.check, m2, s2, other, s1)            # not the one it names
    refused("manifest_mismatch", M.check, m2, s2, m1, s2)               # the earlier manifest with other stores


def test_the_registry_must_begin_with_the_published_one():
    a, s1, m1, s2, m2 = second_release()
    b = World(first="expression")                                        # another history, same number of rows
    b.build("g1", ACT)
    forked = dict(s1, registry=b.reg.snapshot(), occurrences=b.x.snapshot(), aliases=b"", lineage=b"")
    refused("registry_not_successor", M.build, "g2", forked, m1, s1)
    refused("registry_not_successor", M.build, "g3", s1, m2, s2)         # rolling the registry back


def test_published_rows_are_never_removed():
    a, s1, m1, s2, m2 = second_release()
    lines = s2["occurrences"].split(b"\n")[:-1]
    assert len(lines) > 3
    refused("occurrences_rewritten", M.build, "g2", dict(s2, occurrences=b""), m1, s1)
    late = b"".join(x + b"\n" for x in lines[len(s1["occurrences"].split(b"\n")) - 1:])
    assert late and s2["occurrences"].endswith(late)
    refused_any(M.build, "g2", dict(s2, occurrences=late), m1, s1)
    refused("aliases_removed", M.build, "g2", dict(s2, aliases=b""), m1, s1)
    refused("lineage_removed", M.build, "g2", dict(s2, lineage=b""), m1, s1)


def test_a_tombstone_never_goes_away():
    a, s1, m1, s2, m2 = second_release()
    rows = Tombstones.from_blob(s2["tombstones"]).rows
    kept = Tombstones([r for r in rows if r["subject_kind"] != "source"])
    assert len(kept.rows) == len(rows) - 1
    refused("tombstone_removed", M.build, "g2", dict(s2, tombstones=kept.snapshot()), m1, s1)


def test_a_retired_key_needs_its_tombstone_in_the_same_release():
    a, s1, m1, s2, m2 = second_release()
    assert [r for r in a.reg.rows if r["op"] == "retire"]
    refused("retire_without_tombstone", M.build, "g2", dict(s2, tombstones=s1["tombstones"]), m1, s1)
    refused("retire_without_tombstone", M.build, "g2", dict(s2, tombstones=b""))


def test_a_lineage_event_names_registered_keys_of_the_right_kind():
    a, s, m = first_release()
    stranger = World()
    stranger.reg.mint("work", "first_seen", "g1")
    late_work = stranger.reg.mint("work", "first_seen", "g1")            # a key this registry never minted
    lin = Lineage()
    lin.add(event(late_work, a.v1, a.v2, "moved", ["art:1"], ["art:9"], None, "reader_confirmed",
                  {"review": "fixture"}))
    refused("unregistered_key", M.build, "g1", dict(s, lineage=lin.snapshot()))
    lin = Lineage()
    lin.add(event(a.w, a.v1, a.v2, "moved", ["art:1"], ["art:9"], None, "reader_confirmed", {"review": "fixture"}))
    assert M.build("g1", dict(s, lineage=lin.snapshot()))["lineage_rows"] == 1


def test_a_changed_store_blob_is_refused_by_its_own_reader():
    _, s, _ = first_release()
    refused("registry_blob", M.build, "g1", dict(s, registry=s["registry"][:-1]))
    cut = s["registry"].split(b"\n")
    refused("registry_chain", M.build, "g1", dict(s, registry=b"\n".join(cut[1:])))
