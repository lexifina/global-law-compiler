"""The crosswalk (decisions C, R2). Two append-only logs over one registry:
(1) aliases, which lead from an official identifier, a legacy identifier or a legacy
address to a registered key, each with the place where it was printed and its days;
(2) occurrence rows, which record for every generation the old occurrence against the new
one and the provision key the new one is bound to.
Rows are kept as canonical bytes, read again before use and handed out as detached copies;
nothing is edited or removed. A lookup answers resolved, missing or ambiguous: it never
guesses."""
import re
import unicodedata

from .canon import IdentityError, frozen, thawed, is_date, is_key, is_minted
from .lineage import _evidence, _name
from .registry import generation_ok

LEGACY_ADDRESS = "legacy-address/1"
LOOKUP_OUTCOMES = ("resolved", "missing", "ambiguous")
OUTCOMES = ("kept", "moved", "retexted", "new", "missing", "ambiguous", "retired", "settled")
ALIAS_FIELDS = ("issuer", "scheme", "value", "target", "valid_from", "valid_to", "well_formed",
                "evidence", "shared")
OCC_FIELDS = ("generation", "previous_generation", "work", "from_version", "version", "rendition",
              "old_occurrence", "new_occurrence", "old_address", "address", "old_pexpr", "pexpr",
              "label", "provision_key", "outcome", "basis", "candidates", "flags")
OLD_SIDE = ("old_occurrence", "old_address", "old_pexpr")
NEW_SIDE = ("new_occurrence", "address", "pexpr")
NO_OLD = ("new", "ambiguous", "settled")     # outcomes without an old occurrence
NO_NEW = ("missing", "retired")              # outcomes without a new occurrence
TREE = ("generation", "work", "version", "rendition")
_WORD = re.compile(r"[a-z][a-z0-9_]{0,63}")
_DAY = "a day is written YYYY-MM-DD in ASCII digits and is a day of the calendar"


def _text(s):
    """A non-empty string that can be written as UTF-8. It is kept exactly as published."""
    if type(s) is not str or not s:
        return False
    try:
        s.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def alias(issuer, scheme, value, target, evidence, valid_from=None, valid_to=None, well_formed=True,
          shared=False):
    """One alias. `value` is kept exactly as published, even when malformed (then
    well_formed is False). `evidence` says where it was printed or which frozen list it
    comes from: an identifier that nobody printed is never composed by us. `shared` marks
    an identifier that its issuers use for more than one thing (a printed address, a
    docket number): looking it up then gives every target and the outcome ambiguous."""
    if not (_name(issuer) and _name(scheme) and _text(value)):
        raise IdentityError("alias_field", "issuer, scheme and value are required")
    if not is_minted(target):
        raise IdentityError("alias_field", "the target is a work, expression or provision key")
    ev = _evidence(evidence, None)
    if ev is None:
        raise IdentityError("alias_no_evidence", "an identifier is recorded only where it was printed")
    for d in (valid_from, valid_to):
        if d is not None and not is_date(d):
            raise IdentityError("alias_date", _DAY)
    if valid_from is not None and valid_to is not None and valid_to < valid_from:
        raise IdentityError("alias_date", "the period ends before it starts")
    if type(well_formed) is not bool or type(shared) is not bool:
        raise IdentityError("alias_field", "well_formed and shared are true or false")
    return {"issuer": issuer, "scheme": scheme, "value": value, "target": target, "valid_from": valid_from,
            "valid_to": valid_to, "well_formed": well_formed, "evidence": ev, "shared": shared}


def _plain(row, code, what):
    """The canonical bytes of a row of plain values and a private copy of it."""
    if type(row) is not dict:
        raise IdentityError(code, what + " is a mapping of its fields")
    try:
        blob = frozen(row)
    except IdentityError:
        raise IdentityError(code, what + " holds only plain values")
    return blob, thawed(blob)


def _alias_checked(row):
    """The canonical bytes of a valid alias row and a private copy, read from the caller once."""
    blob, own = _plain(row, "alias_field", "an alias row")
    if set(own) != set(ALIAS_FIELDS):
        raise IdentityError("alias_field", "an alias row has exactly its fields")
    if alias(**own) != own:
        raise IdentityError("alias_field", "an alias row is written in its one form")
    return blob, own


