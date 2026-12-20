"""The resolver (decisions C and S4): the one place where provision keys are given.

It reads the registry, the crosswalk and the lineage and adds rows to them. A key is
never taken from the position of a node or from the order of the input: a match needs
one claim on each side, and equal claims stay open for a reader (outcome ambiguous).
The caller works on a staging copy of the stores and publishes it when a run succeeds."""
import re
from collections import Counter

from .canon import IdentityError, is_key, ordered
from .crosswalk import OCC_FIELDS, Crosswalk
from .registry import from_blob
from .tombstone import Tombstones, tombstone

RESOLVER_VERSION = "resolver/1"
_COUNTED = re.compile(r":_[0-9]+(/|;|@|$)")     # a counted step of an address
_NONE = lambda now: []


def occurrence(node, address, pexpr, label=None):
    """One provision as the parser found it: node key, address, the key of its words, label."""
    if not (is_key(node, "node") and is_key(pexpr, "pexpr") and type(address) is str and address):
        raise IdentityError("resolver_input", "an occurrence is a node key, an address and the key of its words")
    if label is not None and (type(label) is not str or not label):
        raise IdentityError("resolver_input", "the label is the printed label, or None when none is printed")
    return {"node": node, "address": address, "pexpr": pexpr, "label": label}


def _node(v):
    return v["occurrence"] if "occurrence" in v else v["node"]


def _same_node(v):
    return _node(v), v["pexpr"], v["address"]


def _words_place(v):
    return v["pexpr"], v["address"]


def _words(v):
    return v["pexpr"]


def _place(v):
    return v["address"]


def _groups(items, f):
    out = {}
    for k, v in items:
        out.setdefault(f(v), []).append(k)
    return out


def _match(free, todo, f):
    """For each value of f held on both sides: (the new indexes, the old keys), in a fixed order."""
    old = _groups(sorted(free.items()), f)
    return [(idx, old[g]) for g, idx in _groups(sorted(todo.items()), f).items() if g in old]


def _carry(key, was, now, basis):
    """The old key goes on: kept (same words and address), moved (same words) or retexted."""
    same = was["pexpr"] == now["pexpr"]
    outcome = ("kept" if was["address"] == now["address"] else "moved") if same else "retexted"
    return {"outcome": outcome, "key": key, "old": was, "basis": basis}


def _settle(plan, free, todo, held, f, basis, flags=_NONE):
    """One claim on each side carries the key; more on either side stays open, never keyed."""
    for idx, keys in _match(free, todo, f):
        if len(idx) == 1 and len(keys) == 1:
            now = todo.pop(idx[0])
            plan[idx[0]] = dict(_carry(keys[0], free.pop(keys[0]), now, basis), flags=flags(now))
            continue
        for i in idx:
            plan[i] = {"outcome": "ambiguous", "key": None, "old": None, "basis": basis,
                       "candidates": list(keys), "flags": ["review"]}
            del todo[i]
        for k in keys:
            held[k] = free.pop(k)


def _left_over_words(old, new):
    """The words of the old provisions that no new occurrence repeats at their own address, one
    for one. A new occurrence that holds such words at a fresh address may be a move: it is
    flagged for a reader and never linked without lineage (S4). Read before any address is
    settled, so the signal stays when the old address is taken again by other words."""
    left = Counter((v["address"], v["pexpr"]) for v in old.values())
    left.subtract((o["address"], o["pexpr"]) for o in new.values())
    return {words for (_, words), n in left.items() if n > 0}


def _rebuild(prior, occs):
    """The same version built again. In turn: the same node of the same tree; the same words at
    the same address; the same words elsewhere; other words at the same address (the parser cut
    the text differently). What is left on the new side is new, on the old side missing."""
    todo, free, plan, held = dict(enumerate(occs)), dict(prior), {}, {}
    seen = Counter(o["pexpr"] for o in occs) + Counter(v["pexpr"] for v in prior.values())
    twins = {p for p, n in seen.items() if n > 2}        # words held by siblings: say so on the row
    for f, basis, flags in ((_same_node, "same_node", _NONE), (_words_place, "same_words_and_address", _NONE),
                            (_words, "same_words", lambda now: ["same_words_as_sibling"] * (now["pexpr"] in twins)),
                            (_place, "same_address", lambda now: ["words_changed_in_rebuild"])):
        _settle(plan, free, todo, held, f, basis, flags)
    return plan, free, todo


def _recorded(crosswalk, work, version, address, known):
    """An address that no present occurrence holds, read from the record: the one provision key
    the crosswalk holds at that address in that version, when it is among `known`. A lineage
    event names its endpoints as they were addressed when it was recorded; a parser change may
    have moved them since, and the event row is never rewritten."""
    keys = crosswalk.seen_at(work, version, address)
    return keys if len(keys) == 1 and keys[0] in known else []


