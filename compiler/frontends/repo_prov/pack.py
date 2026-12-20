"""Compressed shard layout (decision L: generations are kept compressed).

A built shard sNN/ (manifest.json, stats.jsonl, tables/<t>.jsonl, blobs/<sha256>) is packed in
place to: manifest.json and stats.jsonl unchanged (the panel and testers read them as they are),
tables/<t>.jsonl.gz (gzip, mtime 0) and blobs/blobs.tar.gz (one deterministic tar of the blob
files: sorted names, mtime 0, uid/gid 0, mode 0644). PACKED.json records, per packed file, its
sha256 and the sha256 of the unpacked content, and the bundle digest before packing.
load(path) returns the glcv Bundle of a packed or unpacked shard; unpack(path, dest) writes the
plain layout for any reader that needs files."""
from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import tarfile


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _atomic(p, data):
    t = p + ".tmp"
    with open(t, "wb") as f:
        f.write(data)
    os.replace(t, p)


def _gz(data):
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", compresslevel=6, mtime=0) as g:
        g.write(data)
    return buf.getvalue()


def _tar(names, read):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.PAX_FORMAT) as tf:
        for n in sorted(names):
            data = read(n)
            ti = tarfile.TarInfo(n)
            ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(data), 0, 0o644, 0, 0, "", ""
            tf.addfile(ti, io.BytesIO(data))
    return _gz(buf.getvalue())


def pack(path, digest=None):
    """Pack one shard folder in place. Returns the PACKED.json record."""
    rec = {"format": "repo_prov.pack/1", "bundle_digest": digest, "tables": {}, "blobs": None}
    td = os.path.join(path, "tables")
    for fn in sorted(os.listdir(td)):
        if not fn.endswith(".jsonl"):
            continue
        p = os.path.join(td, fn)
        raw = open(p, "rb").read()
        z = _gz(raw)
        _atomic(p + ".gz", z)
        rec["tables"][fn] = {"sha256": _sha(raw), "gz_sha256": _sha(z), "bytes": len(raw)}
        os.remove(p)
    bd = os.path.join(path, "blobs")
    names = [n for n in os.listdir(bd) if len(n) == 64]
    for n in names:                                     # every blob is named by its own hash
        if _sha(open(os.path.join(bd, n), "rb").read()) != n:
            raise ValueError("blob hash mismatch " + n)
    z = _tar(names, lambda n: open(os.path.join(bd, n), "rb").read())
    _atomic(os.path.join(bd, "blobs.tar.gz"), z)
    rec["blobs"] = {"count": len(names), "gz_sha256": _sha(z)}
    for n in names:
        os.remove(os.path.join(bd, n))
    _atomic(os.path.join(path, "PACKED.json"), json.dumps(rec, sort_keys=True, indent=1).encode())
    return rec


_HEX = re.compile(r"[0-9a-f]{64}")


def _read_tables(path):
    """Table bytes by stem. A stem present both plain and gzipped is refused (ValueError)."""
    td, out, seen = os.path.join(path, "tables"), {}, {}
    for fn in sorted(os.listdir(td)):
        if fn.endswith(".jsonl.gz"):
            stem, data = fn[:-9], None
        elif fn.endswith(".jsonl"):
            stem, data = fn[:-6], None
        else:
            continue
        if stem in seen:
            raise ValueError("table %s present as %s and %s" % (stem, seen[stem], fn))
        seen[stem] = fn
        raw = open(os.path.join(td, fn), "rb").read()
        out[stem] = gzip.decompress(raw) if fn.endswith(".gz") else raw
    return out


def _read_blobs(path):
    """Blob bytes by name. Archive members must be regular files named by a 64-hex hash, each once;
    a name both archived and loose is refused (ValueError)."""
    bd, out = os.path.join(path, "blobs"), {}
    pk = os.path.join(bd, "blobs.tar.gz")
    if os.path.exists(pk):
        with tarfile.open(fileobj=io.BytesIO(gzip.decompress(open(pk, "rb").read())), mode="r") as tf:
            for m in tf.getmembers():
                if not m.isreg() or not _HEX.fullmatch(m.name) or m.name in out:
                    raise ValueError("bad blob archive member %r" % (m.name,))
                out[m.name] = tf.extractfile(m).read()
    for n in os.listdir(bd):
        if len(n) == 64:
            if n in out:
                raise ValueError("blob %s both archived and loose" % n)
            out[n] = open(os.path.join(bd, n), "rb").read()
    return out


FORMAT = "repo_prov.pack/1"


def is_packed(path):
    """True when the shard holds compressed tables or a blob archive or a PACKED.json."""
    td, bd = os.path.join(path, "tables"), os.path.join(path, "blobs")
    gz = os.path.isdir(td) and any(f.endswith(".jsonl.gz") for f in os.listdir(td))
    return (gz or os.path.exists(os.path.join(bd, "blobs.tar.gz"))
            or os.path.exists(os.path.join(path, "PACKED.json")))


def _marker(path):
    """Read PACKED.json of a packed shard; raise ValueError when it is missing, corrupt or of another format."""
    mp = os.path.join(path, "PACKED.json")
    if not os.path.exists(mp):
        raise ValueError("packed shard without PACKED.json: " + str(path))
    try:
        rec = json.load(open(mp, encoding="utf-8"))
    except ValueError as e:
        raise ValueError("corrupt PACKED.json: " + str(path)) from e
    if not isinstance(rec, dict) or rec.get("format") != FORMAT:
        raise ValueError("PACKED.json format is not " + FORMAT + ": " + str(path))
    return rec


