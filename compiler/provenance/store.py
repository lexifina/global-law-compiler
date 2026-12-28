"""The resolver's source on the lint server: K1's key store (SPEC.md v1, section 9) and the held trees.

  store/CURRENT                 the g: key of the release in force
  store/releases/<g:…>.json     manifest: objects with role, sha256, rows; previous release
  store/objects/<sha256>.parquet  tables provisions, aliases, snapshots, acts, registry, duplicates
Node texts come from the index of the place's level and unit (never from the store: the store holds
hashes, the trees hold words), so a resolution re-reads the bytes every time.
Records registries (for quote-key lookups): one glob per line in REGISTRIES (glc-prov/1 JSON lines).
Memory: DuckDB with a 2 GB limit and 2 threads; lookups are batched per call (prefetch)."""
import glob
import json
import os
import re

from .model import places_of

LINT = os.environ.get("PROV_LINT_ROOT", "/data/lint")      # a mirror of the lint tree (same relative paths) on another machine
ROOT = os.environ.get("PROV_STORE", LINT + "/work/provenance-fix/store")
REGISTRIES = os.environ.get("PROV_REGISTRIES", LINT + "/work/provenance-fix/registries.txt")
INDEX = {
    "national": LINT + "/index/{unit}",
    "nat2": LINT + "/nat2/index/{unit}",
    "sub": LINT + "/sub/index/{unit}",
    "local": LINT + "/local/index/{unit}",
    "intl": LINT + "/intl/index/{unit}",
    "jud": LINT + "/jud/index/{unit}",
    "idx-fix": LINT + "/work/accuracy/structure/idx-fix/{unit}",
    "idx-fix2": LINT + "/work/accuracy/structure/idx-fix2/{unit}",
}
OCC_COLS = ("provision_key", "address", "expression_key", "text_sha256", "level", "unit", "prov_id", "act_id",
            "file", "line_start", "line_end")


class StoreError(Exception):
    pass


def _db():
    import duckdb
    c = duckdb.connect()
    c.execute("set threads=2")
    c.execute("set memory_limit='2GB'")
    c.execute("set preserve_insertion_order=false")
    return c


def _objects(manifest):
    """role -> [object sha256] from a manifest; tolerant of a list or a mapping of objects."""
    objs = manifest.get("objects") or manifest.get("stores") or []
    out = {}
    if isinstance(objs, dict):
        objs = [dict(v, role=k) if isinstance(v, dict) else {"role": k, "sha256": v} for k, v in objs.items()]
    for o in objs:
        if isinstance(o, dict) and o.get("role") and o.get("sha256"):
            out.setdefault(o["role"], []).append(o["sha256"])
    return out


