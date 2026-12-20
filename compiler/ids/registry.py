"""The key registry: append-only, hash chained. The only place where work, expression
and provision keys are made. A key is a registry serial with check characters: it holds
no path, label, address or text, and is never worked out again after it is minted.

Rows are held privately as their canonical bytes. Everything handed out is a detached
copy, and the whole chain is read again from those bytes before a pin is confirmed or a
snapshot is given: a row changed behind the interface is found, not served."""
import fcntl
import os
import re

from .canon import (B32, MINTED, IdentityError, canonical_json, digest, frozen, is_key,
                    is_sha256, sha256_hex, thawed)

GENESIS = "0" * 64
FIELDS = {"mint": ("op", "kind", "key", "reason", "generation", "seq", "prev", "hash"),
          "retire": ("op", "key", "tombstone", "generation", "seq", "prev", "hash")}
OPS = tuple(FIELDS)
_REASON = re.compile(r"[a-z][a-z0-9_]{0,63}")
_GENERATION = re.compile(r"[!-~]{1,128}")


def key_token(kind, serial):
    """The written key of the `serial`-th mint row: prefix, serial in base 32, check."""
    s, n = "", serial
    while n:
        s, n = B32[n % 32] + s, n // 32
    return MINTED[kind] + ":" + s.rjust(7, "0") + digest("keycheck", [kind, serial])[:2]


def row_hash(row):
    return digest("registry-row", [canonical_json({k: v for k, v in row.items() if k != "hash"})])


def generation_ok(g):
    """A generation is named by visible ASCII (128 characters at most) or a whole number."""
    return (type(g) is int and g >= 0) or (type(g) is str and _GENERATION.fullmatch(g) is not None)


def _row_ok(row):
    """Field set and field types of one row. Chain and key are checked by the replay."""
    if type(row) is not dict or type(row.get("op")) is not str or row["op"] not in FIELDS:
        return False
    if set(row) != set(FIELDS[row["op"]]) or type(row["seq"]) is not int:
        return False
    if not (is_sha256(row["prev"]) and is_sha256(row["hash"]) and type(row["key"]) is str):
        return False
    if not generation_ok(row["generation"]):
        return False
    if row["op"] == "mint":
        return type(row["kind"]) is str and row["kind"] in MINTED \
            and type(row["reason"]) is str and _REASON.fullmatch(row["reason"]) is not None
    return is_key(row["tombstone"], "tombstone")


def _read(line, i):
    """One stored line, strictly: it must be the canonical bytes of a well-formed row."""
    try:
        row = thawed(line)
        same = frozen(row) == line
    except (ValueError, IdentityError, RecursionError) as e:
        raise IdentityError("registry_blob", f"row {i}: {str(e)[:80]}")
    if not same:
        raise IdentityError("registry_blob", f"row {i} is not in canonical form")
    if type(row) is dict and type(row.get("op")) is str and row["op"] not in FIELDS:
        raise IdentityError("registry_op", row["op"][:40])
    if not _row_ok(row):
        raise IdentityError("registry_row", f"row {i} is not a registry row")
    return row


def _lines(blob):
    if type(blob) not in (bytes, bytearray):
        raise IdentityError("registry_blob", "bytes are required")
    blob = bytes(blob)
    if blob and not blob.endswith(b"\n"):
        raise IdentityError("registry_blob", "the last row is cut")
    return blob.split(b"\n")[:-1]


def _replay(lines):
    """Read rows from the first: dense sequence, chain, key form, no reuse. Gives the
    indexes (key -> (row number, kind); retired key -> row number), the serial and the head."""
    keys, retired, serial, prev = {}, {}, 0, GENESIS
    for i, line in enumerate(lines, 1):
        row = _read(line, i)
        if row["seq"] != i or row["prev"] != prev or row["hash"] != row_hash(row):
            raise IdentityError("registry_chain", f"row {i} was changed, removed or reordered")
        key = row["key"]
        if row["op"] == "mint":
            serial += 1
            if key in keys:
                raise IdentityError("key_reused", key)
            if key != key_token(row["kind"], serial):
                raise IdentityError("key_not_minted_here", key)
            keys[key] = (i - 1, row["kind"])
        else:
            if key not in keys or key in retired:
                raise IdentityError("bad_retire", key)
            retired[key] = i - 1
        prev = row["hash"]
    return keys, retired, serial, prev