def _overlap(a, b):
    return (a["valid_to"] is None or b["valid_from"] is None or b["valid_from"] <= a["valid_to"]) and \
           (b["valid_to"] is None or a["valid_from"] is None or a["valid_from"] <= b["valid_to"])


def _match(value):
    """The form under which a value is looked up: NFC and nothing else (no case folding,
    no spacing rule). The stored value stays exactly as published."""
    return unicodedata.normalize("NFC", value)


def _word(s):
    return type(s) is str and _WORD.fullmatch(s) is not None


def _side(own, names, present, outcome):
    """One side of a row is whole or absent: an occurrence, its address, the key of its words."""
    occ, address, pexpr = (own[n] for n in names)
    if not present:
        if occ is not None or address is not None or pexpr is not None:
            raise IdentityError("crosswalk_row", f"{outcome}: {names[0]}, its address and its words stay empty")
    elif not (is_key(occ, "node") and is_key(pexpr, "pexpr") and _text(address)):
        raise IdentityError("crosswalk_row", f"{outcome}: {names[0]} is a node key, with its address and "
                                             "the expression key of its words")


def _keys(seq, least):
    return type(seq) is list and len(seq) >= least and seq == sorted(set(seq)) \
        and all(is_minted(k, "provision") for k in seq)


def _occ_checked(row):
    """The canonical bytes of a well-formed occurrence row and a private copy, read once.
    Whether its keys are registered is checked by the crosswalk that takes the row."""
    blob, own = _plain(row, "crosswalk_row", "an occurrence row")
    if set(own) != set(OCC_FIELDS):
        raise IdentityError("crosswalk_row", "an occurrence row has exactly its fields")
    o = own["outcome"]
    if type(o) is not str or o not in OUTCOMES:
        raise IdentityError("crosswalk_row", "the outcome comes from the closed list")
    has_old = o not in NO_OLD
    _side(own, OLD_SIDE, has_old, o)
    _side(own, NEW_SIDE, o not in NO_NEW, o)
    before, was = own["previous_generation"], own["from_version"]
    if not generation_ok(own["generation"]) or not (generation_ok(before) if has_old else
                                                     before is None or generation_ok(before)):
        raise IdentityError("crosswalk_row", "a generation is visible ASCII or a whole number; a row with "
                                             "an old side names the generation it was seen in")
    if not is_minted(own["work"], "work") or not is_minted(own["version"], "expression") \
            or not (is_minted(was, "expression") if has_old else was is None or is_minted(was, "expression")):
        raise IdentityError("crosswalk_row", "the work is a work key and each version an expression key; "
                                             "a row with an old side names the version it was seen in")
    if own["rendition"] is not None and not is_key(own["rendition"], "rendition"):
        raise IdentityError("crosswalk_row", "the rendition is a rendition key or is left empty")
    if own["label"] is not None and not _text(own["label"]):
        raise IdentityError("crosswalk_row", "the label is the printed label, or empty when none is printed")
    flags = own["flags"]
    if not _word(own["basis"]) or type(flags) is not list or flags != sorted(set(flags)) \
            or not all(_word(f) for f in flags):
        raise IdentityError("crosswalk_row", "the basis and each flag is a lower-case word; flags are sorted")
    key, cands = own["provision_key"], own["candidates"]
    if o == "ambiguous":
        if key is not None or not _keys(cands, 1):
            raise IdentityError("crosswalk_ambiguous_keyed",
                                "an ambiguous match lists its candidates (one that several occurrences "
                                "claim, or more) and is given no key")
    elif not is_minted(key, "provision") or not _keys(cands, 1 if o == "settled" else 0) \
            or (cands and o != "settled"):
        raise IdentityError("crosswalk_row", f"{o}: one provision key; candidates are listed only by an "
                                             "ambiguous match and by the row that settles it")
    if o in ("kept", "moved", "retexted"):
        words, place = own["old_pexpr"] == own["pexpr"], own["old_address"] == own["address"]
        if (o == "kept" and not (words and place)) or (o == "moved" and not (words and not place)) \
                or (o == "retexted" and words):
            raise IdentityError("crosswalk_row", "kept: same words, same address; moved: same words, "
                                                 "another address; retexted: other words")
    return blob, own


