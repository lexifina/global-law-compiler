"""The build store (step 1; decisions D, L and S11).

A content-addressed store: objects keyed by the SHA-256 of their bytes, one sealed
manifest per release, promotion and roll-back as one rename of one pointer file, two
complete generations kept at most, collection of objects no kept release needs, and
a read-only reader for the pilots. The interface is described in README.md.

    from compiler.store import Store
    store = Store(root, read_only=True)        # readers
    rel = store.release("current")             # pinned view of one release
    data = rel.read(unit, "nodes")
"""
from .canon import build_key, canonical_json, check_key, is_key, sha256_hex
from .core import StoreCore
from .errors import StoreError, Withdrawn
from .gc import GcMixin
from .manifest import (REQUIRED_IDENTITY_FIELDS, REQUIRED_MANIFEST_FIELDS,
                       REQUIRED_UNIT_FIELDS, check_release_id, validate_manifest)
from .reader import ReaderMixin, Release
from .registry import GENESIS_HEAD, count_rows, mark_of
from .release import ReleaseMixin
from .revoke import RevokeMixin, check_tombstone


class Store(ReaderMixin, GcMixin, RevokeMixin, ReleaseMixin, StoreCore):
    """One build store rooted at a folder. Store.init(root) creates an empty one;
    Store(root) opens it for writing, Store(root, read_only=True) for reading only."""


__all__ = ["Store", "Release", "StoreError", "Withdrawn", "REQUIRED_MANIFEST_FIELDS",
           "REQUIRED_UNIT_FIELDS", "REQUIRED_IDENTITY_FIELDS", "GENESIS_HEAD",
           "canonical_json", "sha256_hex", "is_key", "check_key", "build_key",
           "validate_manifest", "check_release_id", "check_tombstone", "count_rows",
           "mark_of"]
