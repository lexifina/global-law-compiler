"""Release-manifest checks for the store (step 1), written against the DRAFT interface posted in
status/glc-core-store.json .interface (no store revision yet). A release manifest carries an
"identity" record: contract_version, resolver_version, registry_snapshot (sha256 of the registry
snapshot object), registry_rows, hash_encoding. A release is refused when a field is missing, the
snapshot object is missing or does not match its hash, the snapshot is not an append-only successor
of the current release's snapshot, or a roll-back targets a release revoked since."""
import hashlib, json

FIELDS = ("contract_version", "resolver_version", "registry_snapshot", "registry_rows", "hash_encoding")

def _rows(blob):
    return [json.loads(l) for l in blob.decode().splitlines() if l.strip()]

def append_only(prev_blob, new_blob):
    """Default successor rule: every previous registry row is present, unchanged and in order, at the
    head of the new snapshot. glc-core-id supplies the real callable; this is the fixture's stand-in."""
    p, n = _rows(prev_blob), _rows(new_blob)
    return len(n) >= len(p) and n[:len(p)] == p

def check_release(manifest, objects, current=None, successor=append_only):
    """objects: {sha256: bytes}. current: the current release manifest or None. Returns a list of
    refusal reasons; empty means accepted."""
    bad = []
    idr = manifest.get("identity") or {}
    for f in FIELDS:
        if idr.get(f) in (None, ""):
            bad.append("identity field missing: " + f)
    h = idr.get("registry_snapshot")
    blob = objects.get(h) if h else None
    if h and blob is None:
        bad.append("registry snapshot object missing")
    elif blob is not None:
        if hashlib.sha256(blob).hexdigest() != h:
            bad.append("registry snapshot does not match its hash")
        elif idr.get("registry_rows") is not None and len(_rows(blob)) != idr["registry_rows"]:
            bad.append("registry_rows differs from the snapshot")
        elif idr.get("registry_head") is not None and chain_head(blob) != idr["registry_head"]:
            bad.append("registry_head differs from the snapshot's last row hash")
    if current is not None and blob is not None and not bad:
        ph = (current.get("identity") or {}).get("registry_snapshot")
        pb = objects.get(ph)
        try:
            ok = successor(pb, blob) if pb is not None else False
        except Exception:
            ok = False
        if ok is not True:   # only a literal True accepts: None or a raised error is a refusal
            bad.append("registry snapshot is not a successor of the current release")
    return bad

def check_rollback(target_id, releases, revocations):
    """releases: {id: manifest with "sealed_at"}; revocations: [{"release": id, "at": t} or
    {"key": k, "at": t}]. A roll-back is refused to a release that is revoked, or that is older than a
    key revocation (it would bring a revoked key back)."""
    m = releases.get(target_id)
    if m is None:
        return ["roll-back target unknown"]
    bad = []
    for r in revocations:
        if r.get("release") == target_id:
            bad.append("roll-back target is revoked")
        elif r.get("key") and m.get("sealed_at", "") < r.get("at", ""):
            if r["key"] in set(m.get("keys", ())):
                bad.append("roll-back would restore revoked key " + r["key"])
    return bad

def chain_head(blob):
    rows = _rows(blob)
    return rows[-1].get("hash") if rows else None

def _row_hash(prev, row):
    body = {k: v for k, v in row.items() if k != "hash"}
    return hashlib.sha256((prev + json.dumps(body, sort_keys=True, separators=(",", ":"))).encode()).hexdigest()

def chain_ok(blob):
    """Fixture chain: row i has seq i (from 1) and hash = sha256(previous hash + canonical row)."""
    prev = ""
    try:
        for i, r in enumerate(_rows(blob), 1):
            if r.get("seq") != i or r.get("hash") != _row_hash(prev, r):
                return False
            prev = r["hash"]
    except (ValueError, AttributeError, UnicodeDecodeError):
        return False
    return True

def chain_successor(prev_blob, new_blob):
    """Stand-in with the semantics stated in glc-core-id's draft for is_successor: both blobs verify as
    whole chains and new_blob begins with prev_blob byte for byte (equal blob: successor with zero new
    rows; empty prev_blob precedes any valid registry). Never raises, never returns None."""
    return bool(chain_ok(prev_blob) and chain_ok(new_blob) and new_blob.startswith(prev_blob))

def make_chain(bodies):
    out, prev = [], ""
    for i, b in enumerate(bodies, 1):
        r = dict(b, seq=i); r["hash"] = _row_hash(prev, r); prev = r["hash"]; out.append(r)
    return "".join(json.dumps(r, sort_keys=True) + "\n" for r in out).encode()
