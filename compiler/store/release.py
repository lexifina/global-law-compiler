"""Releases: staging, sign-off, promotion in one step, roll-back, two generations."""
import json
import os
import time

from . import fs
from .canon import canonical_json, sha256_hex
from .errors import StoreError, Withdrawn
from .manifest import check_release_id, identity_snapshots, validate_manifest
from .registry import check_identity, mark_of, successor_name

# Decision L: check space first. Staging is refused when less than this is free.
DEFAULT_MIN_FREE_BYTES = 30 * 1024 ** 3


def _now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


class ReleaseMixin:
    """Staging, sign-off, promotion, roll-back and the two generations kept."""

    def _manifest_bytes(self, release):
        check_release_id(release)
        try:
            return fs.read_bytes(self.root, ("releases", release, "manifest.json"))
        except (FileNotFoundError, NotADirectoryError):
            raise StoreError(f"no such release: {release}") from None

    def _release_exists(self, release):
        check_release_id(release)
        try:
            with fs.folder(self.root, ("releases", release)):
                return True
        except FileNotFoundError:
            return False

    def read_manifest(self, release):
        """The manifest file of a release, parsed. Kept for retired releases too (replay).
        The bytes are not compared with the sealed digest here: see _sealed_manifest."""
        try:
            return json.loads(self._manifest_bytes(release))
        except ValueError:
            raise StoreError(f"release {release}: manifest is not readable as JSON") from None

    def _sealed_manifest(self, record):
        """The manifest of a release the pointer names, only when its bytes are the
        sealed ones. Whatever decides which objects stay or go reads it this way."""
        data = self._manifest_bytes(record["release"])
        if sha256_hex(data) != record["manifest_sha256"]:
            raise StoreError(f"release {record['release']}: manifest differs from its sealed digest")
        try:
            return json.loads(data)
        except ValueError:
            raise StoreError(f"release {record['release']}: manifest is not readable as JSON") from None

    def _sign_off(self, release):
        """(record, SHA-256 of the file) of a release's sign-off, or (None, None)."""
        check_release_id(release)
        try:
            data = fs.read_bytes(self.root, ("releases", release, "signoff.json"))
        except (FileNotFoundError, NotADirectoryError):
            return None, None
        try:
            record = json.loads(data)
        except ValueError:
            raise StoreError(f"release {release}: sign-off is not readable as JSON") from None
        if not isinstance(record, dict):
            raise StoreError(f"release {release}: sign-off is not a record")
        return record, sha256_hex(data)

    def free_bytes(self):
        """Bytes free on the store's disk for an unprivileged writer."""
        st = os.statvfs(self.root)
        return st.f_bavail * st.f_frsize

    def check_space(self, needed_bytes=0, min_free_bytes=DEFAULT_MIN_FREE_BYTES):
        """Refuse work that would leave less than `min_free_bytes` free on the store's disk.
        Returns the free bytes; raises StoreError otherwise. Changes nothing."""
        free = self.free_bytes()
        if free - needed_bytes < min_free_bytes:
            raise StoreError(f"not enough free space: {free} bytes free, {needed_bytes} needed, "
                             f"{min_free_bytes} to stay free")
        return free

    def _needed_objects(self, manifest, skip_units=()):
        """Every object a release needs; raises StoreError naming the first one missing.
        Units in `skip_units` (withdrawn) keep only their source list. Every snapshot
        the identity record names is needed, not the registry's alone."""
        keys = set(identity_snapshots(manifest).values())
        if manifest.get("overlay_digest"):
            keys.add(manifest["overlay_digest"])
        for unit, rec in manifest["units"].items():
            keys.add(rec["source_list"])
            if unit in skip_units:
                continue
            keys.add(rec["tree"])
            if not self.has_object(rec["tree"]):
                raise StoreError(f"unit {unit}: tree object not in the store: {rec['tree']}")
            keys.update(t["sha256"] for t in self.read_tree(rec["tree"])["tables"].values())
        for key in sorted(keys):
            if not self.has_object(key):
                raise StoreError(f"release {manifest['release']}: object not in the store: {key}")
        return keys

    def _refuse_withdrawn(self, manifest, what):
        gone = self._withdrawn_units(manifest)
        if gone:
            unit = sorted(gone)[0]
            t = gone[unit][0]
            raise Withdrawn(
                f"{what} refused: release {manifest['release']} unit {unit} was built on a source "
                f"withdrawn since ({t['reason']}, {t.get('on') or 'date not published'}); "
                f"{len(gone)} unit(s) affected", unit=unit, tombstones=gone[unit])

    def stage_release(self, manifest, min_free_bytes=DEFAULT_MIN_FREE_BYTES, successor=None):
        """Seal `manifest` as the one staging release (the temporary third generation).

        Checked first, in this order, and nothing is created when any check fails:
        the manifest's form, free space (decision L), no other release staging, the
        release id unused (a sealed manifest is never replaced), no unit built on a
        withdrawn source, every object present (each snapshot the identity record names
        included), the identity record (registry.py: every snapshot re-hashed and counted).
        Returns {"release", "manifest_sha256"}. Nothing is promoted here."""
        self._need_writer()
        validate_manifest(manifest)
        release = manifest["release"]
        with self.writer_lock():
            self.check_space(0, min_free_bytes)
            state = self.pointer()
            if state["staging"]:
                raise StoreError(f"a release is already staging: {state['staging']['release']}")
            if self._release_exists(release):
                raise StoreError(f"release id already used; a sealed manifest is never replaced: {release}")
            self._refuse_withdrawn(manifest, "staging")
            self._needed_objects(manifest)
            check_identity(self, manifest, state["registry"], successor)
            data = json.dumps(manifest, indent=1, sort_keys=True, ensure_ascii=False).encode("utf-8") + b"\n"
            record = {"release": release, "manifest_sha256": sha256_hex(data)}
            fs.make_folder(self.root, ("releases", release))
            try:
                self._write_file(("releases", release, "manifest.json"), data, replace=False)
                self._write_file(("staging",), canonical_json(record) + b"\n")
            except BaseException:
                fs.remove_folder(self.root, ("releases", release))
                raise
            self._ledger("stage", release=release, manifest_sha256=record["manifest_sha256"],
                         units=len(manifest["units"]), free_bytes=self.free_bytes(),
                         registry_check=successor_name(successor))
        return record

    def discard_staging(self, release):
        """Drop the staging release (its objects become collectable). Never a promoted one."""
        self._need_writer()
        with self.writer_lock():
            staging = self.pointer()["staging"]
            if not staging or staging["release"] != release:
                raise StoreError(f"not the staging release: {release}")
            fs.remove(self.root, ("staging",))
            fs.remove_folder(self.root, ("releases", release))
            self._ledger("discard", release=release)

    def sign_off(self, release, role, statement):
        """Record the sign-off beside the manifest. `role` is a role or job name, never a
        person. The record names the manifest digest it was given for; promotion refuses
        a sign-off given for another manifest. Only the staging release can be signed off,
        and only while its manifest is the sealed one: once a release is promoted its
        sign-off is never written again. Until then a later sign-off replaces an earlier."""
        self._need_writer()
        for name, v in (("role", role), ("statement", statement)):
            if not isinstance(v, str) or not v.strip():
                raise StoreError(f"sign-off needs a {name}")
        with self.writer_lock():
            staging = self.pointer()["staging"]
            if not staging or staging["release"] != release:
                raise StoreError(f"not the staging release: {release}")
            self._sealed_manifest(staging)
            record = dict(staging, role=role, statement=statement, at=_now())
            self._write_file(("releases", release, "signoff.json"),
                             json.dumps(record, indent=1, sort_keys=True).encode("utf-8") + b"\n")
            self._ledger("sign_off", release=release, role=role)
        return record

    def read_sign_off(self, release):
        """The sign-off record of a release, or None."""
        return self._sign_off(release)[0]

    def generations(self):
        """The complete generations kept: current and previous, two at most."""
        p = self.pointer()
        return [r for r in (p["current"], p["previous"]) if r]

    def _check_complete(self, record, what):
        """A release may become current only if its manifest is the sealed one and still
        valid, none of its sources is withdrawn and every object is present. The manifest
        file is read once: the bytes that were compared with the digest are the bytes
        every later check and the registry mark are taken from."""
        release = record["release"]
        data = self._manifest_bytes(release)
        if sha256_hex(data) != record["manifest_sha256"]:
            raise StoreError(f"{what} refused: manifest of {release} differs from its sealed digest")
        try:
            manifest = json.loads(data)
        except ValueError:
            raise StoreError(f"{what} refused: manifest of {release} is not readable as JSON") from None
        try:
            validate_manifest(manifest)
        except StoreError as e:
            raise StoreError(f"{what} refused: {e}") from None
        self._refuse_withdrawn(manifest, what)
        self._needed_objects(manifest)
        return manifest

    def promote(self, release, successor=None):
        """Make the staging release current, in one step (one rename of the pointer file).

        The release that was current becomes previous; the one that was previous is
        retired: its manifest is kept for replay, its objects become collectable.
        Refused, with nothing changed, unless the release is the staging one, carries a
        sign-off for exactly its sealed manifest, is still valid and complete, has no
        withdrawn source, every snapshot of its identity record is present and matches its
        key and its stated rows, and its registry snapshot follows the newest one ever promoted.
        The ledger line of the promotion carries the SHA-256 of the sign-off file it was
        given. Returns the new pointer."""
        self._need_writer()
        with self.writer_lock():
            state = self.pointer()
            staging = state["staging"]
            if not staging or staging["release"] != release:
                raise StoreError(f"not the staging release: {release}")
            signed, signed_digest = self._sign_off(release)
            if not signed:
                raise StoreError(f"promotion refused: release {release} has no sign-off")
            if signed.get("manifest_sha256") != staging["manifest_sha256"]:
                raise StoreError(f"promotion refused: sign-off of {release} is for another manifest")
            manifest = self._check_complete(staging, "promotion")
            check_identity(self, manifest, state["registry"], successor, what="promotion")
            retired = state["retired"] + ([state["previous"]] if state["previous"] else [])
            self._switch(staging, state["current"], retired, state["sequence"] + 1,
                         registry=mark_of(manifest))
            fs.remove(self.root, ("staging",))
            self._ledger("promote", release=release, manifest_sha256=staging["manifest_sha256"],
                         signoff_sha256=signed_digest,
                         previous=(state["current"] or {}).get("release"),
                         sequence=state["sequence"] + 1,
                         registry_check=successor_name(successor))
        return self.pointer()

    def rollback(self, successor=None):
        """Swap current and previous, in one step (one rename of the pointer file).

        Only the pointer moves: revocations and the registry mark are never rolled back.
        Refused, with nothing changed, when there is no previous release, when the release
        to return to was built on a source withdrawn since (decision S11), when it is no
        longer valid or complete (a snapshot of its identity record absent or changed
        counts), or when its registry snapshot does not lie on the chain
        of the newest registry ever promoted. Returns the new pointer."""
        self._need_writer()
        with self.writer_lock():
            state = self.pointer()
            if not state["previous"]:
                raise StoreError("roll-back refused: there is no previous release")
            manifest = self._check_complete(state["previous"], "roll-back")
            check_identity(self, manifest, state["registry"], successor, what="roll-back",
                           older=True)
            self._switch(state["previous"], state["current"], state["retired"],
                         state["sequence"] + 1, registry=state["registry"])
            self._ledger("rollback", release=state["previous"]["release"],
                         replaced=state["current"]["release"], sequence=state["sequence"] + 1,
                         registry_check=successor_name(successor))
        return self.pointer()

    def write_draft(self, release, name, data):
        """Generated formal drafts of a release go to drafts/<release>/<name> (review
        material, never part of a release and never collected). Returns the path."""
        self._need_writer()
        check_release_id(release)
        check_release_id(name)
        with self.writer_lock():
            with fs.folder(self.root, ("drafts",)):
                pass
            with fs.folder(self.root, ("drafts", release), create=True):
                pass
            self._write_file(("drafts", release, name), bytes(data))
        return self.root / "drafts" / release / name