def _gen(g):
    """A generation name as a graph node: the text "1" and the number 1 are two names."""
    return (type(g).__name__, g)


def _lines(blob, code):
    """The rows of a snapshot: canonical JSON, one a line, each line ended by LF."""
    data = bytes(blob)
    if data and not data.endswith(b"\n"):
        raise IdentityError(code, "a snapshot ends with a line end")
    for line in data.split(b"\n")[:-1]:
        try:
            row = thawed(line)
        except (ValueError, UnicodeDecodeError):
            raise IdentityError(code, "a snapshot line is one canonical JSON row")
        if type(row) is not dict or frozen(row) != line:
            raise IdentityError(code, "a snapshot line is one canonical JSON row")
        yield row


class Crosswalk:
    """Aliases and occurrence rows over one registry. Every key in a row must be registered
    with the right kind when the row is taken, and again when a snapshot is loaded."""

    def __init__(self, registry, aliases=(), occurrences=()):
        self.registry = registry
        self._aliases, self._alias_at, self._by_value = [], {}, {}
        self._occ, self._occ_at, self._by_gen, self._by_version = [], {}, {}, {}
        self._slot, self._open, self._key_at, self._tree_of, self._old = {}, {}, {}, {}, {}
        self._later = {}
        for a in aliases:
            self.add_alias(a)
        for o in occurrences:
            self.add_occurrence(o)

    # ---- aliases
    def _alias(self, i):
        """Alias i, verified again from the stored bytes: an edited store is refused."""
        blob = self._aliases[i]
        try:
            _, own = _alias_checked(thawed(blob))
        except (IdentityError, ValueError, UnicodeDecodeError):
            raise IdentityError("alias_changed", "the stored alias is no longer one canonical row")
        if frozen(own) != blob or self._alias_at.get(blob) != i:
            raise IdentityError("alias_changed", "the stored alias no longer matches what was added")
        return own

    def add_alias(self, row):
        """Add one alias (the same row again is not a second row). Returns a detached copy."""
        blob, own = _alias_checked(row)
        self.registry.require(own["target"])
        if blob in self._alias_at:
            return own
        at = (own["scheme"], _match(own["value"]))
        for i in self._by_value.get(at, ()):
            other = self._alias(i)
            if other["target"] != own["target"] and _overlap(other, own) \
                    and not (other["shared"] and own["shared"]):
                raise IdentityError("alias_two_targets", f"{own['scheme']} {own['value'][:60]} leads to "
                                                         "two keys on the same day and is not marked shared")
        self._alias_at[blob] = len(self._aliases)
        self._by_value.setdefault(at, []).append(len(self._aliases))
        self._aliases.append(blob)
        return own

    @property
    def aliases(self):
        """Detached copies of every alias, in the order they were added."""
        return [self._alias(i) for i in range(len(self._aliases))]

    def lookup(self, scheme, value, at=None):
        """-> {"outcome": resolved | missing | ambiguous, "targets": [...], "retired": [...]}.
        `at` is a day: only aliases valid on it count. Without a day every alias counts, so
        an identifier that changed hands is ambiguous. A retired target still resolves; the
        caller sees that it is retired."""
        if not (_name(scheme) and _text(value)):
            raise IdentityError("alias_field", "a lookup names a scheme and a value")
        if at is not None and not is_date(at):
            raise IdentityError("alias_date", _DAY)
        rows = [self._alias(i) for i in self._by_value.get((scheme, _match(value)), ())]
        targets = sorted({r["target"] for r in rows
                          if at is None or ((r["valid_from"] is None or r["valid_from"] <= at)
                                            and (r["valid_to"] is None or at <= r["valid_to"]))})
        outcome = "missing" if not targets else ("resolved" if len(targets) == 1 else "ambiguous")
        return {"outcome": outcome, "targets": targets,
                "retired": [t for t in targets if self.registry.is_retired(t)]}

    def alias_snapshot(self):
        """Every alias as bytes: canonical JSON rows, one a line, LF, in insertion order."""
        return b"".join(frozen(self._alias(i)) + b"\n" for i in range(len(self._aliases)))

    # ---- occurrence rows
    def _read(self, i):
        """Occurrence row i, verified again from the stored bytes."""
        blob = self._occ[i]
        try:
            _, own = _occ_checked(thawed(blob))
        except (IdentityError, ValueError, UnicodeDecodeError):
            raise IdentityError("crosswalk_changed", "the stored row is no longer one canonical row")
        if frozen(own) != blob or self._occ_at.get(blob) != i:
            raise IdentityError("crosswalk_changed", "the stored row no longer matches what was added")
        return own

    def _registered(self, own):
        self.registry.require(own["work"], "work")
        self.registry.require(own["version"], "expression")
        if own["from_version"] is not None:
            self.registry.require(own["from_version"], "expression")
        for k in ([own["provision_key"]] if own["provision_key"] is not None else []) + own["candidates"]:
            self.registry.require(k, "provision")

    def _old_side(self, own, tree):
        """The old side repeats the row on record that bound the old occurrence, and each
        old occurrence is accounted for once in a new tree."""
        j = self._slot.get((own["previous_generation"], own["old_occurrence"]))
        if j is None:
            raise IdentityError("crosswalk_no_old", "the old occurrence is not on record in that generation")
        was = self._read(j)
        if (was["work"], was["version"], was["address"], was["pexpr"]) != \
                (own["work"], own["from_version"], own["old_address"], own["old_pexpr"]):
            raise IdentityError("crosswalk_conflict", "the old side differs from the row on record")
        if was["provision_key"] != own["provision_key"]:
            raise IdentityError("crosswalk_conflict", "the old occurrence is on record under another key, "
                                                      "or under none while it is ambiguous")
        if (tree, own["old_occurrence"]) in self._old:
            raise IdentityError("crosswalk_conflict", "an old occurrence is accounted for once in a tree")
        return was

    def _earlier(self, a, b):
        """True when a is on record as built before b, directly or through others."""
        seen, todo = {a}, [a]
        while todo:
            for n in self._later.get(todo.pop(), ()):
                if n == b:
                    return True
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        return False

    def _order(self, old, tree):
        """The step this row adds to the order of the builds, or to the order of the trees
        inside one build. Generations are builds of the whole store: their order is one
        order for every tree, and a row may skip generations. Inside one generation a
        tree is compared only with another tree (an earlier version, or another form of
        the same version). Neither order may close a circle."""
        a, b = (_gen(old[0]), _gen(tree[0])) if old[0] != tree[0] else (old, tree)
        if a == b or (b not in self._later.get(a, ()) and self._earlier(b, a)):
            raise IdentityError("crosswalk_order", "the old side was built before the new one: in an "
                                                   "earlier generation, or in another tree of the same one")
        return a, b

    def add_occurrence(self, row):
        """Add one row (the same row again is not a second row). Returns a detached copy.
        A refused row leaves the log as it was."""
        blob, own = _occ_checked(row)
        self._registered(own)
        if blob in self._occ_at:
            return own
        o, key, occ = own["outcome"], own["provision_key"], own["new_occurrence"]
        tree = tuple(own[f] for f in TREE)
        slot = (own["generation"], occ)
        step = None
        if o == "retired" and not self.registry.is_retired(key):
            raise IdentityError("crosswalk_row", "retired: the key is retired in the registry first")
        if own["old_occurrence"] is not None:
            step = self._order(tuple(self._old_side(own, tree)[f] for f in TREE), tree)
        if occ is not None:
            if self._tree_of.get(occ, tree[1:]) != tree[1:]:
                raise IdentityError("crosswalk_conflict", "an occurrence key belongs to one tree")
            if o == "settled":
                was = self._read(self._open[slot]) if slot in self._open else None
                if was is None or any(was[f] != own[f] for f in ("address", "pexpr", "label", "candidates")):
                    raise IdentityError("crosswalk_settle", "a settlement repeats the one ambiguous row it "
                                                            "settles, and settles it once")
            elif slot in self._slot:
                raise IdentityError("crosswalk_conflict", "one occurrence has one row in a generation")
        if key is not None and (tree, key) in self._key_at:
            raise IdentityError("crosswalk_conflict", "one provision key is bound once in a tree")
        i = len(self._occ)
        if step is not None:
            self._later.setdefault(step[0], set()).add(step[1])
        self._occ_at[blob] = i
        self._occ.append(blob)
        self._by_gen.setdefault(own["generation"], []).append(i)
        self._by_version.setdefault((own["work"], own["version"]), []).append(i)
        if own["old_occurrence"] is not None:
            self._old[(tree, own["old_occurrence"])] = i
        if key is not None:
            self._key_at[(tree, key)] = i
        if occ is not None:
            self._tree_of[occ] = tree[1:]
            self._slot[slot] = i
            if o == "ambiguous":
                self._open[slot] = i
            else:
                self._open.pop(slot, None)
        return own

    @property
    def occurrences(self):
        """Detached copies of every occurrence row, in the order they were added."""
        return [self._read(i) for i in range(len(self._occ))]

    def generation(self, generation):
        """Detached copies of the rows of one generation, in the order they were added."""
        if not generation_ok(generation):
            return []
        return [self._read(i) for i in self._by_gen.get(generation, ())]

    def unsettled(self, generation):
        """The ambiguous rows of one generation that no row has settled: the review queue."""
        if not generation_ok(generation):
            return []
        return [self._read(i) for (g, _), i in sorted(self._open.items(), key=lambda kv: kv[1])
                if g == generation and type(g) is type(generation)]

    def sightings(self, work, version, rendition=None):
        """For every provision key seen in this version of the work: where it was last seen
        with a key, in this rendition if it was ever seen there, else in any other form of
        the version. A key that went missing or ambiguous in a later build stays here, so
        a later build can find it again. Retired keys stay too: an old version keeps them."""
        last, own = {}, {}
        if type(work) is not str or type(version) is not str:
            return last
        for i in self._by_version.get((work, version), ()):
            r = self._read(i)
            if r["provision_key"] is not None and r["new_occurrence"] is not None:
                s = {"occurrence": r["new_occurrence"], "address": r["address"], "pexpr": r["pexpr"],
                     "label": r["label"], "generation": r["generation"], "rendition": r["rendition"],
                     "same_rendition": r["rendition"] == rendition}
                last[r["provision_key"]] = s
                if s["same_rendition"]:
                    own[r["provision_key"]] = s
        return {k: own.get(k, v) for k, v in last.items()}

    def seen_at(self, work, version, address):
        """The provision keys on record at this address in this version of the work, over
        every generation and form, sorted. A lineage event names its endpoints by address,
        as the trees stood when it was recorded; this is how such an address is read once a
        parser has moved the node. Rows without a key or without a new side name nothing."""
        keys = set()
        if type(work) is not str or type(version) is not str or type(address) is not str:
            return []
        for i in self._by_version.get((work, version), ()):
            r = self._read(i)
            if r["provision_key"] is not None and r["new_occurrence"] is not None and r["address"] == address:
                keys.add(r["provision_key"])
        return sorted(keys)

    def snapshot(self):
        """Every occurrence row as bytes: canonical JSON rows, one a line, LF, insertion order."""
        return b"".join(frozen(self._read(i)) + b"\n" for i in range(len(self._occ)))

    @classmethod
    def from_blobs(cls, registry, aliases=b"", occurrences=b""):
        """Load both logs over a registry; a malformed line, an edited row, a key the
        registry does not hold, a broken rule or a repeated row is refused."""
        out = cls(registry)
        for blob, add, log, code in ((aliases, out.add_alias, out._aliases, "alias_changed"),
                                     (occurrences, out.add_occurrence, out._occ, "crosswalk_changed")):
            for row in _lines(blob, code):
                before = len(log)
                add(row)
                if len(log) == before:
                    raise IdentityError(code, "a snapshot holds each row once")
        return out
