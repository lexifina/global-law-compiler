"""Per-unit list of held PDFs and the act file (md front matter) that names each one.

Reads only the unit root folder named in the census (census_units.jsonl); never walks /data/lint.
Folders holding SEALED.md are skipped with everything below them, and so is .git.
A PDF is linked to an act file when the act file names it by facsimile_path / source_file /
original_path, or by source_files[].sha256 or source_sha256 equal to the PDF hash, or when a unit
manifest (source-manifest.tsv) pairs them. Unlinked PDFs are kept with no act metadata and counted
(unlinked), so the gap is explicit."""
import csv, hashlib, json, os, re, time

CENSUS = "/data/lint/work/ast/leg/out/census_units.jsonl"
FAMILY = "/data/lint/work/ast/leg/out/fam_pdf.txt"
EXTRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covmap_extra.tsv")  # coverage-map assignment rows
NOT_PDF_DERIVED = {"n:be"}          # Justel HTML; listed in fam_pdf by the census, not PDF-derived
EXCLUDE_UNITS = set()               # UN pilot units belong to glc-p8-pdf (none are in fam_pdf)
_KV = re.compile(r'^([A-Za-z_][\w-]*):\s*(.*)$')
LINK_KEYS = ("facsimile_path", "source_file", "original_path", "pdf_path", "source_pdf")
HASH_KEYS = ("source_sha256", "source_pdf_sha256")
PAYLOAD_KEYS = ("source_payload_sha256",)  # counted only when equal to a held PDF (a payload may be another format)
LICENCE_NOTE = "no licence statement found in the holding (LICENSE, LICENSE.md, corpus.json)"
_UTCZ = re.compile(r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?)(Z|\+00:00|\+0000)$")


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def front_matter(p):
    """Flat key: value lines between the first two --- lines; quoted strings and JSON values decoded."""
    out = {}
    with open(p, encoding="utf-8", errors="replace") as f:
        if f.readline().strip() != "---":
            return out
        for line in f:
            if line.strip() == "---":
                break
            m = _KV.match(line.rstrip("\n"))
            if not m:
                continue
            k, v = m.group(1), m.group(2).strip()
            if v[:1] in ('"', "[", "{"):
                try:
                    v = json.loads(v)
                except ValueError:
                    v = v.strip('"')
            elif v[:1] == "'":
                v = v.strip("'")
            out[k] = v
    return out


def extra_units(extra=None):
    """Collections named outside the census family list (coverage map assignment): (unit, root) for rows marked
    eligible (PDF bytes held); other rows (no_pdf_bytes_held, path_not_held) are listed gaps, never parsed."""
    extra = EXTRA if extra is None else extra
    if not extra or not os.path.exists(extra):
        return []
    out = []
    for l in open(extra, encoding="utf-8").read().splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        f = l.split("\t")
        if len(f) >= 4 and f[3].strip() == "eligible":
            out.append((f[0], f[1]))
    return out


def units(census=CENSUS, family=FAMILY, extra=None):
    want = [l.split("\t")[0] for l in open(family, encoding="utf-8").read().splitlines() if l.strip()]
    roots = {}
    for l in open(census, encoding="utf-8"):
        r = json.loads(l)
        if r["u"] in want:
            roots[r["u"]] = r["root"]
    for u, root in extra_units(extra):
        if u not in want:
            want.append(u)
            roots[u] = root
        elif not roots.get(u):
            roots[u] = root
    return [(u, roots.get(u)) for u in want if u not in NOT_PDF_DERIVED and u not in EXCLUDE_UNITS
            and not barred(roots.get(u))]


def barred(root):
    """Sealed or separately collected holdings are never inputs: the court copy under rights review, Austrian RIS,
    and any root holding SEALED.md."""
    r = (root or "").lower()
    if "coe-ecthr" in r or "ris.bka" in r or "austria-ris" in r:
        return True
    return bool(root) and os.path.exists(os.path.join(root, "SEALED.md"))


