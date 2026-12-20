"""Ownership map: which index unit and act each upstream tax tree belongs to.

Labelling and diagnostic routing only (decision E, amended): nothing is discarded.
Input: frozen upstream meta (meta3.jsonl) + index/<unit>/acts.parquet (read only).
"""
import json, re, sys, os, collections
from urllib.parse import urlsplit, unquote

FOLDER_TO_UNIT = {"uk": "gb", "cn-hk": "hk", "cn-mo": "mo"}
UK_CODE = {"CTA2010": "ukpga/2010/4", "IHTA": "ukpga/1984/51", "IHTA1984": "ukpga/1984/51",
           "ITEPA": "ukpga/2003/1", "ITEPA2003": "ukpga/2003/1", "SSCBA": "ukpga/1992/4",
           "SSCBA1992": "ukpga/1992/4"}


def norm_url(u):
    if not u:
        return None
    s = urlsplit(u.strip())
    host = s.netloc.lower().removeprefix("www.")
    path = unquote(s.path).rstrip("/")
    return host + path


def load_index(index_root, unit):
    import pyarrow.parquet as pq
    p = os.path.join(index_root, unit, "acts.parquet")
    if not os.path.exists(p):
        return None
    rows = pq.read_table(p, columns=["act_id", "official_url", "corpus_path", "title"]).to_pylist()
    ids = {r["act_id"] for r in rows}
    by_url = collections.defaultdict(set)
    by_title = collections.defaultdict(set)
    by_abbr = collections.defaultdict(set)
    by_cp = collections.defaultdict(set)
    for r in rows:
        if r["corpus_path"]:
            by_cp[r["corpus_path"].strip("/")].add(r["act_id"])
            by_cp[re.sub(r"\.(md|xml|txt|html?)$", "", r["corpus_path"].strip("/"))].add(r["act_id"])
        nu = norm_url(r["official_url"])
        if nu:
            by_url[nu].add(r["act_id"])
        t = (r["title"] or "").strip().casefold()
        if t:
            by_title[t].add(r["act_id"])
        m = re.search(r"\(([^()]{2,15})\)\s*$", r["title"] or "")
        if m:
            by_abbr[m.group(1).casefold()].add(r["act_id"])
    return {"ids": ids, "url": by_url, "title": by_title, "abbr": by_abbr, "cp": by_cp, "rows": len(rows)}


def gb_act_from_url(nu):
    m = re.match(r"legislation\.gov\.uk/([a-z]+)/(\d{4})/(\d+)", nu or "")
    return "%s/%s/%s" % m.groups() if m else None


def candidates(m, unit, ix):
    """Yield (act_id, method, note) in rule order; first unique hit wins."""
    g = m.get("git") or {}
    if g.get("path"):
        p = g["path"].strip("/")
        yield ({p} & ix["ids"], "git_path", p)
    urls = [m.get("official_url"), m.get("url")] + list(m.get("vurls") or [])
    for u in urls:
        if u and "web.archive.org/web/" in u:
            u = re.sub(r"^.*?web\.archive\.org/web/[^/]+/", "", u)
        nu = norm_url(u)
        if not nu:
            continue
        gm = re.match(r"(?:raw\.)?github(?:usercontent)?\.com/[^/]+/[^/]+/(?:blob/|tree/)?[0-9a-f]{7,40}/(.+)", nu)
        if gm:
            parts = gm.group(1).split("/")
            for k in range(len(parts), 0, -1):
                pre = re.sub(r"\.(md|xml|txt|html?)$", "", "/".join(parts[:k]))
                if pre in ix["cp"]:
                    yield (ix["cp"][pre], "mirror_path", pre)
                    break
            continue
        if unit == "us":
            mm = re.match(r"uscode\.house\.gov/.*?/t(\d+)/", nu + "/")
            if mm:
                yield ({"title-" + mm.group(1)} & ix["ids"], "url_path", "title-" + mm.group(1))
        if nu in ix["url"]:
            yield (ix["url"][nu], "url_exact", nu)
        if unit == "gb":
            a = gb_act_from_url(nu)
            if a:
                yield ({a} & ix["ids"] or {"?" + a}, "url_path", a)
        if unit == "de":
            mm = re.match(r"gesetze-im-internet\.de/([^/]+)", nu)
            if mm:
                yield ({"bund/gesetze/" + mm.group(1)} & ix["ids"], "url_path", mm.group(1))
        if unit == "ee":
            mm = re.match(r"riigiteataja\.ee/(?:api/v1/)?akt/(\d{9,})", nu)
            if mm:
                hits = {a for k, v in ix["url"].items() if k.endswith("/akt/" + mm.group(1)) for a in v}
                yield (hits, "url_exact", "rt " + mm.group(1))
        # prefix: upstream is a part of an indexed act
        parts = nu.split("/")
        for k in range(len(parts) - 1, 2, -1):  # at least host + 2 path segments
            pre = "/".join(parts[:k])
            if pre in ix["url"]:
                yield (ix["url"][pre], "url_prefix", pre)
                break
    if unit == "de":
        mm = re.match(r"([a-z0-9_]+?)_{2,3}", os.path.basename(m["file"]))
        if mm:
            yield ({"bund/gesetze/" + mm.group(1)} & ix["ids"], "file_slug", mm.group(1))
    if unit == "gb":
        code = re.split(r"[_/]", m.get("act") or "")[0].upper()
        for c in (code, re.sub(r"\d+$", "", code)):
            if c in UK_CODE:
                yield ({UK_CODE[c]} & ix["ids"], "act_code", c)
    abbr = None
    if unit == "ee":
        a = m.get("act") or ""
        mm = re.match(r"(?:ee_|rt_)?([A-Za-zÕÄÖÜõäöü]+)", a)
        abbr = mm.group(1) if mm else None
        if abbr and abbr.lower() not in ("ee", "rt", "reg", "res"):
            yield (ix["abbr"].get(abbr.casefold(), set()), "abbreviation", abbr)
    t = (m.get("title") or "").strip().casefold()
    if t:
        yield (ix["title"].get(t, set()), "title_exact", t[:60])


