"""Store root, objects and the release pointer.

Writers that change releases hold one exclusive lock; writers that only add objects hold
it shared; readers take none. All file access goes through fs.py, which never follows a
link below the store root. Use one Store object per thread.
"""
import contextlib
import fcntl
import json
import os
import pathlib
import stat
import time

from . import fs
from .canon import canonical_json, check_key, is_key, sha256_hex
from .errors import StoreError

FORMAT = 1
HASH = "sha256"
FOLDERS = ("objects", "releases", "revocations", "inputs", "ledger", "tmp", "drafts")
POINTER = "current"
EMPTY_POINTER = {"current": None, "previous": None, "retired": [], "sequence": 0,
                 "registry": None}


_MISSING = object()


def _check_record(what, value, may_be_none=True):
    """A release record is {"release": id, "manifest_sha256": key} and nothing else."""
    if value is None and may_be_none:
        return None
    if (not isinstance(value, dict) or set(value) != {"release", "manifest_sha256"}
            or not isinstance(value["release"], str) or not value["release"]
            or not is_key(value["manifest_sha256"])):
        raise StoreError(f"{what} is not in form: {value!r:.120}")
    return value


def _count(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _check_pointer(state):
    """The pointer file holds exactly the five fields _switch writes, each in form."""
    what = "the pointer file"
    if not isinstance(state, dict) or set(state) != set(EMPTY_POINTER):
        raise StoreError(f"{what} is not in form: {state!r:.120}")
    for name in ("current", "previous"):
        _check_record(f"{what}, {name}", state[name])
    if not isinstance(state["retired"], list):
        raise StoreError(f"{what}, retired is not in form: {state['retired']!r:.120}")
    for record in state["retired"]:
        _check_record(f"{what}, retired", record, may_be_none=False)
    if not _count(state["sequence"]):
        raise StoreError(f"{what}, sequence is not in form: {state['sequence']!r:.120}")
    mark = state["registry"]
    if mark is not None and (not isinstance(mark, dict) or set(mark) != {"snapshot", "rows"}
                             or not is_key(mark["snapshot"]) or not _count(mark["rows"])):
        raise StoreError(f"{what}, registry is not in form: {mark!r:.120}")
    if state["previous"] and not state["current"]:
        raise StoreError(f"{what} names a previous release and no current one")


class StoreCore:
    """Objects, the pointer file, the ledger and the locks. Releases, the reader,
    collection and revocations are added by the mixins that make up Store."""

    def __init__(self, root, read_only=False):
        self.root = pathlib.Path(root)
        self.read_only = bool(read_only)
        try:
            head = json.loads(fs.read_bytes(self.root, ("STORE.json",)))
        except (OSError, ValueError):
            raise StoreError(f"not a build store (no readable STORE.json): {self.root}") from None
        if not isinstance(head, dict) or head.get("format") != FORMAT or head.get("hash") != HASH:
            raise StoreError(f"store format not supported: {head!r:.120}")
        self._lock_depth = 0
        self._lock_fd = None

    @classmethod
    def init(cls, root, protected=()):
        """Create an empty store. Refuses a root inside a protected tree and a
        folder that already holds anything other than a store; creates nothing then."""
        root = pathlib.Path(os.path.abspath(root))
        real = pathlib.Path(os.path.realpath(root))
        for tree in protected:
            t = pathlib.Path(os.path.realpath(tree))
            if real == t or t in real.parents:
                raise StoreError(f"store root may not sit inside {t}")
        if os.path.lexists(root):
            if (root / "STORE.json").exists():
                return cls(root)
            if root.is_symlink() or not root.is_dir() or any(root.iterdir()):
                raise StoreError(f"folder exists and is not an empty folder or a store: {root}")
        root.mkdir(parents=True, exist_ok=True)
        for name in FOLDERS:
            os.mkdir(root / name, 0o755)
        os.close(os.open(root / ".lock", os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644))
        fs.write_file(root, (POINTER,),
                      json.dumps(EMPTY_POINTER, indent=1, sort_keys=True).encode("utf-8") + b"\n")
        head = {"format": FORMAT, "hash": HASH, "layout": list(FOLDERS)}
        fs.write_file(root, ("STORE.json",),
                      json.dumps(head, indent=1, sort_keys=True).encode("utf-8") + b"\n")
        return cls(root)

    def _need_writer(self):
        if self.read_only:
            raise StoreError("store opened read-only: writing refused")

    def _open_lock(self):
        try:
            return os.open(self.root / ".lock", os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        except OSError:
            raise StoreError("store lock file is missing or is a link") from None

    def _check_layout(self):
        """Every folder of the layout is a plain folder: a missing one or a link is refused
        before a release operation changes anything."""
        for name in FOLDERS:
            try:
                with fs.folder(self.root, (name,)):
                    pass
            except FileNotFoundError:
                raise StoreError(f"store folder is missing: {name}") from None

    @contextlib.contextmanager
    def writer_lock(self):
        """Exclusive lock for writers (re-entrant in one Store). Changes no file time."""
        if self._lock_depth == 0:
            fd = self._open_lock()
            try:
                fcntl.flock(fd, fcntl.LOCK_EX)
                self._check_layout()
            except BaseException:
                os.close(fd)
                raise
            self._lock_fd = fd
        self._lock_depth += 1
        try:
            yield self
        finally:
            self._lock_depth -= 1
            if self._lock_depth == 0:
                fd, self._lock_fd = self._lock_fd, None
                os.close(fd)

    @contextlib.contextmanager
    def _shared_lock(self):
        """Held while one object is added, so that a collection never runs in between."""
        if self._lock_depth:                 # this Store already holds the exclusive lock
            yield self
            return
        fd = self._open_lock()
        try:
            fcntl.flock(fd, fcntl.LOCK_SH)
            yield self
        finally:
            os.close(fd)
    # ---- objects ---------------------------------------------------------
    def object_path(self, key):
        """Where an object lives: objects/<first two hex digits>/<sha256>."""
        check_key(key)
        return self.root / "objects" / key[:2] / key

    @staticmethod
    def _parts(key):
        check_key(key)
        return ("objects", key[:2], key)

    def has_object(self, key):
        """True when an object with this key is in the store (its bytes are not re-hashed)."""
        return is_key(key) and fs.stat_file(self.root, self._parts(key)) is not None

    def object_size(self, key):
        """Size in bytes of an object; StoreError when it is not in the store."""
        st = fs.stat_file(self.root, self._parts(key))
        if st is None:
            raise StoreError(f"object not in the store: {key}")
        return st.st_size

    def put_stream(self, chunks):
        """Store an iterable of byte chunks as one object; return its key (SHA-256 of
        the bytes). An object already present is kept as it is, never rewritten."""
        self._need_writer()
        with self._shared_lock():
            key, _size, _new = fs.put_object(self.root, chunks)
        return key

    def put_blob(self, data):
        """Store bytes under their SHA-256 and return the key. Writing the same bytes
        again stores nothing new (it only refreshes the object's time, which protects
        it from a collection until its release is staged)."""
        self._need_writer()
        if not isinstance(data, (bytes, bytearray, memoryview)):
            raise StoreError("put_blob takes bytes")
        data = bytes(data)
        key = sha256_hex(data)
        with self._shared_lock():
            if not fs.touch(self.root, self._parts(key), size=len(data)):
                fs.put_object(self.root, (data,))
        return key

    def put_file(self, path, chunk=1 << 20):
        """Store the bytes of a file that lies outside the store (it is only read)."""
        self._need_writer()
        with open(path, "rb") as f:
            return self.put_stream(iter(lambda: f.read(chunk), b""))

    def read_blob(self, key, check=False):
        """The bytes of an object. With check=True the bytes are re-hashed first."""
        try:
            data = fs.read_bytes(self.root, self._parts(key))
        except FileNotFoundError:
            raise StoreError(f"object not in the store: {key}") from None
        if check and sha256_hex(data) != key:
            raise StoreError(f"object does not match its key: {key}")
        return data

    def open_blob(self, key):
        """A binary read-only file object over an object (for large tables)."""
        try:
            return fs.open_file(self.root, self._parts(key))
        except FileNotFoundError:
            raise StoreError(f"object not in the store: {key}") from None

    def put_tree(self, tables):
        """Store one unit's tables and return the tree key. `tables` maps a table name
        to bytes or to the key of an object already stored. The tree object lists name,
        key and size in canonical form, so the same tables give the same tree key
        whatever their order, the machine or the day."""
        self._need_writer()
        if not isinstance(tables, dict) or not tables:
            raise StoreError("put_tree takes a non-empty mapping of table name to bytes or key")
        listed = {}
        with self._shared_lock():
            for name, value in tables.items():
                if not isinstance(name, str) or not name:
                    raise StoreError("table names must be non-empty text")
                if isinstance(value, str):
                    if not fs.touch(self.root, self._parts(value)):
                        raise StoreError(f"table {name}: object not in the store: {value}")
                    listed[name] = {"sha256": value, "bytes": self.object_size(value)}
                else:
                    listed[name] = {"sha256": self.put_blob(value), "bytes": len(value)}
            return self.put_blob(canonical_json({"tables": listed}))

    def read_tree(self, key, check=True):
        """The tree object of one unit: {"tables": {name: {"sha256", "bytes"}}}.
        A tree is re-hashed against its key every time it is read, because it decides
        what is collected, removed and served. `check` is kept from the first
        interface and no longer switches the comparison off."""
        try:
            tree = json.loads(self.read_blob(key, check=True))
        except ValueError:
            raise StoreError(f"object is not a tree: {key}") from None
        if not isinstance(tree, dict) or not isinstance(tree.get("tables"), dict):
            raise StoreError(f"object is not a tree: {key}")
        return tree

    def _objects(self):
        """(key, stat record) of every object; walks objects/ only, follows no link."""
        for shard in fs.names(self.root, ("objects",)):
            for name, st in fs.scan(self.root, ("objects", shard)):
                if is_key(name) and name[:2] == shard and stat.S_ISREG(st.st_mode):
                    yield name, st
                else:
                    raise StoreError(f"not an object: objects/{shard}/{name}")

    def object_keys(self):
        """Every object key in the store, sorted."""
        return sorted(key for key, _st in self._objects())

    def stats(self):
        """{"objects": count, "bytes": total size}."""
        n = total = 0
        for _key, st in self._objects():
            n += 1
            total += st.st_size
        return {"objects": n, "bytes": total}

    def verify(self):
        """Re-hash every object: {"checked": count, "bad": [keys whose bytes changed]}."""
        bad, n = [], 0
        for key in self.object_keys():
            n += 1
            if fs.hash_file(self.root, self._parts(key)) != key:
                bad.append(key)
        return {"checked": n, "bad": bad}

    def _remove_object(self, key):
        return fs.remove(self.root, self._parts(key))

    # ---- small files, the pointer and the ledger ----------------------------
    def _write_file(self, parts, data, replace=True):
        """Write a small file through tmp/. With replace=False a file already there
        is never replaced: StoreError."""
        if not fs.write_file(self.root, tuple(parts), data, 0o644 if replace else 0o444, replace):
            raise StoreError("already exists and is never replaced: " + "/".join(parts))

    def _read_json(self, parts, default=None):
        try:
            return json.loads(fs.read_bytes(self.root, tuple(parts)))
        except FileNotFoundError:
            return default
        except ValueError:
            raise StoreError("not readable as JSON: " + "/".join(parts)) from None

    def pointer(self):
        """The release pointer, read in one go from one file:
        {"current", "previous", "staging", "retired", "sequence", "registry"}.
        current, previous and staging are None or {"release", "manifest_sha256", ...};
        staging comes from its own marker, so staging never rewrites the pointer file.
        StoreError when the pointer file is missing, or when it or the staging marker is
        not in form: a store in that state is never read as an empty one."""
        state = self._read_json((POINTER,), _MISSING)
        if state is _MISSING:
            raise StoreError(f"the pointer file is missing: {self.root / POINTER}")
        _check_pointer(state)
        staging = self._read_json(("staging",), _MISSING)
        staging = (None if staging is _MISSING
                   else _check_record("the staging marker", staging, may_be_none=False))
        named = [r["release"] for r in (state["current"], state["previous"]) if r]
        if staging and staging["release"] in named:
            staging = None                      # marker left by an interrupted promotion
        return {"current": state["current"], "previous": state["previous"],
                "staging": staging, "retired": list(state["retired"]),
                "sequence": state["sequence"], "registry": state["registry"]}

    def _switch(self, current, previous, retired, sequence, registry=None):
        """THE switch: one rename of one file puts every name in place together."""
        body = {"current": current, "previous": previous, "retired": retired,
                "sequence": sequence, "registry": registry}
        data = json.dumps(body, indent=1, sort_keys=True).encode("utf-8") + b"\n"
        self._write_file((POINTER,), data, replace=True)

    def _ledger(self, event, **fields):
        """Append one line to today's ledger (writers only, under the writer lock)."""
        now = time.gmtime()
        line = dict(t=time.strftime("%Y-%m-%dT%H:%M:%SZ", now), event=event, **fields)
        fs.append_line(self.root, ("ledger", time.strftime("%Y-%m-%d", now) + ".jsonl"),
                       canonical_json(line) + b"\n")
