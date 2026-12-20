"""Canonical bytes and keys. Nothing here depends on time, host or run."""
import hashlib
import json
import re

from .errors import StoreError

KEY_RE = re.compile(r"[0-9a-f]{64}")
BUILD_KEY_FORM = "glc-build-key/1"


def canonical_json(obj):
    """UTF-8 JSON with sorted keys and no spare whitespace: equal values give equal bytes."""
    try:
        text = json.dumps(obj, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as e:
        raise StoreError(f"value has no canonical form: {e}") from None
    return text.encode("utf-8")


def sha256_hex(data):
    """SHA-256 of bytes, as 64 lower-case hex digits: the form of every object key."""
    return hashlib.sha256(data).hexdigest()


def is_key(value):
    """True when `value` has the form of an object key (it says nothing about presence)."""
    return isinstance(value, str) and KEY_RE.fullmatch(value) is not None


def check_key(value):
    """Return `value` when it has the form of an object key; StoreError otherwise."""
    if not is_key(value):
        raise StoreError(f"not an object key (64 lower-case hex digits): {value!r:.80}")
    return value


def build_key(snapshot, adapter, schema):
    """Key of one unit's build: source snapshot, adapter version and schema version."""
    for name, v in (("snapshot", snapshot), ("adapter", adapter), ("schema", schema)):
        if not isinstance(v, str) or not v:
            raise StoreError(f"build key needs a non-empty text for {name}")
    return sha256_hex(canonical_json([BUILD_KEY_FORM, snapshot, adapter, schema]))