def _late_events(events, previous, older, occs, plan, todo, late, tombstones, crosswalk, work, from_version, version):
    """Check the entire step, including endpoints already claimed by the rebuild.
    A rebuild can recover a carry but cannot issue a new retirement. An endpoint is read at its
    present address first and from the record only when nothing is there now.
    Returns the old keys and the new indexes that the events name."""
    if not events:
        return set(), set()
    old_at = _groups(previous.items(), _place)
    new_at = _groups(enumerate(occs), _place)
    bound = _groups(((i, p) for i, p in sorted(plan.items()) if p["key"] is not None), lambda p: p["key"])
    gone, came = set(), set()
    for ev in events:
        olds = [old_at.get(a) or _recorded(crosswalk, work, from_version, a, previous) for a in ev["predecessors"]]
        news = [new_at.get(a) or [i for k in _recorded(crosswalk, work, version, a, bound) for i in bound[k]]
                for a in ev["successors"]]
        if any(len(group) != 1 for group in olds + news):
            raise IdentityError("resolver_lineage", "missing or ambiguous rebuild endpoint")
        gone.update(k for (k,) in olds)
        came.update(i for (i,) in news)
        relation = ev["relation"]
        if relation in ("renumbered", "moved"):
            k, i = olds[0][0], news[0][0]
            if i in plan and plan[i]["key"] == k:
                continue
            if i not in todo or k not in older:
                raise IdentityError("resolver_lineage", "rebuild conflicts with accepted carry")
            late[i] = dict(_carry(k, older.pop(k), todo.pop(i), "lineage_" + relation),
                           flags=["not_in_earlier_build"])
            continue
        if any(i not in plan or plan[i]["key"] is None for (i,) in news) or any(
                k in older or not any(t["by"] == ev["event_id"] and t["reason"] == relation
                                      for t in tombstones.of(k)) for (k,) in olds):
            raise IdentityError("resolver_lineage", "unresolved split or merge on rebuild")
    return gone, came


def _amend(lineage, crosswalk, work, from_version, version, older, todo, plan, held):
    """The first build of a version against the one before it. Accepted lineage first; then the
    address: the key persists where the address persists. Equal words at another address carry
    nothing without lineage (S4): the occurrence is new and is flagged. An old endpoint that no
    present occurrence holds is read from the record; a new one has no record yet."""
    free, ends = dict(older), []
    old_at, new_at = _groups(sorted(free.items()), _place), _groups(sorted(todo.items()), _place)
    for ev in (lineage.accepted(work, from_version, version) if from_version is not None else []):
        olds = [old_at.get(a) or _recorded(crosswalk, work, from_version, a, free) for a in ev["predecessors"]]
        news = [new_at.get(a, []) for a in ev["successors"]]
        if any(len(k) != 1 or k[0] not in free for k in olds) or any(len(i) != 1 or i[0] not in todo for i in news):
            raise IdentityError("resolver_lineage", "an accepted event names one occurrence on record at each "
                                                    "address, on both sides, and each is used by one event")
        if ev["relation"] in ("renumbered", "moved"):
            k, i = olds[0][0], news[0][0]
            plan[i] = _carry(k, free.pop(k), todo.pop(i), "lineage_" + ev["relation"])
            continue
        for (i,) in news:
            plan[i] = {"outcome": "new", "key": None, "old": None, "basis": "lineage_" + ev["relation"],
                       "mint": ev["relation"]}
            del todo[i]
        ends += [(k, free.pop(k), ev["relation"], ev) for (k,) in olds]
    elsewhere = _left_over_words(free, todo)
    _settle(plan, free, todo, held, _words_place, "same_words_and_address")
    _settle(plan, free, todo, held, _place, "same_address",
            lambda now: ["counted_address"] if _COUNTED.search(now["address"]) else [])
    for i, now in todo.items():
        plan[i] = {"outcome": "new", "key": None, "old": None, "basis": "first_seen", "mint": "first_seen",
                   "flags": ["same_words_elsewhere"] if now["pexpr"] in elsewhere else []}
    todo.clear()
    return free, ends


def _repealed(repeals, free):
    """The old keys a declared repeal names, by the address they had: {key: repeal}."""
    out, at = {}, _groups(sorted(free.items()), _place)
    for r in ordered(repeals, "resolver_repeal", "the repeals"):
        keys = at.get(r.get("address"), []) if type(r) is dict else []
        if len(keys) != 1 or keys[0] in out or set(r) != {"address", "on", "by", "date_basis"}:
            raise IdentityError("resolver_repeal", "a repeal gives address, on, by and date_basis, and its "
                                                   "address names one provision that is left over, once")
        out[keys[0]] = r
    return out