def walk(root):
    pdfs, mds, sealed = [], [], []
    for d, ds, fs in os.walk(root):
        if "SEALED.md" in fs:
            sealed.append(os.path.relpath(d, root)); ds[:] = []; continue
        ds[:] = sorted(x for x in ds if x != ".git")
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(d, f), root)
            if f.lower().endswith(".pdf"):
                pdfs.append(rel)
            elif f.endswith(".md") and f not in ("README.md", "SOURCE.md", "LICENSE.md"):
                mds.append(rel)
    return sorted(pdfs), sorted(mds), sealed


def licence_of(root):
    for name in ("LICENSE", "LICENSE.md"):
        p = os.path.join(root, name)
        if os.path.exists(p):
            t = open(p, encoding="utf-8", errors="replace").read().strip()
            if t:
                return t.splitlines()[0][:300]
    p = os.path.join(root, "corpus.json")
    if os.path.exists(p):
        try:
            c = json.load(open(p, encoding="utf-8"))
        except ValueError:
            c = {}
        for k in ("licence", "license", "rights"):
            if isinstance(c.get(k), str) and c[k].strip():
                return c[k][:300]
    return None


def utc_norm(v):
    """(UTC instant ending in Z, None) for Z / +00:00 / +0000 forms; (None, raw) for anything else (other
    offsets, dates without a time), so the raw value is kept and never shifted by guesswork; (None, None) for none."""
    if v is None or v == "":
        return None, None
    m = _UTCZ.match(str(v).strip())
    if m:
        return m.group(1) + "Z", None
    return None, str(v)


def held_mtime(path):
    """The held copy's modification time as a UTC instant ending in Z (whole seconds)."""
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(os.stat(path).st_mtime)))


def _first_str(*vs):
    return next((v.strip() for v in vs if isinstance(v, str) and v.strip()), None)


