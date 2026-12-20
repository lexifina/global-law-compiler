"""The identity part of a release manifest (decisions C and S11).

A release names, for one generation, the exact bytes of the five identity stores (key
registry, aliases, occurrence crosswalk, lineage, tombstones) and the versions of the rules
that made them. The manifest key is a hash of that content and holds no clock time, so two
clean runs give the same key. A release is refused when its stores do not agree with each
other or do not extend the release before it: the registry is append-only, a published
occurrence, alias or lineage row is never removed and a tombstone never goes away."""
import re

from . import CONTRACT_VERSION
from .canon import HASH_ENCODING, UNICODE_VERSION, IdentityError, canonical_json, hashed_key, is_key, sha256_hex
from .crosswalk import Crosswalk
from .lineage import Lineage
from .registry import from_blob, generation_ok, is_successor, mark
from .resolver import RESOLVER_VERSION
from .tombstone import Tombstones

STORES = ("registry", "aliases", "occurrences", "lineage", "tombstones")
PINNED = {"contract_version": CONTRACT_VERSION, "hash_encoding": HASH_ENCODING, "unicode_version": UNICODE_VERSION}
FIELDS = ("contract_version", "resolver_version", "hash_encoding", "unicode_version", "generation", "previous",
          "registry_snapshot", "registry_rows", "registry_head", "alias_snapshot", "alias_rows",
          "occurrence_snapshot", "occurrence_rows", "lineage_snapshot", "lineage_rows",
          "tombstone_snapshot", "tombstone_rows")
_RESOLVER = re.compile(r"resolver/[1-9][0-9]{0,8}")
_PREVIOUS = "a release names the one before it, with its stores, or neither"


def _owners(events, occs):
    """One expression key and one provision key each belong to one work, over every row on record."""
    owner = {}

    def own(key, work, code):
        if owner.setdefault(key, work) != work:
            raise IdentityError(code, f"{key} is held under {owner[key]} and under {work}")

    for o in occs:
        for key in (o["from_version"], o["version"]):
            if key is not None:
                own(key, o["work"], "expression_two_works")
        for key in ([] if o["provision_key"] is None else [o["provision_key"]]) + list(o["candidates"]):
            own(key, o["work"], "provision_two_works")
    for ev in events:
        for key in (ev["from_version"], ev["to_version"]):
            own(key, ev["work"], "expression_two_works")
    return owner


def _in_force(lin, events):
    """The accepted events in force, by step, in a fixed order."""
    steps = sorted({(e["work"], e["from_version"], e["to_version"]) for e in events})
    return [(step, rows) for step, rows in ((s, lin.accepted(*s)) for s in steps) if rows]


def _acyclic(active):
    """The accepted events in force never lead from a version back to itself."""
    after, waits = {}, {}
    for (work, start, end), _ in active:
        after.setdefault((work, start), []).append((work, end))
        waits.setdefault((work, start), 0)
        waits[(work, end)] = waits.get((work, end), 0) + 1
    free = sorted(n for n, k in waits.items() if k == 0)
    while free:
        for n in after.get(free.pop(), ()):
            waits[n] -= 1
            if waits[n] == 0:
                free.append(n)
    left = sorted(n for n, k in waits.items() if k)
    if left:
        raise IdentityError("lineage_cycle", "accepted events lead from a version back to itself: " + left[0][1])


def _held(occs):
    """The addresses on record for each (work, version): every occurrence row ever written for it."""
    held = {}
    for o in occs:
        if o["address"] is not None:
            held.setdefault((o["work"], o["version"]), set()).add(o["address"])
    return held


def _declared(reg, owner, complete):
    """The (work, version) pairs a caller declares complete: well formed, registered, and each under
    the one work on record for that expression. One expression is never declared under two works."""
    if type(complete) not in (tuple, list) or any(type(p) not in (tuple, list) or len(p) != 2 for p in complete):
        raise IdentityError("manifest_complete", "complete is a list of (work key, expression key) pairs")
    declared = set()
    for work, version in complete:
        reg.require(work, "work")
        reg.require(version, "expression")
        if owner.setdefault(version, work) != work:
            raise IdentityError("expression_two_works",
                                f"{version} is declared complete under {work} and is held under {owner[version]}")
        declared.add((work, version))
    return declared


def _endpoints(active, occs, declared):
    """For each (work, version) the caller declares complete, every address an accepted event in
    force names on that side is on record. Nothing is checked for a pair that is not declared:
    a version may be registered, or partly built, before its provisions are seen."""
    held = _held(occs)
    for (work, start, end), rows in active:
        for ev in rows:
            for version, side in ((start, "predecessors"), (end, "successors")):
                absent = [a for a in ev[side] if a not in held.get((work, version), ())]
                if (work, version) in declared and absent:
                    raise IdentityError("lineage_endpoint_absent", f"{ev['event_id']}: {absent[0]!r} is not in {version}")


def populated(stores):
    """The (work, version) pairs with at least one address on record, sorted: what a closed
    publication, in which every version built is built in full, declares complete."""
    return sorted(_held(_read(stores)[1].occurrences))