EXCERPT_RE = re.compile(r"(para-|_s\d|_sch\d|section|article|_art|_a\d|__\d|§|_l\d+-|_r\d|\bart\.)", re.I)
# FLAG-20103: hosts are matched on the parsed host name (equal, or a sub-domain), never as a
# substring of the address ("legalaffairs.gov.tt" must not match "irs.gov").
AUTHORITY_HOSTS = ("emta.ee", "irs.gov", "impots.gouv.fr", "bzst.de")
AUTHORITY_PATHS = (("gov.uk", "/guidance"),)  # host, path prefix
AUTHORITY_LABELS = ("hmrc",)  # a whole label of the host name, e.g. hmrc.gov.uk


def host_is(host, h):
    return host == h or host.endswith("." + h)


def authority_page(url):
    if not url:
        return False
    s = urlsplit(url.strip())
    host = (s.hostname or "").lower().removeprefix("www.")
    path = unquote(s.path)
    if not host:
        return False
    if any(host_is(host, h) for h in AUTHORITY_HOSTS):
        return True
    if any(host_is(host, h) and (path == p or path.startswith(p + "/")) for h, p in AUTHORITY_PATHS):
        return True
    return any(lab in AUTHORITY_LABELS for lab in host.split("."))


def tree_kind(m):
    if not m.get("tree"):
        return "data_side_file"
    url = m.get("official_url") or m.get("url") or ""
    nu = norm_url(url) or ""
    if authority_page(url) and "legislation" not in nu:
        return "not_an_instrument"
    if EXCERPT_RE.search(m["file"]) or EXCERPT_RE.search(m.get("title") or "") or EXCERPT_RE.search(nu):
        return "excerpt"
    return "whole_act"


def resolve(m, unit, ix):
    if ix is None:
        return None, "none", "no index for unit", "unit_not_indexed"
    for hits, method, note in candidates(m, unit, ix):
        real = {h for h in hits if not h.startswith("?")}
        if len(real) == 1:
            return next(iter(real)), method, note, "matched"
        if len(real) > 1 and method == "url_prefix":
            continue
        if len(real) > 1:
            return None, method, "ambiguous: " + ",".join(sorted(real)[:5]), "ambiguous"
        if hits and all(h.startswith("?") for h in hits):
            return None, method, "act %s not in index" % next(iter(hits))[1:], "not_held_in_index"
    if unit == "us":
        st = re.match(r"([a-z]{2}|seattle|chicago|lacity|nyc)_", os.path.basename(m["file"]))
        if st and st.group(1) not in ("us", "fr"):
            return None, "file_prefix", "sub-national: " + st.group(1), "subnational_not_in_index"
    return None, "none", "", "unmatched"


def tree_git(ast_root, rel):
    """The tree's own git block (meta keeps only the repo name)."""
    with open(os.path.join(ast_root, rel), encoding="utf-8") as f:
        d = json.load(f)
        g = d.get("git") if isinstance(d, dict) else None
    return g if isinstance(g, dict) else ({"repo": g} if g else None)


def version_relation(m, unit, act_id, ix):
    """Riigi Teataja: compare the upstream RT text id with the index's current one."""
    if unit != "ee" or not act_id:
        return None
    up = re.findall(r"(\d{12})", (m.get("src") or "") + " " + (m.get("official_url") or ""))
    cur = [k.rsplit("/", 1)[-1] for k, v in ix["url"].items() if act_id in v]
    if not up:
        return "upstream_version_unknown"
    return "same_version" if up[0] in cur else "other_version:%s(index %s)" % (up[0], ",".join(cur) or "-")


