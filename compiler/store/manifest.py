"""Release manifest: the required fields and their checks (no file access here)."""
from .canon import is_key
from .errors import StoreError  # noqa: F401  (also imported from here by callers)

MANIFEST_VERSION = 1
REQUIRED_MANIFEST_FIELDS = (
    "manifest_version", "release", "schema_version", "compiler_version",
    "resolver_version", "identity", "rights_policy", "overlay_digest",
    "licence_summary", "validation", "cut", "units",
)
REQUIRED_UNIT_FIELDS = (
    "source", "adapter_version", "build_key", "tree", "source_list", "licence", "counts",
)
REQUIRED_IDENTITY_FIELDS = (
    "contract_version", "resolver_version", "hash_encoding",
    "registry_snapshot", "registry_rows",
)
# overlay_digest must be present but may be null (no overlay applied).
MAY_BE_NULL = ("overlay_digest",)
# The identity contract's four further stores (compiler/IDENTITY.md). A record names all
# four, each with its snapshot key and its row count, or none of them: a record made
# before the five-store form pins the registry only and stays valid.
FURTHER_STORES = ("alias", "occurrence", "lineage", "tombstone")
_BAD_ID_CHARS = ("/", "\\", "\x00")


def check_release_id(value):
    """A release id is one path component: no separators, no NUL, not dots only."""
    if not isinstance(value, str) or not value or len(value) > 120:
        raise StoreError(f"release id must be a short non-empty text: {value!r:.60}")
    if any(c in value for c in _BAD_ID_CHARS) or value.strip(".") == "" or value != value.strip():
        raise StoreError(f"release id is not a safe name: {value!r:.60}")
    if any(ord(c) < 32 for c in value) or value in ("current", "previous"):
        raise StoreError(f"release id is not a safe name: {value!r:.60}")
    return value


def _text(where, value):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise StoreError(f"manifest: {where} must be a non-blank text without outer spaces")


def identity_snapshots(manifest):
    """{field: object key} of every snapshot the identity record of `manifest` names:
    registry_snapshot and every other field whose name ends in "_snapshot" and is not
    null. Staging, promotion, roll-back, collection and a withdrawal's purge all take
    the pinned objects from here, so a snapshot field the contract adds later is
    needed and kept like the others."""
    return {f: v for f, v in manifest["identity"].items()
            if f.endswith("_snapshot") and v is not None}


def validate_manifest(m):
    """Raise StoreError unless every required field is present and well formed."""
    if not isinstance(m, dict):
        raise StoreError("manifest must be a mapping")
    for f in REQUIRED_MANIFEST_FIELDS:
        if f not in m or (m[f] is None and f not in MAY_BE_NULL):
            raise StoreError(f"manifest: required field missing: {f}")
    if m["manifest_version"] != MANIFEST_VERSION:
        raise StoreError(f"manifest: unknown manifest_version {m['manifest_version']!r}")
    check_release_id(m["release"])
    for f in ("schema_version", "compiler_version", "resolver_version", "rights_policy"):
        _text(f, m[f])
    if m["overlay_digest"] is not None and not is_key(m["overlay_digest"]):
        raise StoreError("manifest: overlay_digest must be null or an object key")
    for f in ("licence_summary", "validation", "cut", "identity", "units"):
        if not isinstance(m[f], dict):
            raise StoreError(f"manifest: {f} must be a mapping")
    idr = m["identity"]
    for f in REQUIRED_IDENTITY_FIELDS:
        if idr.get(f) in (None, ""):
            raise StoreError(f"manifest: identity field missing: {f}")
    for f in ("contract_version", "resolver_version", "hash_encoding"):
        _text(f"identity.{f}", idr[f])
    # One release, one resolver: the pin at the root and the pin in the identity record
    # are the same text, compared exactly (no trimming, no case folding).
    if idr["resolver_version"] != m["resolver_version"]:
        raise StoreError("manifest: resolver_version differs between the manifest "
                         f"({m['resolver_version']!r:.60}) and its identity record "
                         f"({idr['resolver_version']!r:.60})")
    if not is_key(idr["registry_snapshot"]):
        raise StoreError("manifest: identity.registry_snapshot must be an object key")
    rows = idr["registry_rows"]
    if isinstance(rows, bool) or not isinstance(rows, int) or rows < 0:
        raise StoreError("manifest: identity.registry_rows must be a whole number")
    for f, v in sorted(idr.items()):
        if f.endswith("_snapshot") and v is not None and not is_key(v):
            raise StoreError(f"manifest: identity.{f} must be an object key")
    pairs = [s + part for s in FURTHER_STORES for part in ("_snapshot", "_rows")]
    absent = [f for f in pairs if idr.get(f) is None]
    if absent and len(absent) != len(pairs):
        raise StoreError("manifest: an identity record names all four further stores ("
                         + ", ".join(FURTHER_STORES) + "), each with its snapshot and its "
                         "rows, or none of them; absent: " + ", ".join(absent))
    for f, v in sorted(idr.items()):
        if f.endswith("_rows") and v is not None and (
                isinstance(v, bool) or not isinstance(v, int) or v < 0):
            raise StoreError(f"manifest: identity.{f} must be a whole number")
    if not m["units"]:
        raise StoreError("manifest: a release needs at least one unit")
    for unit, rec in m["units"].items():
        _text("unit name", unit)
        if not isinstance(rec, dict):
            raise StoreError(f"manifest: unit {unit}: record must be a mapping")
        for f in REQUIRED_UNIT_FIELDS:
            if rec.get(f) in (None, ""):
                raise StoreError(f"manifest: unit {unit}: required field missing: {f}")
        for f in ("tree", "source_list", "build_key"):
            if not is_key(rec[f]):
                raise StoreError(f"manifest: unit {unit}: {f} must be an object key")
        src = rec["source"]
        if not isinstance(src, dict) or not src.get("kind") or not src.get("id"):
            raise StoreError(f"manifest: unit {unit}: source needs kind and id")
        _text(f"unit {unit} licence", rec["licence"])
        if not isinstance(rec["counts"], dict):
            raise StoreError(f"manifest: unit {unit}: counts must be a mapping")
    return m