class Registry:
    def __init__(self, path=None):
        self.path, self._rows, self._size = path, [], 0
        self._keys, self._retired, self._serial, self._head = {}, {}, 0, GENESIS
        if path is not None and os.path.exists(path):
            with open(path, "rb") as f:
                self._load(_lines(f.read()))

    def _load(self, lines):
        self._keys, self._retired, self._serial, self._head = _replay(lines)
        self._rows, self._size = list(lines), sum(len(x) + 1 for x in lines)
        return self

    def _verify(self):
        """Read the whole chain again from the stored bytes and compare the indexes."""
        if _replay(self._rows) != (self._keys, self._retired, self._serial, self._head):
            raise IdentityError("registry_chain", "the indexes do not match the stored rows")

    def _append(self, row):
        row["seq"], row["prev"] = len(self._rows) + 1, self._head
        row["hash"] = row_hash(row)
        line = frozen(row)
        if self.path is not None:
            with open(self.path, "ab") as f:
                fcntl.flock(f.fileno(), fcntl.LOCK_EX)
                if os.fstat(f.fileno()).st_size != self._size:
                    raise IdentityError("registry_not_append_only",
                                        "the registry file changed under this writer: load it again")
                f.write(line + b"\n")
                f.flush()
                os.fsync(f.fileno())
        self._rows.append(line)
        self._size += len(line) + 1
        self._head = row["hash"]
        return len(self._rows) - 1

    @property
    def rows(self):
        return [thawed(x) for x in self._rows]

    @property
    def keys(self):
        return {k: thawed(self._rows[i]) for k, (i, _) in self._keys.items()}

    @property
    def retired(self):
        return {k: thawed(self._rows[i]) for k, i in self._retired.items()}

    def head(self):
        return {"seq": len(self._rows), "hash": self._head}

    def mint(self, kind, reason, generation):
        """Make one new key. `reason` says why (first_seen, split, merged, unmatched...)."""
        if type(kind) is not str or kind not in MINTED:
            raise IdentityError("bad_kind", str(kind)[:40])
        if type(reason) is not str or _REASON.fullmatch(reason) is None:
            raise IdentityError("bad_reason", "a reason is a lower-case word such as first_seen")
        if not generation_ok(generation):
            raise IdentityError("bad_generation", "a generation is visible ASCII or a whole number")
        key = key_token(kind, self._serial + 1)
        if key in self._keys:
            raise IdentityError("key_reused", key)
        i = self._append({"op": "mint", "kind": kind, "key": key, "reason": reason, "generation": generation})
        self._serial += 1
        self._keys[key] = (i, kind)
        return key

    def retire(self, key, tombstone, generation):
        """A retired key stays in the registry and stays resolvable; it is never given again."""
        self.require(key)
        if key in self._retired:
            raise IdentityError("already_retired", key)
        if not is_key(tombstone, "tombstone") or not generation_ok(generation):
            raise IdentityError("bad_retire", "a tombstone key and a generation are required")
        self._retired[key] = self._append({"op": "retire", "key": key, "tombstone": tombstone,
                                           "generation": generation})

    def require(self, key, kind=None):
        """Every key cited anywhere must have been minted here. Gives a copy of its row."""
        at = self._keys.get(key) if type(key) is str else None
        if at is None or (kind is not None and at[1] != kind):
            raise IdentityError("unregistered_key", str(key)[:80])
        return thawed(self._rows[at[0]])

    def kind_of(self, key):
        at = self._keys.get(key) if type(key) is str else None
        return None if at is None else at[1]

    def is_retired(self, key):
        return type(key) is str and key in self._retired

    def verify_against(self, pinned_head):
        """A later registry must extend the pinned one. The pin is exactly {seq, hash}:
        a row count and the hash of the row at that count (GENESIS at 0). The whole chain
        is read again first, so a row changed since the pin was taken is refused too."""
        pin = pinned_head
        if type(pin) is not dict or set(pin) != {"seq", "hash"} or type(pin["seq"]) is not int \
                or pin["seq"] < 0 or not is_sha256(pin["hash"]):
            raise IdentityError("registry_pin", "a pin is {seq: whole number, hash: SHA-256}")
        self._verify()
        n = pin["seq"]
        if n > len(self._rows):
            raise IdentityError("registry_not_append_only", f"{len(self._rows)} rows held, {n} pinned")
        got = GENESIS if n == 0 else thawed(self._rows[n - 1])["hash"]
        if got != pin["hash"]:
            raise IdentityError("registry_not_append_only", f"the row at {n} differs from the pinned one")
        return {"seq": n, "hash": got}

    def snapshot(self):
        """The registry as one blob: canonical JSON rows, one a line, a line feed after
        each. Its SHA-256 is what a release manifest pins as `registry_snapshot`."""
        self._verify()
        return b"".join(x + b"\n" for x in self._rows)


def from_blob(blob):
    """Read a snapshot blob strictly: every line must be the canonical form of a valid
    row, and the rows must replay as one chain from the first."""
    return Registry()._load(_lines(blob))


def is_successor(prev_blob, new_blob):
    """True only when both blobs are valid registries and `new_blob` starts with `prev_blob`
    byte for byte (so an equal blob is a successor, and an empty blob precedes any valid
    one). False on anything else, malformed input included: a refusal is the safe answer,
    so nothing is raised and nothing but True or False is returned."""
    try:
        from_blob(prev_blob)
        from_blob(new_blob)
        return bytes(new_blob)[:len(prev_blob)] == bytes(prev_blob)
    except Exception:
        return False


def mark(blob):
    """What a release manifest pins of a registry blob, after reading it strictly."""
    r = from_blob(blob)
    return {"registry_snapshot": sha256_hex(blob), "registry_rows": len(r._rows), "registry_head": r._head}