def _read(stores, complete=()):
    """Read the five blobs strictly; check the rules that hold between them."""
    if type(stores) is not dict or set(stores) != set(STORES) or any(type(b) is not bytes for b in stores.values()):
        raise IdentityError("manifest_stores", "the stores are five byte strings: " + ", ".join(STORES))
    reg = from_blob(stores["registry"])
    cw = Crosswalk.from_blobs(reg, stores["aliases"], stores["occurrences"])
    lin, ts = Lineage.from_blob(stores["lineage"]), Tombstones.from_blob(stores["tombstones"])
    subject = {t["tombstone_id"]: t["subject"] for t in ts.rows}
    for row in reg.rows:
        if row["op"] == "retire" and subject.get(row["tombstone"]) != row["key"]:
            raise IdentityError("retire_without_tombstone", row["key"])
    for t in ts.rows:
        if t["subject_kind"] != "source":
            reg.require(t["subject"], t["subject_kind"])
            if t["reason"] == "repealed" and not reg.is_retired(t["subject"]):
                raise IdentityError("repeal_not_retired", t["subject"])
    events, occs = lin.rows, cw.occurrences
    for ev in events:
        for key, kind in ((ev["work"], "work"), (ev["from_version"], "expression"), (ev["to_version"], "expression")):
            reg.require(key, kind)
    declared = _declared(reg, _owners(events, occs), complete)
    active = _in_force(lin, events)
    _acyclic(active)
    _endpoints(active, occs, declared)
    return reg, cw, lin, ts


def _lines(blob):
    return blob.split(b"\n")[:-1]


def manifest_key(content):
    """g: plus the hash of the canonical JSON of the manifest content (every field but the key)."""
    return hashed_key("manifest", [canonical_json({f: content[f] for f in FIELDS}).decode("utf-8")])


def build(generation, stores, previous=None, previous_stores=None, resolver_version=RESOLVER_VERSION,
          complete=()):
    """The manifest of `stores` for one generation. `previous` is the newest manifest ever
    published, with its stores, or None for the first release."""
    reg, cw, lin, ts = _read(stores, complete)
    if previous is not None and type(previous) is not dict:
        raise IdentityError("manifest_previous", _PREVIOUS)
    m = dict(PINNED, resolver_version=resolver_version, generation=generation,
             previous=None if previous is None else previous.get("manifest_id"))
    m.update(mark(stores["registry"]))
    for name, store, rows in (("alias", "aliases", cw.aliases), ("occurrence", "occurrences", cw.occurrences),
                              ("lineage", "lineage", lin.rows), ("tombstone", "tombstones", ts.rows)):
        m[name + "_snapshot"], m[name + "_rows"] = sha256_hex(stores[store]), len(rows)
    _fields(m)
    m["manifest_id"] = manifest_key(m)
    check(m, stores, previous, previous_stores, complete)
    return m


def _fields(m):
    if type(m) is not dict or "resolver_version" not in m or m["resolver_version"] in (None, ""):
        raise IdentityError("manifest_no_resolver", "a release pins the version of the resolver that gave its keys")
    if set(m) - {"manifest_id"} != set(FIELDS):
        raise IdentityError("manifest_field", "a manifest has exactly: " + ", ".join(FIELDS))
    if type(m["resolver_version"]) is not str or not _RESOLVER.fullmatch(m["resolver_version"]):
        raise IdentityError("manifest_field", "resolver_version reads resolver/<number>")
    if any(m[f] != v for f, v in PINNED.items()):
        raise IdentityError("manifest_version", "made under other rules than this reader's: " + repr(PINNED))
    if not generation_ok(m["generation"]) or not (m["previous"] is None or is_key(m["previous"], "manifest")):
        raise IdentityError("manifest_field", "generation is a name or a whole number; previous is a manifest key")


def _describes(manifest, stores, complete=()):
    """Refuse a manifest that does not describe exactly these stores; return the stores as read."""
    _fields(manifest)
    reg, cw, lin, ts = _read(stores, complete)
    seen = dict(mark(stores["registry"]), alias_rows=len(cw.aliases), occurrence_rows=len(cw.occurrences),
                lineage_rows=len(lin.rows), tombstone_rows=len(ts.rows),
                alias_snapshot=sha256_hex(stores["aliases"]), occurrence_snapshot=sha256_hex(stores["occurrences"]),
                lineage_snapshot=sha256_hex(stores["lineage"]), tombstone_snapshot=sha256_hex(stores["tombstones"]))
    for f, v in sorted(seen.items()):
        if type(manifest[f]) is not type(v) or manifest[f] != v:
            raise IdentityError("manifest_mismatch", f + " is not that of the stores")
    if manifest.get("manifest_id") != manifest_key(manifest):
        raise IdentityError("manifest_key", "the key is the hash of the content")
    return reg, cw, lin, ts


def check(manifest, stores, previous=None, previous_stores=None, complete=()):
    """Refuse a manifest that does not describe exactly these stores, or stores that do not
    extend the release before. Returns None when the release may be published. The release
    before is checked against its own stores only: its own predecessor was checked when it
    was published, so a chain of any length is checked one link at a time."""
    reg, cw, lin, ts = _describes(manifest, stores, complete)
    if previous is None:
        if manifest["previous"] is not None or previous_stores is not None:
            raise IdentityError("manifest_previous", _PREVIOUS)
        return
    if previous_stores is None or type(previous) is not dict or manifest["previous"] != previous.get("manifest_id"):
        raise IdentityError("manifest_previous", _PREVIOUS)
    _describes(previous, previous_stores)
    if not is_successor(previous_stores["registry"], stores["registry"]):
        raise IdentityError("registry_not_successor", "the registry begins with the published one, byte for byte")
    if not stores["occurrences"].startswith(previous_stores["occurrences"]):
        raise IdentityError("occurrences_rewritten", "the crosswalk keeps every published row, in order")
    for name in ("aliases", "lineage"):
        if not set(_lines(previous_stores[name])) <= set(_lines(stores[name])):
            raise IdentityError(name + "_removed", "a published row is never removed or changed")
    ts.check_extends(Tombstones.from_blob(previous_stores["tombstones"]).rows)
