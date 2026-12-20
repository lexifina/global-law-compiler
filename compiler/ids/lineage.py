"""Lineage (table 10, decision S4): what happened to provisions between two versions of
one work. Only an evidenced change is an accepted edge; equal text alone is a candidate.
One event groups its predecessor and successor sets. A correction is a new event that
names the one it supersedes; the old event and its targets stay on record. "Same" is
never stored: it is what remains when no event applies. A repeal is not an event here:
it retires the provision key in the registry with a tombstone."""
import unicodedata

from .canon import IdentityError, canonical_json, frozen, hashed_key, is_date, is_key, is_sha256, ordered, thawed

RELATIONS = {  # relation: (predecessors, successors); None = two or more
    "renumbered": (1, 1), "moved": (1, 1), "split": (1, None), "merged": (None, 1)}
SOURCES = ("publisher_marks", "amending_act", "text_comparison", "reader_confirmed")
FIELDS = ("work", "from_version", "to_version", "relation", "predecessors", "successors", "date",
          "source", "evidence", "confidence", "state", "supersedes")


def _name(s):
    """A non-empty, well-formed string in NFC: one written form for one name."""
    if type(s) is not str or not s or not unicodedata.is_normalized("NFC", s):
        return False
    try:
        s.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def _evidence(ev, source):
    """A private copy of the evidence, or None. Evidence points at something held: a span
    of an extracted text in bytes (the publisher's mark or the amending words), an official
    identifier with its provision, or, for a reader's confirmation only, the review."""
    if type(ev) is not dict:
        return None
    names = set(ev)
    if source == "reader_confirmed":
        return {"review": ev["review"]} if names == {"review"} and _name(ev["review"]) else None
    if names == {"text", "start", "end"}:
        if is_sha256(ev["text"]) and type(ev["start"]) is int and type(ev["end"]) is int \
                and 0 <= ev["start"] < ev["end"]:
            return {"text": ev["text"], "start": ev["start"], "end": ev["end"]}
        return None
    if names in ({"scheme", "value"}, {"scheme", "value", "provision"}) and all(_name(v) for v in ev.values()):
        return {k: ev[k] for k in sorted(names)}
    return None


def _side(seq, want, relation):
    got = ordered(seq, "lineage_shape", "predecessors and successors are lists of addresses")
    if not all(_name(a) for a in got) or len(set(got)) != len(got):
        raise IdentityError("lineage_shape", "an address is a non-empty string, named once")
    if (want is None and len(got) < 2) or (want is not None and len(got) != want):
        raise IdentityError("lineage_shape", f"{relation}: wrong number of predecessors or successors")
    return sorted(got)


def event(work, from_version, to_version, relation, predecessors, successors, date, source,
          evidence, confidence=None, supersedes=None):
    """One lineage event. `predecessors` are addresses in the earlier version, `successors`
    in the later one; both are sets, kept sorted. `confidence` is in thousandths (an exact
    integer), required for a text comparison, which never gives more than a candidate.
    Every argument is read once and copied: the row shares nothing with the caller."""
    if not (_name(work) and _name(from_version) and _name(to_version)) or from_version == to_version:
        raise IdentityError("lineage_step", "an event lies between two different versions of one work")
    if type(relation) is not str or relation not in RELATIONS:
        raise IdentityError("lineage_relation", f"{relation!r} is not stored")
    if type(source) is not str or source not in SOURCES:
        raise IdentityError("lineage_source", repr(source)[:60])
    own = _evidence(evidence, source)
    if own is None:
        raise IdentityError("lineage_no_evidence", "an edge needs evidence that we hold, of the kind its source gives")
    if source == "text_comparison":
        if type(confidence) is not int or not 0 <= confidence <= 1000:
            raise IdentityError("lineage_confidence", "a text comparison states its confidence in thousandths")
    elif confidence is not None:
        raise IdentityError("lineage_confidence", "only a text comparison carries a confidence")
    want_p, want_s = RELATIONS[relation]
    pre, suc = _side(predecessors, want_p, relation), _side(successors, want_s, relation)
    if relation in ("renumbered", "moved") and pre == suc:
        raise IdentityError("lineage_shape", "nothing changed: same is never stored")
    if date is not None and not is_date(date):
        raise IdentityError("lineage_date", "the date is a civil day written YYYY-MM-DD in ASCII digits")
    if supersedes is not None and not is_key(supersedes, "lineage"):
        raise IdentityError("lineage_supersedes", "a correction names the event it supersedes by its key")
    row = {"work": work, "from_version": from_version, "to_version": to_version, "relation": relation,
           "predecessors": pre, "successors": suc, "date": date, "source": source,
           "evidence": own, "confidence": confidence,
           "state": "candidate" if source == "text_comparison" else "accepted", "supersedes": supersedes}
    row["event_id"] = event_key(row)
    return row


def event_key(row):
    """The key of an event: the hash of its twelve fields, the state included."""
    return hashed_key("lineage", [canonical_json({f: row[f] for f in FIELDS})])