class StoreSource:
    def __init__(self, root=ROOT, release=None):
        self.root = root
        cur = os.path.join(root, "CURRENT")
        if release is None:
            if not os.path.exists(cur):
                raise StoreError("no key-store release: %s missing (K1 store not built yet)" % cur)
            release = open(cur).read().strip()
        self.release = release
        mf = os.path.join(root, "releases", release + ".json")
        if not os.path.exists(mf):                       # K1 names the file by the digest without the g: prefix
            mf = os.path.join(root, "releases", release.split(":", 1)[-1] + ".json")
        if not os.path.exists(mf):
            raise StoreError("release manifest missing: " + mf)
        self.manifest = json.load(open(mf))
        self.objs = _objects(self.manifest)
        self.db = _db()
        self._occ, self._text, self._snap, self._acts = {}, {}, None, None
        self._quotes = None

    # -- tables ------------------------------------------------------------------------------------------
    def _paths(self, role):
        ps = [os.path.join(self.root, "objects", s + ".parquet") for s in self.objs.get(role, [])]
        return [p for p in ps if os.path.exists(p)]

    def _query(self, role, sql, args=()):
        ps = self._paths(role)
        if not ps:
            return [], []
        cur = self.db.execute(sql.replace("{T}", "read_parquet(%s, union_by_name=true)" % json.dumps(ps).replace('"', "'")), list(args))
        return [d[0] for d in cur.description], cur.fetchall()

    def prefetch(self, provision_keys):
        want = sorted({k for k in provision_keys if k not in self._occ})
        for i in range(0, len(want), 50000):
            chunk = want[i:i + 50000]
            for k in chunk:
                self._occ[k] = []
            cols, rows = self._query("provisions", "select * from {T} where provision_key in (select unnest(?))", [chunk])
            for r in rows:
                d = dict(zip(cols, r))
                self._occ[d["provision_key"]].append(d)
        self._official(want)

    def _official(self, keys):
        """official_url per occurrence, from the index's acts.parquet of its level/unit."""
        by_unit = {}
        for k in keys:
            for o in self._occ.get(k, []):
                if "official_url" not in o and o.get("act_id"):
                    by_unit.setdefault((o["level"], o["unit"]), set()).add(o["act_id"])
        for (level, unit), acts in by_unit.items():
            d = INDEX.get(level, "").format(unit=unit)
            urls = {}
            if os.path.exists(d + "/acts.parquet"):
                try:
                    urls = dict(self.db.execute("select act_id, official_url from read_parquet(?) where act_id in (select unnest(?))",
                                                [d + "/acts.parquet", sorted(acts)]).fetchall())
                except Exception:
                    urls = {}
            for k in keys:
                for o in self._occ.get(k, []):
                    if (o.get("level"), o.get("unit")) == (level, unit):
                        o["official_url"] = urls.get(o.get("act_id"))

    def occurrences(self, provision_key):
        if provision_key not in self._occ:
            self.prefetch([provision_key])
        return [dict(o) for o in self._occ.get(provision_key, [])]

    def addresses(self, provision_key):
        """Every address the registry ever gave this key (earlier generations included)."""
        cols, rows = self._query("registry", "select address from {T} where provision_key = ?", [provision_key])
        return sorted({r[0] for r in rows if r[0]})

    def prefetch_texts(self, triples):
        by_unit = {}
        for level, unit, pid in triples:
            if (level, unit, pid) not in self._text:
                by_unit.setdefault((level, unit), set()).add(pid)
        for (level, unit), pids in by_unit.items():
            d = INDEX.get(level, "").format(unit=unit)
            for p in pids:
                self._text[(level, unit, p)] = None
            if not os.path.exists(d + "/provisions.parquet"):
                continue
            for pid, text in self.db.execute("select prov_id, text from read_parquet(?) where prov_id in (select unnest(?))",
                                             [d + "/provisions.parquet", sorted(pids)]).fetchall():
                if self._text[(level, unit, pid)] is not None:
                    self._text[(level, unit, pid)] = False          # two rows with one prov_id: never pick one
                else:
                    self._text[(level, unit, pid)] = text
        return None

    def text(self, level, unit, prov_id):
        if (level, unit, prov_id) not in self._text:
            self.prefetch_texts([(level, unit, prov_id)])
        t = self._text.get((level, unit, prov_id))
        return t if isinstance(t, str) else None

    def _snapshots(self):
        if self._snap is None:
            self._snap = {}
            cur = set()
            cols, rows = self._query("snapshots", "select * from {T}")
            for r in rows:
                d = dict(zip(cols, r))
                s = d.get("snapshot") or d.get("snapshot_key")
                if s:
                    cur.add(s)
                    self._snap[s] = dict(level=d.get("level"), unit=d.get("unit"), current=True)
            for mf in glob.glob(os.path.join(self.root, "releases", "*.json")):      # earlier releases: registered, not current
                if os.path.basename(mf)[:-5] == self.release:
                    continue
                try:
                    ps = [os.path.join(self.root, "objects", s + ".parquet") for s in _objects(json.load(open(mf))).get("snapshots", [])]
                    ps = [p for p in ps if os.path.exists(p)]
                    if not ps:
                        continue
                    cur2 = self.db.execute("select * from read_parquet(?, union_by_name=true)", [ps])
                    cols2 = [x[0] for x in cur2.description]
                    for r in cur2.fetchall():
                        d = dict(zip(cols2, r))
                        s = d.get("snapshot") or d.get("snapshot_key")
                        if s and s not in self._snap:
                            self._snap[s] = dict(level=d.get("level"), unit=d.get("unit"), current=False)
                except (OSError, ValueError):
                    continue
            for s, d in extra_snapshots(SNAPSHOTS_EXTRA):                # private corrected copies (idx-fix, idx-fix2): K5's register
                self._snap.setdefault(s, d)
        return self._snap

    def snapshot_info(self, snapshot):
        return self._snapshots().get(snapshot)

    def current_snapshot(self, level, unit):
        for s, d in self._snapshots().items():
            if d["current"] and (d["level"], d["unit"]) == (level, unit):
                return s
        return None

    def aliases(self, scheme, value):
        cols, rows = self._query("aliases", "select * from {T} where scheme = ? and value = ?", [scheme, value])
        out = []
        for r in rows:
            d = dict(zip(cols, r))
            c = d.get("candidates")
            d["candidates"] = list(c) if c is not None and not isinstance(c, str) else (json.loads(c) if isinstance(c, str) and c else [])
            out.append(d)
        return out

    def records_by_id(self, artefact_id):
        """Registered records of one artefact id (for places_by_reference); an offset index built once."""
        if getattr(self, "_rindex", None) is None:
            self._rindex = RecordIndex(registry_globs())
        return self._rindex.get(artefact_id)

    def quote_places(self, quote_key):
        if self._quotes is None:
            self._quotes = {}
            for rec in iter_registry_records():
                for p in places_of(rec):
                    if p.get("quote_key"):
                        self._quotes.setdefault(p["quote_key"], []).append(p)
        return self._quotes.get(quote_key, [])


SNAPSHOTS_EXTRA = os.environ.get("PROV_SNAPSHOTS_EXTRA", LINT + "/work/provenance-fix/k5/snapshots/spec_snapshots.json")