RT_ID = re.compile(r"(?<!\d)(\d{12})(?!\d)")
LABEL = re.compile(r"_v((?:19|20)\d\d)(?=[_.])")


def _ids(v):
    v = (v or "").strip() if isinstance(v, str) else ""
    return "" if v in ("", "null", "None") else v


def version_evidence(m, index_version_ids):
    """FLAG-10148: how the upstream tree's version is known, against the index's current ids.

    certain: a version id carried by the tree itself (a 12-digit Riigi Teataja text id).
    uncertain: the id comes only from the official URL, or from a file name used as an id,
    or there is no id on one side. contradictory: a dated version label (e.g. _v2024_) whose
    year differs from the publication year of the current text id the URL points to."""
    cur = [x for x in (index_version_ids or []) if _ids(x)]
    raw = [_ids(v.get("version_id")) for v in (m.get("vers") or []) if isinstance(v, dict)]
    raw.append(_ids(m.get("version_id")))
    tree, derived = [], []
    for v in filter(None, raw):
        (tree if RT_ID.fullmatch(v) else derived).extend(RT_ID.findall(v) if not RT_ID.fullmatch(v) else [v])
    url_ids = RT_ID.findall(m.get("official_url") or "")
    label = m.get("version_label")
    if not label:
        lm = LABEL.search(m.get("file") or m.get("upstream_file") or "")
        label = lm.group(1) if lm else None
    if tree:
        up, how = tree[0], "tree_version_id"
    elif derived:
        up, how = derived[0], "file_name_version_id"
    elif url_ids:
        up, how = url_ids[0], "official_url_only"
    else:
        up, how = None, None
    if up is None:
        rel = "upstream_version_unknown"
    elif not cur:
        rel = "index_version_unknown"
    elif up in cur:
        rel = "same_version"
    else:
        rel = "other_version:%s(index %s)" % (up, ",".join(cur))
    cert = "certain" if how == "tree_version_id" and rel != "index_version_unknown" else "uncertain"
    if label and up and up[5:9] != str(label) and how != "tree_version_id":
        cert = "contradictory"
    return {"version_relation": rel, "version_certainty": cert, "version_evidence": how,
            "tree_version_ids": tree, "index_version_ids": cur, "version_label": label}


def index_version_ids(unit, act_id, ix):
    if unit != "ee" or not act_id or not ix:
        return []
    return sorted({k.rsplit("/", 1)[-1] for k, v in ix["url"].items() if act_id in v})


def build(meta_path, index_root, units=None, ast_root=None):
    out, cache = [], {}
    for line in open(meta_path, encoding="utf-8"):
        m = json.loads(line)
        folder = m["file"].split("/")[0]
        unit = FOLDER_TO_UNIT.get(folder, folder)
        if units and unit not in units:
            continue
        if unit not in cache:
            cache[unit] = load_index(index_root, unit)
        m["git"] = tree_git(ast_root, m["file"]) if ast_root else (
            m["git"] if isinstance(m.get("git"), dict) else ({"repo": m["git"]} if m.get("git") else None))
        tk = tree_kind(m)
        act_id, method, note, status = resolve(m, unit, cache[unit])
        if tk in ("data_side_file", "not_an_instrument") and status != "matched":
            status = tk
        g = m.get("git") or None
        out.append({
            "upstream_file": m["file"], "sha256": m["sha256"], "upstream_cc": m.get("cc"),
            "index_unit": unit, "act": m.get("act"), "title": m.get("title"), "lang": m.get("lang"),
            "source_file": m.get("src"), "official_url": m.get("official_url"), "url_from": m.get("url_from"),
            "git": {k: g.get(k) for k in ("repo", "commit", "path")} if g else None,
            "versions": m.get("vers") or [], "nodes": m.get("nodes"), "tree_kind": tk,
            "index_act_id": act_id, "version_relation": version_relation(m, unit, act_id, cache[unit]), "match_method": method, "match_note": note, "status": status,
        })
        if unit == "ee" and act_id:
            ev = version_evidence(m, index_version_ids(unit, act_id, cache[unit]))
            out[-1].update({("version_relation_v3" if k == "version_relation" else k): v for k, v in ev.items()})
    return out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("meta"); ap.add_argument("index_root"); ap.add_argument("out")
    ap.add_argument("--units", default="")
    ap.add_argument("--ast-root", default=None)
    a = ap.parse_args(argv)
    rows = build(a.meta, a.index_root, set(filter(None, a.units.split(","))) or None, a.ast_root)
    tmp = a.out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    os.replace(tmp, a.out)
    c = collections.Counter(r["status"] for r in rows)
    print(len(rows), dict(c))


if __name__ == "__main__":
    main(sys.argv[1:])