def _checked(row):
    """The canonical bytes of a valid event and a private copy, taken from the caller once."""
    if type(row) is not dict:
        raise IdentityError("lineage_changed", "an event is a mapping of the lineage fields")
    try:
        blob = frozen(row)
    except IdentityError:
        raise IdentityError("lineage_changed", "an event holds only plain values")
    own = thawed(blob)
    if set(own) != set(FIELDS) | {"event_id"} or own["event_id"] != event_key(own):
        raise IdentityError("lineage_changed", "an event is written once; correct it by a new event")
    made = event(*[own[f] for f in FIELDS[:9]], confidence=own["confidence"], supersedes=own["supersedes"])
    if made["state"] != own["state"]:
        raise IdentityError("lineage_state", "a text comparison is a candidate, never accepted")
    if made != own:
        raise IdentityError("lineage_changed", "an event is kept in its one canonical form")
    return blob, own


def _step(row):
    return (row["work"], row["from_version"], row["to_version"])


class Lineage:
    """The append-only log of events. Rows are kept as canonical bytes; every row handed
    out is a detached copy, read again from the stored bytes and checked against its key."""

    def __init__(self, rows=()):
        self._rows, self._ids, self._by_step, self._superseded = [], {}, {}, {}
        for r in ordered(rows, "lineage_changed", "the log is loaded from a list of events"):
            self.add(r)

    def _read(self, i):
        blob = self._rows[i]
        _, own = _checked(thawed(blob))
        if frozen(own) != blob or self._ids.get(own["event_id"]) != i:
            raise IdentityError("lineage_changed", "a stored event no longer matches its key")
        return own

    def _of(self, step):
        """Every event of one step, read again from the store, with the corrections among them."""
        if sum(len(v) for v in self._by_step.values()) != len(self._rows) or len(self._ids) != len(self._rows):
            raise IdentityError("lineage_changed", "the stored events no longer match their index")
        rows = [self._read(i) for i in self._by_step.get(step, ())]
        if any(_step(r) != step for r in rows):
            raise IdentityError("lineage_changed", "a stored event is filed under another step")
        return rows, {r["supersedes"] for r in rows if r["supersedes"] is not None}

    @staticmethod
    def _no_clash(rows):
        """Events in force for one step share no predecessor and no successor: two events
        about one address cannot both hold. A merger is one event with all its parts."""
        for side in ("predecessors", "successors"):
            seen = set()
            for r in rows:
                for a in r[side]:
                    if a in seen:
                        raise IdentityError("lineage_conflict", f"{a!r} has two events in force ({side})")
                    seen.add(a)
        return rows

    def _in_force(self, step, state):
        rows, gone = self._of(step)
        return [r for r in rows if r["state"] == state and r["event_id"] not in gone]

    def add(self, row):
        """Append one event (the same event again is not a second row). Refused with the
        log unchanged: a correction of an event that is not on record, of another step, or
        already corrected; a candidate that would cancel an accepted event; an accepted
        event that clashes with one in force. Returns a detached copy."""
        blob, own = _checked(row)
        eid, step, target = own["event_id"], _step(own), own["supersedes"]
        if eid in self._ids:
            return self._read(self._ids[eid])
        rows, gone = self._of(step)
        if target is not None:
            old = next((r for r in rows if r["event_id"] == target), None)
            if old is None:
                raise IdentityError("lineage_supersedes", "the corrected event must be on record for the same step")
            if target in gone:
                raise IdentityError("lineage_supersedes", "that event is already corrected; correct the correction")
            if old["state"] == "accepted" and own["state"] != "accepted":
                raise IdentityError("lineage_supersedes", "a candidate never cancels an accepted event")
        if own["state"] == "accepted":
            gone = gone | ({target} if target is not None else set())
            self._no_clash([r for r in rows if r["state"] == "accepted" and r["event_id"] not in gone] + [own])
        self._ids[eid] = len(self._rows)
        self._by_step.setdefault(step, []).append(len(self._rows))
        self._rows.append(blob)
        return own

    @property
    def rows(self):
        """Detached copies of every event, in the order they were added."""
        return [self._read(i) for i in range(len(self._rows))]

    @property
    def ids(self):
        return set(self._ids)

    def accepted(self, work, from_version, to_version):
        """The accepted events in force for one step between versions, in a fixed order."""
        rows = self._no_clash(self._in_force((work, from_version, to_version), "accepted"))
        return sorted(rows, key=lambda r: (r["predecessors"], r["event_id"]))

    def candidates(self, work, from_version, to_version):
        """The candidates still open for one step: never an edge, only work for a reader."""
        rows = self._in_force((work, from_version, to_version), "candidate")
        return sorted(rows, key=lambda r: (r["predecessors"], r["event_id"]))

    def snapshot(self):
        """The whole log as bytes: canonical JSON rows, one a line, LF, in insertion order."""
        return b"".join(frozen(self._read(i)) + b"\n" for i in range(len(self._rows)))

    @classmethod
    def from_blob(cls, blob):
        """Load a snapshot; any malformed line, edited row, repeat or broken rule is refused."""
        if type(blob) not in (bytes, bytearray) or (blob and not bytes(blob).endswith(b"\n")):
            raise IdentityError("lineage_changed", "a snapshot is bytes and ends with a line end")
        out = cls()
        for line in bytes(blob).split(b"\n")[:-1]:
            try:
                row = thawed(line)
            except (ValueError, UnicodeDecodeError):
                raise IdentityError("lineage_changed", "a snapshot line is one canonical JSON row")
            if type(row) is not dict or frozen(row) != line:
                raise IdentityError("lineage_changed", "a snapshot line is one canonical JSON row")
            before = len(out._rows)
            out.add(row)
            if len(out._rows) == before:
                raise IdentityError("lineage_changed", "a snapshot holds each event once")
        return out