def _row(tree, plan, now=None, key=None, old=None, from_version=None):
    row = dict.fromkeys(OCC_FIELDS)
    row.update(zip(("generation", "work", "version", "rendition"), tree))
    row.update(outcome=plan["outcome"], basis=plan["basis"], provision_key=key,
               candidates=sorted(plan.get("candidates", [])), flags=sorted(plan.get("flags", [])))
    if now is not None:
        row.update(new_occurrence=now["node"], address=now["address"], pexpr=now["pexpr"], label=now["label"])
    if old is not None:
        row.update(previous_generation=old["generation"], from_version=from_version,
                   old_occurrence=old["occurrence"], old_address=old["address"], old_pexpr=old["pexpr"])
    return row


def staged(registry, crosswalk, tombstones):
    """Detached copies of the three stores the resolver writes: a run works on them and the
    caller publishes them when the run succeeded, so a refused run leaves nothing behind."""
    reg = from_blob(registry.snapshot())
    return (reg, Crosswalk.from_blobs(reg, crosswalk.alias_snapshot(), crosswalk.snapshot()),
            Tombstones.from_blob(tombstones.snapshot()))


def _end(registry, tombstones, generation, key, reason, on, by, date_basis, observed_at):
    z = tombstones.add(tombstone(key, "provision", on, observed_at, date_basis, reason, by, True))
    registry.retire(key, z["tombstone_id"], generation)


def resolve(registry, crosswalk, lineage, tombstones, generation, work, version, rendition, occurrences,
            from_version=None, repeals=(), observed_at=None):
    """Give every provision of one tree its key and write the crosswalk rows of the tree.
    `occurrences` is the list made by occurrence(); its order has no effect (the rows are
    written, and new keys minted, in the order of address, words and node key). A version seen
    before is a rebuild; otherwise `from_version` names the version it amends, `repeals` the declared
    repeals ({address, on, by, date_basis}) and `observed_at` the time for tombstones.
    Returns the rows added, in the order they were added."""
    occs = [occurrence(o["node"], o["address"], o["pexpr"], o["label"]) for o in
            ordered(occurrences, "resolver_input", "the occurrences")]
    if len({o["node"] for o in occs}) != len(occs):
        raise IdentityError("resolver_input", "a node is listed once")
    occs.sort(key=lambda o: (o["address"], o["pexpr"], o["node"]))
    tree, plan, ends = (generation, work, version, rendition), {}, []
    prior = crosswalk.sightings(work, version, rendition)
    step = version if prior else from_version
    if prior:
        if ordered(repeals, "resolver_repeal", "the repeals"):
            raise IdentityError("resolver_repeal", "a rebuild repeals nothing")
        plan, free, todo = _rebuild(prior, occs)
        for p in plan.values():
            p["from"] = version
        elsewhere = set()
        if from_version not in (None, version):
            previous = crosswalk.sightings(work, from_version, rendition)
            older = {k: v for k, v in previous.items() if k not in prior and not registry.is_retired(k)}
            late, events = {}, lineage.accepted(work, from_version, version)
            gone, came = _late_events(events, previous, older, occs, plan, todo, late, tombstones,
                                      crosswalk, work, from_version, version)
            elsewhere = _left_over_words({k: v for k, v in previous.items() if k not in gone},
                                         {i: o for i, o in enumerate(occs) if i not in came})
            _settle(late, older, todo, {}, _place, "same_address", lambda now: ["not_in_earlier_build"])
            for p in late.values():
                p["from"] = from_version
            plan.update(late)
        for i, now in todo.items():
            plan[i] = {"outcome": "new", "key": None, "old": None, "basis": "first_seen", "mint": "first_seen",
                       "flags": ["not_in_earlier_build"] + ["same_words_elsewhere"] * (now["pexpr"] in elsewhere)}
    else:
        older = {} if step is None else {k: v for k, v in crosswalk.sightings(work, step, rendition).items()
                                         if not registry.is_retired(k)}
        free, ends = _amend(lineage, crosswalk, work, step, version, older, dict(enumerate(occs)), plan, {})
    gone = _repealed(repeals, free)
    out = []
    for i, now in enumerate(occs):
        p = plan[i]
        key = registry.mint("provision", p["mint"], generation) if "mint" in p else p["key"]
        out.append(crosswalk.add_occurrence(_row(tree, p, now, key, p["old"], p.get("from", step))))
    for key, was, reason, ev in ends:
        basis = "amending_act" if ev["source"] == "amending_act" else "publisher"
        _end(registry, tombstones, generation, key, reason, ev["date"], ev["event_id"], basis, observed_at)
        p = {"outcome": "retired", "basis": "lineage_" + reason}
        out.append(crosswalk.add_occurrence(_row(tree, p, None, key, was, step)))
    for key in sorted(free):
        p = {"outcome": "missing", "basis": "not_found", "flags": ["review"]}
        if key in gone:
            r = gone[key]
            _end(registry, tombstones, generation, key, "repealed", r["on"], r["by"], r["date_basis"], observed_at)
            p = {"outcome": "retired", "basis": "repealed"}
        out.append(crosswalk.add_occurrence(_row(tree, p, None, key, free[key], step)))
    return out