def unit_manifests(root, pdfs):
    """pdf rel path -> dict(url, sha256, retrieved_at, act, by) from the unit's own manifests:
    facsimiles-*/manifest.json lists, MANIFEST.json acts[], manifest.tsv (file or path_stem) and
    source-manifest.tsv. The first manifest naming a PDF wins (sorted order)."""
    out, pset = {}, set(pdfs)
    def put(pdf, url, h, at, act, by):
        pdf = os.path.normpath(pdf) if pdf else None
        if pdf in pset and pdf not in out:
            if act and not os.path.exists(os.path.join(root, act)):
                act = None
            out[pdf] = dict(url=url, sha256=(h or "").lower() or None, retrieved_at=at, act=act, by=by)
    try:
        tops = sorted(os.listdir(root))
    except OSError:
        tops = []
    for t in tops:
        mp = os.path.join(root, t, "manifest.json")
        if not (t.startswith("facsimiles") and os.path.isfile(mp)):
            continue
        try:
            m = json.load(open(mp, encoding="utf-8"))
        except ValueError:
            continue
        for e in (m if isinstance(m, list) else []):
            if not isinstance(e, dict):
                continue
            cps = e.get("corpus_paths") if isinstance(e.get("corpus_paths"), list) else []
            act = _first_str(e.get("corpus_path"), *sorted(x for x in cps if isinstance(x, str)))
            put(e.get("facsimile_path"), _first_str(e.get("url")), _first_str(e.get("sha256"), e.get("source_sha256")),
                e.get("retrieved_at"), act, "manifest.json")
    mp = os.path.join(root, "MANIFEST.json")
    if os.path.isfile(mp):
        try:
            m = json.load(open(mp, encoding="utf-8"))
        except ValueError:
            m = {}
        for e in (m.get("acts") if isinstance(m, dict) and isinstance(m.get("acts"), list) else []):
            if isinstance(e, dict) and isinstance(e.get("file"), str):
                put(e["file"], _first_str(e.get("source_url"), e.get("url")), _first_str(e.get("sha256")),
                    e.get("retrieved_at"), os.path.splitext(e["file"])[0] + ".md", "MANIFEST.json")
    stems = {}
    for p in pdfs:
        stems.setdefault(os.path.splitext(p)[0], []).append(p)
    for name in ("manifest.tsv", "source-manifest.tsv"):
        mp = os.path.join(root, name)
        if not os.path.isfile(mp):
            continue
        with open(mp, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                url = _first_str(r.get("payload_url"), r.get("source_url"), r.get("url"))
                h, at = _first_str(r.get("sha256"), r.get("source_sha256")), _first_str(r.get("retrieved_at"))
                fx = _first_str(r.get("file"), r.get("facsimile"), r.get("source_file"))
                act = _first_str(r.get("text_file"), r.get("act_file"))
                if fx:
                    put(fx, url, h, at, act, name)
                stem = _first_str(r.get("path_stem"))
                if stem:
                    hits = [p for k, v in stems.items() if k == stem or k.endswith("/" + stem) for p in v]
                    for p in sorted(hits):
                        put(p, url, h, at, act or ("acts/" + stem + ".md"), name)
    return out


def _manifest_pairs(root):
    """(pdf rel path -> manifest row) from source-manifest.tsv (columns facsimile / act_file / source_url)."""
    out = {}
    p = os.path.join(root, "source-manifest.tsv")
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            fx = (r.get("facsimile") or r.get("source_file") or "").strip()
            if fx:
                out[os.path.normpath(fx)] = r
    return out


def stated_sha(fm, h, held, mf_sha=None):
    """(ok, note) for the stated hash against this PDF's hash h; held = hashes of all PDFs in the unit.
    The act file's hash (source_sha256, source_pdf_sha256, source_files[].sha256) comes first; when it
    states none, the unit manifest's hash for this PDF (mf_sha) is used. ok True: the stated hash is h.
    ok None: none stated (note "none"), or the stated hash is that of another held PDF (note "other_file":
    one act file, several PDFs). ok False: the stated hash matches no held PDF (note "mismatch")."""
    stated = [fm[k].lower() for k in HASH_KEYS if isinstance(fm.get(k), str) and fm[k]]
    stated += [fm[k].lower() for k in PAYLOAD_KEYS if isinstance(fm.get(k), str) and fm[k].lower() in held]
    if isinstance(fm.get("source_files"), list):
        stated += [x["sha256"].lower() for x in fm["source_files"] if isinstance(x, dict) and isinstance(x.get("sha256"), str)]
    if not stated and mf_sha:
        stated = [mf_sha.lower()]
    if not stated:
        return None, "none"
    if h in stated:
        return True, "match"
    if any(x in held for x in stated):
        return None, "other_file"
    return False, "mismatch"


def _corpus_source(root):
    p = os.path.join(root, "corpus.json")
    if not os.path.exists(p):
        return None, None
    try:
        c = json.load(open(p, encoding="utf-8"))
    except ValueError:
        return None, None
    if not isinstance(c, dict):
        return None, None
    return _first_str(c.get("source"), c.get("source_url")), _first_str(c.get("source_sha256"))


def unit_records(u, root):
    """Returns (records, summary). One record per PDF file (path order); the same bytes at two paths give
    two records with the same sha256. A record: unit, root, path, sha256, bytes, act (md rel path or None),
    meta (front matter subset), retrieved_from, retrieved_at (UTC, Z), licence ("not_recorded" when the
    holding states none), linked_by, ext (licence_note, retrieved_at_raw when present, retrieval_basis
    "stated" or "held_copy_mtime" when the holding states no UTC retrieval time)."""
    pdfs, mds, sealed = walk(root)
    by_path, by_sha = {}, {}
    for m in mds:
        fm = front_matter(os.path.join(root, m))
        if not fm:
            continue
        for k in LINK_KEYS:
            v = fm.get(k)
            if not (isinstance(v, str) and v.lower().endswith(".pdf")) or v.lower().startswith(("http://", "https://")):
                continue
            if "/" not in v:
                v = os.path.join(os.path.dirname(m), v)
            by_path.setdefault(os.path.normpath(v), []).append((m, fm, k))
        shas = [fm[k] for k in HASH_KEYS if isinstance(fm.get(k), str) and fm[k]]
        shas += [fm[k] for k in PAYLOAD_KEYS if isinstance(fm.get(k), str) and fm[k]]
        if isinstance(fm.get("source_files"), list):
            shas += [x.get("sha256") for x in fm["source_files"] if isinstance(x, dict) and x.get("sha256")]
        for h in shas:
            by_sha.setdefault(h.lower(), []).append((m, fm, "sha256"))
    mfs = unit_manifests(root, pdfs)
    c_url, c_sha = _corpus_source(root)
    lic = licence_of(root) or "not_recorded"
    recs, unlinked = [], 0
    hashes = {p: sha_file(os.path.join(root, p)) for p in pdfs}
    held = set(hashes.values())
    for p in pdfs:
        h = hashes[p]
        hits = by_path.get(os.path.normpath(p)) or by_sha.get(h) or []
        mf = mfs.get(os.path.normpath(p)) or {}
        if not hits and mf.get("act"):
            hits = [(mf["act"], front_matter(os.path.join(root, mf["act"])), mf["by"])]
        act, fm, how = (sorted(hits, key=lambda x: x[0])[0] if hits else (None, {}, mf.get("by")))
        if act is None:
            unlinked += 1
        src_url = _first_str(fm.get("source_url"), fm.get("official_url"), fm.get("source"))
        if src_url and not src_url.lower().startswith(("http://", "https://")):
            src_url = None
        if not src_url and isinstance(fm.get("source_files"), list):
            src_url = next((x.get("url") for x in fm["source_files"] if isinstance(x, dict) and x.get("sha256") == h), None)
        if not src_url:
            v = fm.get("source_pdf")
            if isinstance(v, str) and v.lower().startswith(("http://", "https://")):
                src_url = v.strip()
        if not src_url:
            src_url = mf.get("url")
        if not src_url and c_url and c_sha and c_sha.lower() == h:
            src_url = c_url
        at, at_raw = utc_norm(_first_str(fm.get("retrieved_at")) or _first_str(mf.get("retrieved_at")))
        ss = stated_sha(fm, h, held, mf.get("sha256"))
        meta = {k: fm[k] for k in ("title", "number", "date", "year", "kind", "language", "issuer", "jurisdiction",
                                   "official_url", "source_sha256", "source_pages", "quality", "source_quality")
                if k in fm and isinstance(fm[k], (str, int))}
        ext = {}
        if lic == "not_recorded":
            ext["licence_note"] = LICENCE_NOTE
        if at_raw:
            ext["retrieved_at_raw"] = at_raw
        if at is None:
            # The holding states no UTC retrieval time: the held copy's modification time stands in
            # (UTC, whole seconds) and the basis says so.
            at = held_mtime(os.path.join(root, p))
            ext["retrieval_basis"] = "held_copy_mtime"
        else:
            ext["retrieval_basis"] = "stated"
        recs.append(dict(unit=u, root=root, path=p, sha256=h, bytes=os.path.getsize(os.path.join(root, p)),
                         act=act, acts_linked=sorted({x[0] for x in hits}), meta=meta,
                         stated_sha_ok=ss[0], stated_sha_note=ss[1],
                         retrieved_from=src_url, retrieved_at=at, licence=lic, linked_by=how, ext=ext))
    summ = dict(unit=u, root=root, pdfs=len(pdfs), acts_md=len(mds), unlinked=unlinked, sealed_skipped=sealed,
                distinct_sha=len({r["sha256"] for r in recs}),
                no_url=sum(1 for r in recs if not r["retrieved_from"]),
                stated_sha={k: sum(1 for r in recs if r["stated_sha_note"] == k) for k in ("match", "other_file", "mismatch", "none")})
    return recs, summ


def main():
    import argparse, gzip
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--unit", action="append")
    a = ap.parse_args()
    rows = []
    for u, root in units():
        if a.unit and u not in a.unit:
            continue
        if not root or not os.path.isdir(root):
            print(json.dumps(dict(unit=u, root=root, missing=True))); continue
        recs, s = unit_records(u, root)
        print(json.dumps(s))
        rows += recs
    with gzip.open(a.out + ".tmp", "wt", encoding="utf-8") as f:
        f.write("unit\tpath\tsha256\tbytes\tact\tlinked_by\tstated_sha_ok\tretrieved_from\tstated_sha_note\n")
        for r in rows:
            f.write("\t".join(str(r[k]) for k in ("unit", "path", "sha256", "bytes", "act", "linked_by",
                                                  "stated_sha_ok", "retrieved_from", "stated_sha_note")) + "\n")
    os.replace(a.out + ".tmp", a.out)


if __name__ == "__main__":
    main()
