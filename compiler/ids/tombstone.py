"""Tombstones (table 13, decision S8): the permanent, minimal record that a source was
withdrawn or a key retired. A row holds no free text. Rows are only ever added; when two
rows about one subject disagree, the one that revokes the text wins, and no later release,
rebuild or roll-back reopens it.

The set keeps its rows as canonical bytes and hands out detached copies only, so no caller
ever holds a reference into it; every read checks the stored row against its own key."""
from .canon import (MINTED, IdentityError, frozen, canonical_json, hashed_key, is_date, is_minted,
                    is_sha256, is_utc_time, norm_text, thawed)

SOURCE_REASONS = ("anonymisation", "publisher_removed", "court_order", "duplicate", "licence", "unknown")
KEY_REASONS = ("repealed", "split", "merged", "removed", "source_withdrawn", "unknown")
DATE_BASES = ("publisher", "first_seen_absent", "amending_act")
FIELDS = ("subject", "subject_kind", "on", "observed_at", "date_basis", "reason", "by", "text_retained")
BY_MAX = 256


def _by_ok(by):
    """`by` names what did it: a key or an official identifier on one line, never prose."""
    if type(by) is not str or not by or len(by) > BY_MAX or any(ord(c) < 32 or ord(c) == 127 for c in by):
        return False
    return norm_text(by) == by


def tombstone(subject, subject_kind, on, observed_at, date_basis, reason, by, text_retained):
    """One tombstone row. `on`: the day it took effect (may be unknown only when the basis
    is first_seen_absent). `observed_at`: when we saw it, always required. `by`: what did
    it (an act's key or official identifier, a lineage event key); required for a repeal."""
    if subject_kind == "source" and type(subject_kind) is str:
        ok, reasons = is_sha256(subject), SOURCE_REASONS
    elif type(subject_kind) is str and subject_kind in MINTED:
        ok, reasons = is_minted(subject, subject_kind), KEY_REASONS
    else:
        raise IdentityError("tombstone_subject", "the subject kind is source, work, expression or provision")
    if not ok:
        raise IdentityError("tombstone_subject", "the subject is a source hash or a registered key")
    if type(reason) is not str or reason not in reasons:
        raise IdentityError("tombstone_reason", "the reason comes from the closed list")
    if not is_utc_time(observed_at):
        raise IdentityError("tombstone_observed_at", "the time we observed it is required (UTC, seconds)")
    if type(date_basis) is not str or date_basis not in DATE_BASES:
        raise IdentityError("tombstone_date_basis", "the date basis comes from the closed list")
    if on is None and date_basis != "first_seen_absent":
        raise IdentityError("tombstone_date", "a date is required unless it was first seen absent")
    if on is not None and not is_date(on):
        raise IdentityError("tombstone_date", "the date is a real day written YYYY-MM-DD")
    if by is not None and not _by_ok(by):
        raise IdentityError("tombstone_by", "a key or an official identifier, never prose")
    if reason == "repealed" and (by is None or on is None):
        raise IdentityError("tombstone_by", "a repeal says when and by what")
    if type(text_retained) is not bool:
        raise IdentityError("tombstone_text_retained", "true or false")
    row = {"subject": subject, "subject_kind": subject_kind, "on": on, "observed_at": observed_at,
           "date_basis": date_basis, "reason": reason, "by": by, "text_retained": text_retained}
    row["tombstone_id"] = tombstone_key(row)
    return row


def tombstone_key(row):
    return hashed_key("tombstone", [canonical_json({f: row[f] for f in FIELDS})])


def _checked(row):
    """The canonical bytes of a valid row and a private copy, taken from the caller once."""
    if type(row) is not dict:
        raise IdentityError("tombstone_changed", "a tombstone row is a mapping of the tombstone fields")
    try:
        blob = frozen(row)
    except IdentityError:
        raise IdentityError("tombstone_changed", "a tombstone row holds only plain values")
    own = thawed(blob)
    if set(own) != set(FIELDS) | {"tombstone_id"}:
        raise IdentityError("tombstone_changed", "a tombstone row has exactly the tombstone fields")
    made = tombstone(*[own[f] for f in FIELDS])            # the same checks as at creation
    if made["tombstone_id"] != own["tombstone_id"]:
        raise IdentityError("tombstone_changed", "a tombstone row is written once and never edited")
    return blob, own


class Tombstones:
    """The append-only set of tombstones. It is never rolled back with a release."""

    def __init__(self, rows=()):
        self._rows, self._by_subject, self._ids = [], {}, {}
        for r in rows:
            self.add(r)

    def add(self, row):
        """Add one row (the same row again is not a second row). Returns a detached copy."""
        blob, own = _checked(row)
        tid = own["tombstone_id"]
        if tid not in self._ids:
            self._ids[tid] = len(self._rows)
            self._by_subject.setdefault(own["subject"], []).append(len(self._rows))
            self._rows.append(blob)
        return own

    def _read(self, i):
        """Row i, verified again from the stored bytes: an edited store is refused, not believed."""
        blob = self._rows[i]
        _, own = _checked(thawed(blob))
        if frozen(own) != blob or self._ids.get(own["tombstone_id"]) != i:
            raise IdentityError("tombstone_changed", "the stored row no longer matches its key")
        return own

    @property
    def rows(self):
        """Detached copies of every row, in the order they were added."""
        return [self._read(i) for i in range(len(self._rows))]

    @property
    def ids(self):
        return set(self._ids)

    def of(self, subject):
        """Detached copies of the rows about one subject."""
        return [self._read(i) for i in self._by_subject.get(subject, ())] if type(subject) is str else []

    def revoked(self, subject):
        """Revocation wins: one row that does not retain the text is enough, for good."""
        return any(not r["text_retained"] for r in self.of(subject))

    def check_served(self, source_hashes):
        """No release, rebuild or roll-back may serve text of a revoked source. Every hash
        must be in the one written form, so that a variant spelling cannot slip past."""
        for h in tuple(source_hashes):
            if not is_sha256(h):
                raise IdentityError("bad_source_key", "a source is named by its SHA-256 in lower-case hex")
            if self.revoked(h):
                raise IdentityError("revoked_text_served", h)

    def check_extends(self, previous_rows):
        """Every tombstone ever published must still be here, unchanged."""
        for r in tuple(previous_rows):
            _, own = _checked(r)
            if own["tombstone_id"] not in self._ids:
                raise IdentityError("tombstone_removed", own["tombstone_id"])
            if self._read(self._ids[own["tombstone_id"]]) != own:
                raise IdentityError("tombstone_changed", own["tombstone_id"])

    def snapshot(self):
        """The whole set as bytes: canonical JSON rows, one a line, LF, in insertion order."""
        return b"".join(frozen(self._read(i)) + b"\n" for i in range(len(self._rows)))

    @classmethod
    def from_blob(cls, blob):
        """Load a snapshot; any malformed line or edited row is refused."""
        data = bytes(blob)
        if data and not data.endswith(b"\n"):
            raise IdentityError("tombstone_changed", "a snapshot ends with a line end")
        out = cls()
        for line in data.split(b"\n")[:-1]:
            try:
                row = thawed(line)
            except (ValueError, UnicodeDecodeError):
                raise IdentityError("tombstone_changed", "a snapshot line is one canonical JSON row")
            if type(row) is not dict or frozen(row) != line:
                raise IdentityError("tombstone_changed", "a snapshot line is one canonical JSON row")
            before = len(out._rows)
            out.add(row)
            if len(out._rows) == before:
                raise IdentityError("tombstone_changed", "a snapshot holds each row once")
        return out
