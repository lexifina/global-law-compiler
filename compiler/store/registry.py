"""Binding of a release to the key registry (identity contract, compiler/IDENTITY.md).

A manifest's identity record pins one registry snapshot: the object key of the snapshot
blob (SHA-256 of its bytes: canonical JSON rows, one a line, a line feed after each) and
the number of rows. The registry is append-only, so the store keeps a high-water mark,
{"snapshot": key, "rows": n}, of the newest snapshot ever promoted (pointer field
"registry"). The mark only moves forward; a roll-back never moves it.

The store's own rule, always applied and never loosened by a caller: the later snapshot
begins with the earlier one, byte for byte. A caller may add a stricter check, the
`successor` callable (prev_blob, new_blob) -> bool, which the identity package provides
to verify both hash chains. The callable can only add refusals.

A five-store record also names the snapshots of the four further stores (aliases,
occurrences, lineage, tombstones), each with its row count. The store treats every
field ending in "_snapshot" as a pinned object: present, its bytes hashing to the key
and, where the record states <stem>_rows, holding that many rows, each ended by a line
feed. That is all the store checks of them: what the rows say, and whether the five
stores agree with one another, is the identity package's check, not made here. A
record that names the registry only (the form before the five stores) stays valid."""
import json

from .canon import sha256_hex
from .errors import StoreError

GENESIS_HEAD = "0" * 64          # head of an empty registry (identity draft, to re-read at its M1)
OPTIONAL_TEXT_FIELDS = ("unicode_version", "registry_head")


def mark_of(manifest):
    """The registry mark a manifest stands for."""
    idr = manifest["identity"]
    return {"snapshot": idr["registry_snapshot"], "rows": idr["registry_rows"]}


def count_rows(blob):
    """Rows of a snapshot blob: every row ends with a line feed; a cut last row is refused."""
    if blob and not blob.endswith(b"\n"):
        raise StoreError("registry snapshot: the last row is cut (no line feed at the end)")
    return blob.count(b"\n")


def begins_with(prev_blob, new_blob):
    """The store's own append-only rule."""
    return bytes(new_blob)[:len(prev_blob)] == bytes(prev_blob)


def successor_name(successor):
    """How the check applied is named in the ledger."""
    if successor is None:
        return "prefix"
    name = getattr(successor, "__qualname__", None) or type(successor).__name__
    return f"prefix+{getattr(successor, '__module__', '?')}.{name}"


def _follows(successor, prev_blob, new_blob, what):
    if not begins_with(prev_blob, new_blob):
        return False
    if successor is None:
        return True
    try:
        verdict = successor(prev_blob, new_blob)
    except Exception as e:                       # a check that fails is a refusal
        raise StoreError(f"{what} refused: the successor check raised {type(e).__name__}") from None
    if verdict is True or verdict is False:
        return verdict
    raise StoreError(f"{what} refused: the successor check must answer True or False, "
                     f"it answered {type(verdict).__name__} (an interface error, not a verdict)")


def _check_head(blob, head):
    last = blob[:-1].rsplit(b"\n", 1)[-1] if blob else b""
    if not blob:
        found = GENESIS_HEAD
    else:
        try:
            row = json.loads(last)
        except ValueError:
            row = None
        found = row.get("hash") if isinstance(row, dict) else None
    if found is None:
        raise StoreError("identity.registry_head cannot be checked: the last registry row has no hash field")
    if found != head:
        raise StoreError("identity.registry_head differs from the hash of the last registry row")


def _snapshot(store, key, rows, what, whose):
    if not store.has_object(key):
        raise StoreError(f"{what} refused: registry snapshot of {whose} is not in the store: {key}")
    blob = store.read_blob(key)
    if sha256_hex(blob) != key:
        raise StoreError(f"{what} refused: registry snapshot of {whose} does not match its key: {key}")
    found = count_rows(blob)
    if found != rows:
        raise StoreError(f"{what} refused: registry_rows of {whose} says {rows}, "
                         f"the snapshot holds {found}")
    return blob


def _further_snapshots(store, idr, what, whose):
    """Every snapshot the record names besides the registry's: the object is present,
    its bytes hash to the key and, where the record states <stem>_rows, the blob holds
    that many rows, each ended by a line feed."""
    for field in sorted(idr):
        key = idr[field]
        if not field.endswith("_snapshot") or field == "registry_snapshot" or key is None:
            continue
        if not store.has_object(key):
            raise StoreError(f"{what} refused: identity.{field} of {whose} is not in the store: {key}")
        blob = store.read_blob(key)
        if sha256_hex(blob) != key:
            raise StoreError(f"{what} refused: identity.{field} of {whose} does not match its key: {key}")
        rows_field = field[:-len("_snapshot")] + "_rows"
        if idr.get(rows_field) is None:
            continue
        if blob and not blob.endswith(b"\n"):
            raise StoreError(f"{what} refused: identity.{field} of {whose}: the last row is cut "
                             "(no line feed at the end)")
        found = blob.count(b"\n")
        if found != idr[rows_field]:
            raise StoreError(f"{what} refused: identity.{rows_field} of {whose} says "
                             f"{idr[rows_field]}, the snapshot holds {found}")


def check_identity(store, manifest, mark, successor=None, what="staging", older=False):
    """Check a manifest's identity record against the store and the registry mark.

    Refused (StoreError) when: the snapshot object is absent; its bytes do not hash to
    the key; registry_rows differs from the rows in the blob; an optional field
    (unicode_version, registry_head) is present but blank, or registry_head differs
    from the hash field of the last row; any further snapshot the record names
    (alias, occurrence, lineage, tombstone, or a later "_snapshot" field) is absent,
    does not hash to its key, ends in a cut row or holds another number of rows than
    its "_rows" field says; the registry snapshot is not on the chain of the mark.

    `mark` is the pointer's "registry" field or None (nothing promoted yet).
    older=False (staging, promotion): the snapshot must follow the mark.
    older=True (roll-back): the mark must follow the snapshot, that is, the release to
    return to lies on the chain of the newest registry, which stays the one in force.
    Returns the snapshot's bytes."""
    idr = manifest["identity"]
    for f in OPTIONAL_TEXT_FIELDS:
        if f in idr and (not isinstance(idr[f], str) or not idr[f].strip() or idr[f] != idr[f].strip()):
            raise StoreError(f"{what} refused: identity.{f} must be a non-blank text when present")
    whose = f"release {manifest['release']}"
    blob = _snapshot(store, idr["registry_snapshot"], idr["registry_rows"], what, whose)
    if "registry_head" in idr:
        _check_head(blob, idr["registry_head"])
    _further_snapshots(store, idr, what, whose)
    if mark is None:
        prev_blob, new_blob = b"", blob
    else:
        mark_blob = _snapshot(store, mark["snapshot"], mark["rows"], what, "the newest promoted release")
        prev_blob, new_blob = (blob, mark_blob) if older else (mark_blob, blob)
    if not _follows(successor, prev_blob, new_blob, what):
        if older:
            raise StoreError(f"{what} refused: the registry snapshot of {whose} is not an earlier "
                             "state of the newest registry ever promoted (another chain)")
        raise StoreError(f"{what} refused: the registry snapshot of {whose} does not follow the "
                         "newest registry ever promoted (the registry is append-only)")
    return blob
