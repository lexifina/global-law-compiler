"""Inventory of the held court-decision collections (read only).
Lists /data/lint/jud/corpora/<court>/ (sealed folders and the courts collected by the RIS fetcher
excluded before any file is opened), reads each decisions.csv and resolves a spaced sample of rows
to their held files. usage: python -m compiler.frontends.courts.inventory OUT.json"""
import csv, json, os, sys, collections
csv.field_size_limit(1 << 30)
ROOT = os.environ.get("GLC_JUD_CORPORA", "/data/lint/jud/corpora")
SEALED_NAMES = {"coe-ecthr"}
RIS_COURTS = {"at-vfgh", "at-vwgh", "at-ogh", "at-bvwg", "at-lvwg"}
IDCOLS = ("official_identifier", "official_id", "ECLI or other official identifier")
EXTS = (".txt", ".md", ".xml", ".html", ".htm", ".pdf", ".json")
SUBS = ("text/", "", "texts/", "txt/", "xml/", "pdf/", "html/", "files/", "raw/")


def excluded(court):
    """Why a court folder is not opened (None when it is in scope)."""
    if court in SEALED_NAMES:
        return "sealed"
    if os.path.exists(os.path.join(ROOT, court, "SEALED.md")):
        return "sealed"
    if court in RIS_COURTS or court.startswith("at-lvwg"):
        return "collected by the RIS fetcher"
    return None


def courts():
    out = []
    for c in sorted(os.listdir(ROOT)):
        if not os.path.isdir(os.path.join(ROOT, c)):
            continue
        out.append((c, excluded(c)))
    return out


def table(court):
    p = os.path.join(ROOT, court, "decisions.csv")
    if not os.path.isfile(p):
        return None, []
    with open(p, newline="", encoding="utf-8", errors="replace") as f:
        r = csv.DictReader(f)
        rows = list(r)
        return r.fieldnames, rows


def resolve(court, row):
    d = os.path.join(ROOT, court)
    i = (row.get("decision_id") or "").strip()
    f = (row.get("file") or row.get("text_file") or row.get("path") or "").strip()
    cands = []
    if f:
        cands += [f if f.startswith("/") else os.path.join(d, f), os.path.join(d, "text", f), os.path.join(d, "texts", f)]
    if i and "/" not in i and i not in (".", ".."):
        for sub in SUBS:
            for ext in EXTS:
                cands.append(os.path.join(d, sub + i + ext))
    base = None
    for c in cands:
        if os.path.isfile(c):
            base = base or os.path.realpath(d) + os.sep
            if os.path.realpath(c).startswith(base):
                return c
    return None


def spaced(rows, n):
    rs = sorted(rows, key=lambda r: r.get("decision_id") or "")
    if len(rs) <= n:
        return rs
    step = len(rs) / n
    return [rs[int(k * step + step / 2)] for k in range(n)]


def main(out):
    res = []
    for c, why in courts():
        if why:
            res.append(dict(court=c, excluded=why)); continue
        cols, rows = table(c)
        if cols is None:
            res.append(dict(court=c, rows=0, note="no decisions.csv")); continue
        ext, found, sz = collections.Counter(), 0, 0
        samp = spaced(rows, 40)
        for r in samp:
            p = resolve(c, r)
            if p:
                found += 1
                ext[os.path.splitext(p)[1].lower()] += 1
                sz += os.path.getsize(p)
        res.append(dict(court=c, rows=len(rows), columns=cols, sample=len(samp), resolved=found,
                        formats=dict(ext), mean_bytes=int(sz / found) if found else 0,
                        est_bytes=int(sz / found * len(rows)) if found else 0))
    res.sort(key=lambda x: -x.get("rows", 0))
    tmp = out + ".tmp"
    with open(tmp, "w") as f:
        json.dump(res, f, indent=0, ensure_ascii=False)
    os.replace(tmp, out)


if __name__ == "__main__":
    main(sys.argv[1])


def ambiguous_ids(rows):
    """Identifier values (official_identifier, case_number) that the court's table gives to more than one
    decision_id (FLAG-70163). Such values are kept as candidates, never as official ids."""
    seen = {}
    for r in rows:
        did = (r.get("decision_id") or "").strip()
        for col in ("official_identifier", "case_number"):
            v = (r.get(col) or "").strip()
            if v:
                seen.setdefault(v, set()).add(did)
    return frozenset(v for v, ds in seen.items() if len(ds) > 1)