def load(path, verify=True):
    """Load a plain or packed shard. A packed shard must carry a valid PACKED.json whose table and
    blob hashes match (and whose bundle digest matches, when recorded); otherwise ValueError."""
    if is_packed(path):
        _marker(path)
        if verify:
            bad = check(path)
            if bad:
                raise ValueError("packed shard does not match PACKED.json: %r" % (bad[:5],))
    return _load(path)


def _load(path):
    from glcv.bundle import Bundle
    man = json.load(open(os.path.join(path, "manifest.json"), encoding="utf-8"))
    tables = {t: [json.loads(l) for l in d.decode("utf-8").split("\n") if l.strip()]
              for t, d in _read_tables(path).items()}
    return Bundle(man, tables, _read_blobs(path), path)


def unpack(path, dest, verify=True):
    """Write the plain layout of a shard to dest. A packed shard is checked first (as in load):
    any problem from check() raises ValueError and nothing is written."""
    if verify and is_packed(path):
        bad = check(path)
        if bad:
            raise ValueError("packed shard does not match PACKED.json: %r" % (bad[:5],))
    tabs, blobs = _read_tables(path), _read_blobs(path)
    os.makedirs(os.path.join(dest, "tables"), exist_ok=True)
    os.makedirs(os.path.join(dest, "blobs"), exist_ok=True)
    for fn in ("manifest.json", "stats.jsonl"):
        if os.path.exists(os.path.join(path, fn)):
            _atomic(os.path.join(dest, fn), open(os.path.join(path, fn), "rb").read())
    for t, d in tabs.items():
        _atomic(os.path.join(dest, "tables", t + ".jsonl"), d)
    for n, d in blobs.items():
        _atomic(os.path.join(dest, "blobs", n), d)


def check(path):
    """Re-hash a packed shard against PACKED.json; returns a list of problems (empty = ok).
    Checked: marker format; every listed table present gzipped with matching gz_sha256, sha256 and
    bytes; no unlisted or plain table; blob archive present with matching gz_sha256, no loose blob,
    member names and count; every blob named by its hash; bundle digest recorded and matching."""
    try:
        rec = _marker(path)
    except ValueError as e:
        return [("marker", str(e))]
    tl, bl = rec.get("tables"), rec.get("blobs")
    if not isinstance(tl, dict) or not tl or not isinstance(bl, dict):
        return [("marker", "tables or blobs record missing")]
    bad = []
    td, bd = os.path.join(path, "tables"), os.path.join(path, "blobs")
    files = sorted(os.listdir(td)) if os.path.isdir(td) else []
    for fn in files:
        if fn.endswith(".jsonl"):
            bad.append(("plain table in packed shard", fn))
        elif fn.endswith(".jsonl.gz") and fn[:-3] not in tl:
            bad.append(("table not in PACKED.json", fn[:-3]))
    for fn, r in sorted(tl.items()):
        gp = os.path.join(td, fn + ".gz")
        if not isinstance(r, dict) or not os.path.exists(gp):
            bad.append(("table missing", fn))
            continue
        z = open(gp, "rb").read()
        if _sha(z) != r.get("gz_sha256"):
            bad.append(("table gz_sha256", fn))
        try:
            raw = gzip.decompress(z)
        except (OSError, EOFError, ValueError):
            bad.append(("table not gzip", fn))
            continue
        if _sha(raw) != r.get("sha256"):
            bad.append(("table", fn))
        if len(raw) != r.get("bytes"):
            bad.append(("table bytes", fn))
    pk = os.path.join(bd, "blobs.tar.gz")
    loose = [n for n in os.listdir(bd) if n != "blobs.tar.gz"] if os.path.isdir(bd) else []
    bad += [("loose blob in packed shard", n) for n in loose]
    if not os.path.exists(pk):
        bad.append(("blob archive missing",))
    else:
        if _sha(open(pk, "rb").read()) != bl.get("gz_sha256"):
            bad.append(("blobs gz_sha256",))
        try:
            blobs = _read_blobs(path)
        except (ValueError, OSError, EOFError, tarfile.TarError) as e:
            bad.append(("blob archive", str(e)[:120]))
            blobs = None
        if blobs is not None:
            if len(blobs) != bl.get("count"):
                bad.append(("blob count", len(blobs), bl.get("count")))
            bad += [("blob", n) for n, d in sorted(blobs.items()) if _sha(d) != n]
    if not rec.get("bundle_digest"):
        bad.append(("digest not recorded",))
    elif not bad:
        try:
            if _load(path).digest() != rec["bundle_digest"]:
                bad.append(("digest",))
        except ValueError as e:
            bad.append(("digest", str(e)[:120]))
    return bad


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tests"))
    from glcv.bundle import Bundle
    cmd, p = sys.argv[1], sys.argv[2]
    if cmd == "pack":
        d = Bundle.load(p).digest()
        print(json.dumps(pack(p, d)["blobs"]))
        print("check", check(p) or "ok")
    elif cmd == "check":
        print(check(p) or "ok")
    elif cmd == "unpack":
        unpack(p, sys.argv[3])