def extra_snapshots(path=SNAPSHOTS_EXTRA):
    """(s:, {level, unit, current}) from K5's register {cc: {level: {snapshot}}}; the copies are frozen read-only."""
    try:
        d = json.load(open(path))
    except (OSError, ValueError):
        return []
    out = []
    for cc, levels in (d.items() if isinstance(d, dict) else []):
        for level, v in (levels.items() if isinstance(levels, dict) else []):
            if isinstance(v, dict) and isinstance(v.get("snapshot"), str) and v["snapshot"].startswith("s:"):
                out.append((v["snapshot"], dict(level=level, unit=cc, current=True)))
    return out


def registry_globs(path=REGISTRIES):
    try:
        return [l.strip() for l in open(path) if l.strip() and not l.startswith("#")]
    except OSError:
        return []


def iter_registry_records(globs=None):
    for g in (globs if globs is not None else registry_globs()):
        for f in sorted(glob.glob(g, recursive=True)):
            if f.endswith(".parquet"):
                yield from _parquet_records(f)
                continue
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    try:
                        r = json.loads(line)
                    except ValueError:
                        continue
                    if isinstance(r, dict) and r.get("schema") == "glc-prov/1":
                        yield r


def _parquet_records(path):
    """A side table with one row per counted error (K4: key + `record`, the glc-prov/1 record as JSON). A row whose
    record is still empty yields a record with no places, so that `confirm` counts it as not resolved."""
    import pyarrow.parquet as pq
    cols = pq.read_schema(path).names
    if "record" not in cols:
        return
    t = pq.read_table(path, columns=[c for c in ("key", "record") if c in cols])
    for row in t.to_pylist():
        r = row.get("record")
        try:
            rec = json.loads(r) if isinstance(r, str) and r.strip() not in ("", "None", "null") else None
        except ValueError:
            rec = None
        if isinstance(rec, dict):
            yield rec
        else:
            yield {"schema": "glc-prov/1", "artefact": {"kind": "counted_error", "id": row.get("key")}, "places": []}


_ID = re.compile(rb'"artefact":\s*\{[^{}]*?"id":\s*"((?:[^"\\]|\\.)*)"')
_FILE = re.compile(rb'"artefact":\s*\{[^{}]*?"file":\s*"((?:[^"\\]|\\.)*)"')


class FileIndex:
    """basename of artefact.file -> records, over JSON-lines registries: one pass reads only the file name of each line
    (offsets kept); get() parses only the lines of that file. What the gates and the trace check use."""

    def __init__(self, globs):
        self.at = {}
        for g in globs:
            for f in sorted(glob.glob(g, recursive=True)):
                if f.endswith(".parquet"):
                    continue
                for k, offs in _file_offsets(f, _FILE, "file").items():
                    self.at.setdefault(k, []).extend((f, o) for o in offs)

    def get(self, basename, default=None):
        out = []
        for f, off in self.at.get(basename, []):
            with open(f, "rb") as fh:
                fh.seek(off)
                try:
                    out.append(json.loads(fh.readline()))
                except ValueError:
                    continue
        return out


INDEX_CACHE = os.environ.get("PROV_INDEX_CACHE", LINT + "/work/provenance-fix/k2/cache")


def _file_offsets(f, rx, key):
    """{key: [byte offsets]} of one registry file, cached on disk by (path, size, mtime, pattern) so a 700 MB registry is
    scanned once per change, not once per refresh, and offsets another pattern found are never served."""
    import hashlib
    st = os.stat(f)
    cf = os.path.join(INDEX_CACHE, "offsets-%s-%s.json" % (key, hashlib.sha1(f.encode()).hexdigest()[:16]))
    try:
        c = json.load(open(cf))
        if c.get("size") == st.st_size and c.get("mtime") == st.st_mtime and c.get("path") == f \
                and c.get("pattern") == rx.pattern.decode():
            return c["at"]
    except (OSError, ValueError):
        pass
    at = {}
    with open(f, "rb") as fh:
        off = 0
        for line in fh:
            m = rx.search(line, 0, 8192)
            if m:
                k = json.loads(b'"' + m.group(1) + b'"')
                if key == "file":
                    k = os.path.basename(k.split(":", 1)[-1])
                at.setdefault(k, []).append(off)
            off += len(line)
    try:
        os.makedirs(INDEX_CACHE, exist_ok=True)
        with open(cf + ".tmp", "w") as w:
            json.dump({"path": f, "size": st.st_size, "mtime": st.st_mtime, "pattern": rx.pattern.decode(), "at": at}, w)
        os.replace(cf + ".tmp", cf)
    except OSError:
        pass
    return at


class RecordIndex:
    """artefact id -> (file, byte offset) over JSON-lines registries, built by one pass that reads only the artefact id
    of each line (the id sits in the artefact object, compact or spaced JSON); a lookup parses only the lines it needs."""

    def __init__(self, globs):
        self.at = {}
        for g in globs:
            for f in sorted(glob.glob(g, recursive=True)):
                if f.endswith(".parquet"):
                    continue
                for k, offs in _file_offsets(f, _ID, "id").items():
                    self.at.setdefault(k, []).extend((f, o) for o in offs)

    def get(self, artefact_id):
        out = []
        for f, off in self.at.get(artefact_id, []):
            with open(f, "rb") as fh:
                fh.seek(off)
                try:
                    out.append(json.loads(fh.readline()))
                except ValueError:
                    continue
        return out
