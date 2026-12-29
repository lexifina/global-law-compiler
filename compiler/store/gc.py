"""Garbage collection (decision D): only objects that no kept release needs are
removed. Kept releases are the two complete generations (current, previous) and the
release being staged. A retired release keeps its manifest for replay; its objects
become collectable, the text of a unit before the source list that says what the text
was built on, except where a kept release needs the same text (README, limits of a
withdrawal)."""
import time

from .errors import StoreError
from .manifest import identity_snapshots


class GcMixin:
    """Collection of the objects that no kept release needs."""

    def reachable(self):
        """The keys of every object a kept release needs (current, previous, staging):
        every snapshot their identity records name (the registry's and, in a five-store
        record, those of aliases, occurrences, lineage and tombstones), the newest
        registry ever promoted, overlay digests, the
        source list of every unit, and the tree and tables of every unit whose text
        may be kept. StoreError when a manifest is not the sealed one, or when a unit
        that is not withdrawn has lost its tree: nothing is collected from a store in
        that state."""
        pointer = self.pointer()
        keep = set()
        if pointer.get("registry"):
            keep.add(pointer["registry"]["snapshot"])
        revoked = self.revocations()
        for record in (pointer["current"], pointer["previous"], pointer["staging"]):
            if not record:
                continue
            manifest = self._sealed_manifest(record)
            keep.update(identity_snapshots(manifest).values())
            if manifest.get("overlay_digest"):
                keep.add(manifest["overlay_digest"])
            gone = self._withdrawn_units(manifest, revoked=revoked)
            for unit, rec in manifest["units"].items():
                keep.add(rec["source_list"])
                if any(t["text_retained"] is False for t in gone.get(unit, ())):
                    continue                    # the text must go: nothing of it is kept
                if not self.has_object(rec["tree"]):
                    if unit in gone:
                        continue
                    raise StoreError(f"collection refused: release {manifest['release']} "
                                     f"unit {unit} has lost its tree {rec['tree']}")
                keep.add(rec["tree"])
                keep.update(t["sha256"] for t in self.read_tree(rec["tree"])["tables"].values())
        return keep

    def _hold_until_text_is_gone(self, removed, spared):
        """Move from `removed` to `spared` what a withdrawal still needs in order to find
        text that stays: the tree of a unit of any release while one of its tables is spared,
        and its source list while its tree is spared. Text a kept release needs is found
        through that release's own source list. Returns the trees and the source lists of
        all units. StoreError when a manifest is not the sealed one."""
        trees, lists = set(), set()
        pointer = self.pointer()
        kept = [r for r in (pointer["current"], pointer["previous"], pointer["staging"]) if r]
        units = [rec for record in kept + pointer["retired"]
                 for rec in self._sealed_manifest(record)["units"].values()]
        for rec in units:
            trees.add(rec["tree"])
            lists.add(rec["source_list"])
        for tree in trees & removed:
            try:
                tables = {t["sha256"] for t in self.read_tree(tree)["tables"].values()}
            except StoreError:
                continue                        # a damaged tree names nothing: it can go
            if tables & spared:
                removed.discard(tree)
                spared.add(tree)
        for rec in units:
            if rec["tree"] in spared and rec["source_list"] in removed:
                removed.discard(rec["source_list"])
                spared.add(rec["source_list"])
        return trees, lists

    def gc(self, dry_run=False, grace_seconds=3600):
        """Remove the objects no kept release needs. Returns {"removed": [keys],
        "bytes": freed, "kept": count, "spared": count}; with dry_run nothing is
        removed and "removed" lists what would be.

        Runs under the exclusive writer lock, so no object is added meanwhile. An
        unreferenced object younger than `grace_seconds` is spared: it may belong to
        a build that has written its objects and not yet staged its manifest. The source
        list of a retired unit is spared as long as its text is spared, and goes after it;
        it can go earlier when a kept release needs that text."""
        self._need_writer()
        with self.writer_lock():
            keep = self.reachable()
            limit = time.time() - grace_seconds
            removed, spared, size, kept = set(), set(), {}, 0
            for key, st in list(self._objects()):
                if key in keep:
                    kept += 1
                elif st.st_mtime > limit:
                    spared.add(key)
                else:
                    removed.add(key)
                    size[key] = st.st_size
            trees, lists = self._hold_until_text_is_gone(removed, spared)
            freed = sum(size[key] for key in removed)
            if not dry_run:
                # Tables, then trees, then source lists: a stop half-way loses no trace.
                for key in sorted(removed, key=lambda k: (k in lists, k in trees, k)):
                    self._remove_object(key)
                self._ledger("gc", removed=len(removed), bytes=freed, kept=kept, spared=len(spared))
            return {"removed": sorted(removed), "bytes": freed, "kept": kept, "spared": len(spared)}
