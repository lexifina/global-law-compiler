"""Revocations. Rights override retention (decision D); a roll-back is subject to the
revocations in force (decision S11). A withdrawal is a tombstone: one small permanent
record per source, kept outside every release and never rolled back."""
import datetime
import json
import re

from . import fs
from .canon import canonical_json, is_key
from .errors import StoreError
from .manifest import identity_snapshots

DATE_BASES = ("publisher", "first_seen_absent", "amending_act")
_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
_TIME = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")


def check_tombstone(t):
    """The stored form of a source tombstone, or StoreError.

    Required: source_sha256 (or subject with subject_kind "source", the identity
    contract's form), reason (one token; the closed list of reasons belongs to the
    identity contract and is not repeated here), observed_at (when the withdrawal was
    seen, UTC to the second, always), date_basis, on (YYYY-MM-DD; null only when the
    basis is first_seen_absent), text_retained (true or false). Other fields are kept."""
    if not isinstance(t, dict):
        raise StoreError("a tombstone is a mapping")
    t = dict(t)
    if "source_sha256" not in t and t.get("subject_kind") == "source":
        t["source_sha256"] = t.get("subject")
    if not is_key(t.get("source_sha256")):
        raise StoreError("tombstone: source_sha256 must be the SHA-256 of the withdrawn source")
    if t.get("subject_kind", "source") != "source":
        raise StoreError("tombstone: expected a source subject")
    if "subject" in t and t["subject"] != t["source_sha256"]:
        raise StoreError("tombstone: subject disagrees with source_sha256")
    reason = t.get("reason")
    if not isinstance(reason, str) or not reason or len(reason.split()) != 1 or reason != reason.strip():
        raise StoreError("tombstone: reason must be one token")
    if not isinstance(t.get("observed_at"), str) or not _TIME.fullmatch(t["observed_at"]):
        raise StoreError("tombstone: observed_at is required (UTC, YYYY-MM-DDTHH:MM:SSZ)")
    if t.get("date_basis") not in DATE_BASES:
        raise StoreError(f"tombstone: date_basis must be one of {', '.join(DATE_BASES)}")
    on = t.get("on")
    if on is None:
        if t["date_basis"] != "first_seen_absent":
            raise StoreError("tombstone: a date is required unless the source was first seen absent")
    elif not isinstance(on, str) or not _DATE.fullmatch(on):
        raise StoreError("tombstone: on must be YYYY-MM-DD or null")
    try:
        datetime.datetime.fromisoformat(t["observed_at"])
        if on is not None:
            datetime.date.fromisoformat(on)
    except ValueError as exc:
        raise StoreError("tombstone: invalid date or UTC time") from exc
    t["on"] = on
    if not isinstance(t.get("text_retained"), bool):
        raise StoreError("tombstone: text_retained must be true or false")
    return t


class RevokeMixin:
    """Source tombstones and the removal of text built on a withdrawn source."""

    def _revocation_stamp(self):
        """Changes whenever a revocation is added or changed (one folder listing)."""
        return tuple((n, st.st_mtime_ns, st.st_size) for n, st in fs.scan(self.root, ("revocations",)))

    def revocations(self):
        """{source sha256: tombstone} of every revocation in force. A file in
        revocations/ that cannot be understood is an error, never skipped."""
        out = {}
        for name in fs.names(self.root, ("revocations",)):
            sha = name[:-5]
            if not name.endswith(".json") or not is_key(sha):
                raise StoreError(f"revocations/{name}: not a tombstone file")
            t = self._read_json(("revocations", name))
            if not isinstance(t, dict) or t.get("source_sha256") != sha:
                raise StoreError(f"revocations/{name}: not the tombstone of that source")
            out[sha] = check_tombstone(t)
        return out

    def _source_list(self, key):
        data = self.read_blob(key, check=True)  # re-hashed: the list decides what is withdrawn
        try:
            sources = json.loads(data)
        except ValueError:
            sources = None
        if not isinstance(sources, list) or not all(is_key(s) for s in sources):
            raise StoreError(f"source list is not a JSON array of SHA-256 values: {key}")
        return sources

    def _withdrawn_units(self, manifest, revoked=None, tolerant=False, unchecked=None):
        """{unit: [tombstones]} for each unit whose source list holds a revoked source.
        tolerant=True skips a unit whose source list is no longer in the store and adds
        its name to the set `unchecked`, when one is given."""
        revoked = self.revocations() if revoked is None else revoked
        gone = {}
        if not revoked:
            return gone
        for unit, rec in manifest["units"].items():
            if tolerant and not self.has_object(rec["source_list"]):
                if unchecked is not None:
                    unchecked.add(unit)
                continue
            hit = sorted(set(self._source_list(rec["source_list"])) & set(revoked))
            if hit:
                gone[unit] = [revoked[s] for s in hit]
        return gone

    def _unit_objects(self, rec):
        """The tree of a unit and its tables, as far as the tree is still in the store."""
        keys = {rec["tree"]}
        if self.has_object(rec["tree"]):
            keys.update(t["sha256"] for t in self.read_tree(rec["tree"])["tables"].values())
        return keys

    def revoke(self, tombstones):
        """Record the withdrawal of sources (one tombstone or a list of them).

        A tombstone is permanent: it is kept in <root>/revocations/, outside every
        release, and no roll-back ever removes it. From this call on, a unit built on
        a withdrawn source is refused by every reader, and a release holding such a
        unit can no longer be staged, promoted or rolled back to. The release pointer
        is never rewritten here.

        text_retained false means the text itself must go: the trees and tables of the
        affected units are removed from the store at once, in the current, previous,
        staging and retired releases, unless an unaffected unit needs the same object.
        What this can not reach goes with a later collection (README, limits of a
        withdrawal).
        A source once recorded with text_retained false can not be set back to true.

        The tombstone is written first and the removal is decided afterwards, from
        sealed manifests only. When a release's manifest is damaged the call ends in
        StoreError with the tombstone in force and nothing removed; once the sealed
        manifest is back, the same call completes the removal. So it does when the
        removal itself is interrupted: tables are removed first and trees last.

        Returns {"affected": {release: [units hit by this call]}, "purged": [keys]}."""
        self._need_writer()
        if isinstance(tombstones, dict):
            tombstones = [tombstones]
        rows = [check_tombstone(t) for t in tombstones]
        with self.writer_lock():
            have = self.revocations()
            new = {}
            for t in rows:
                sha = t["source_sha256"]
                old = new.get(sha, have.get(sha))
                if old is not None and old["text_retained"] is False and t["text_retained"] is True:
                    raise StoreError(f"source {sha}: its text was already removed; "
                                     "text_retained can not go back to true")
                new[sha] = {**(old or {}), **t}
            for sha, t in sorted(new.items()):
                self._write_file(("revocations", sha + ".json"), canonical_json(t) + b"\n")
                self._ledger("revoke", source_sha256=sha, reason=t["reason"], on=t["on"],
                             date_basis=t["date_basis"], text_retained=t["text_retained"])
            in_force = {**have, **new}
            pointer = self.pointer()
            live = [r for r in (pointer["current"], pointer["previous"], pointer["staging"]) if r]
            affected, purge, keep, trees = {}, set(), set(), set()
            if pointer.get("registry"):
                keep.add(pointer["registry"]["snapshot"])
            for record, tolerant in [(r, False) for r in live] + [(r, True) for r in pointer["retired"]]:
                manifest = self._sealed_manifest(record)
                keep.update(identity_snapshots(manifest).values())
                if manifest.get("overlay_digest"):
                    keep.add(manifest["overlay_digest"])
                if not tolerant:
                    hit = self._withdrawn_units(manifest, revoked=new)
                    if hit:
                        affected[record["release"]] = sorted(hit)
                gone = self._withdrawn_units(manifest, revoked=in_force, tolerant=tolerant)
                for unit, rec in manifest["units"].items():
                    if tolerant and not self.has_object(rec["source_list"]):
                        continue
                    keep.add(rec["source_list"])
                    objects = self._unit_objects(rec)
                    if any(t["text_retained"] is False for t in gone.get(unit, ())):
                        purge |= objects
                        trees.add(rec["tree"])
                    else:
                        keep |= objects
            # Trees go last: a tree names its tables, so a removal that stops half-way
            # still finds the remaining tables when the same call is made again.
            order = sorted(purge - keep, key=lambda k: (k in trees, k))
            purged = sorted(k for k in order if self._remove_object(k))
            if purged:
                self._ledger("purge", objects=len(purged), releases=sorted(affected))
            return {"affected": affected, "purged": purged}
