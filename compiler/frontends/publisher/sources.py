"""Held publisher collections: where each file is, its manifest row, its identity and how its
citations resolve. One reader per collection; every row carries the licence and retrieval details
of the manifest (never inferred)."""
import csv, hashlib, os, re

# a read-only copy elsewhere may be named by GLC_PUB_ROOT_<NAME> (same files, same output)
COLLECTIONS = {
    "united-states-california-law": dict(
        fmt="caml", cc="us-ca", root="/data/lint/sub/corpora/united-states-california-law",
        manifest="data/bulk-state.csv", sep=",", id="official_id", expression="enacted_chaptered",
        stated="bill_sections", url="source", sha="sha256", licence="licence",
        holding="lint server corpus united-states-california-law (data/bulk-state.csv; files bulk-state/)"),
    "united-states-code-law": dict(
        fmt="uslm", cc="us", root="/data/lint/nat2/corpora/united-states-code-law",
        manifest="bulk-metadata.tsv", sep="\t", id="official_id", expression="date",
        stated="provisions", url="source", sha="sha256", licence="licence",
        holding="lint server corpus united-states-code-law (bulk-metadata.tsv; files bulk/)"),
    "germany-federal-legislation-law": dict(
        fmt="gii", cc="de", root="/data/lint/nat2/corpora/germany-federal-legislation-law",
        manifest="bulk-metadata.tsv", sep="\t", id="official_id", expression="date",
        stated="provisions", url="source", sha="sha256", licence="licence",
        holding="lint server corpus germany-federal-legislation-law (bulk-metadata.tsv; files <dir>/text.xml)"),
    # Senate Akoma Ntoso (bills, amendments, sitting reports). The corpus has no manifest of its own: the
    # build store keeps one (one row per (legislature, file name), first path in git order; the same file
    # filed under several Atto folders is one git blob). Pin: the git blob id of corpus commit 3249e7d0.
    "italy-law-senate-akn": dict(
        fmt="akn", cc="it", root="/data/lint/corpora/italy-law",
        manifest_path="/data/lint/ast-store/glc-f-publisher/gen1/inputs/italy-senate-akn.tsv", sep="\t",
        id="official_id", expression=None, stated=None, url=None, sha="git_blob", hash="git_blob",
        licence=None, commit="3249e7d0",
        # the holding's LICENSE (blob 179fbc62) covers the Normattiva data only; no held statement of the
        # Senate's terms, and the Senate licence page refused the request (403, 2026-12-16): not recorded.
        licence_text="not_recorded",
        holding="lint server corpus italy-law at 3249e7d0 (parlamento/lavori-parlamentari/senato/leg-*/**/*.akn.xml)"),
}


# Rights and retrieval basis per collection (FLAG-70129). observed_on: when the held copy was last
# observed (manifest file time, or the commit time of a git holding), UTC. No manifest records the fetch
# time of each file, so retrieved_at stays None and retrieval_basis says what the row is pinned to.
RIGHTS = {
    "united-states-california-law": dict(
        rights="open",
        rights_basis="Cal. Gov. Code \u00a7 10248.5 (public domain; held copy code/gov/10248.5.md, "
                     "git blob d2035f2d383e4833c101d5ecba2fc9853065122c)",
        terms_clause="\"the information that the Legislative Counsel makes available to the public pursuant "
                     "to Section 10248 is within the public domain and the State of California retains no "
                     "copyright or other proprietary interest in that information.\" (\u00a7 10248.5)",
        observed_on="2026-12-14T17:07:17Z",
        licence_file={"path": "LICENSE.md", "git_blob": "367511b61b0a792ae691bec43807cfb761c9c936"},
        retrieval_basis="release https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip, read through "
                        "the manifest data/bulk-state.csv (sha256 in the release column); the fetch time of "
                        "each file is not recorded"),
    "united-states-code-law": dict(
        rights="open",
        rights_basis="17 U.S.C. \u00a7 105(a) (works of the United States Government)",
        terms_clause="\"Copyright protection under this title is not available for any work of the United "
                     "States Government\" (17 U.S.C. \u00a7 105(a); govinfo USCODE-2023-title17 \u00a7 105)",
        observed_on="2026-12-14T16:58:10Z", licence_file=None,
        retrieval_basis="OLRC release point xml_uscAll@119-154.zip, read through the manifest "
                        "bulk-metadata.tsv (sha256 in the release column); the fetch time of each file is "
                        "not recorded"),
    "germany-federal-legislation-law": dict(
        rights="open",
        rights_basis="\u00a7 5 Abs. 1 UrhG (amtliche Werke)",
        terms_clause="\"Gesetze, Verordnungen, amtliche Erlasse und Bekanntmachungen ... genie\u00dfen keinen "
                     "urheberrechtlichen Schutz.\" (\u00a7 5 Abs. 1 UrhG, gesetze-im-internet.de/urhg/__5.html)",
        observed_on="2026-12-14T16:29:08Z", licence_file=None,
        retrieval_basis="gesetze-im-internet.de bulk files, read through the manifest bulk-metadata.tsv "
                        "(sha256 in the release column); the fetch time of each file is not recorded"),
    "italy-law-senate-akn": dict(
        rights="unknown",
        rights_basis="not_recorded: no held statement of the Senate's terms for these files",
        terms_clause="not_recorded: the holding's LICENSE (git blob 179fbc62a707b593e55168086907d44d90c03da4) "
                     "covers the Normattiva data only; dati.senato.it/sito/licenza refused the request (403, "
                     "2026-12-16)",
        observed_on="2026-12-10T16:51:59Z", licence_file=None,
        retrieval_basis="holding commit 3249e7d0724afd05d29c97e5b39654334b5facdf (corpus italy-law), files "
                        "listed by the build-store manifest italy-senate-akn.tsv (sha256 in the release "
                        "column); the fetch time of each file is not recorded"),
}
for _n, _r in RIGHTS.items():
    COLLECTIONS[_n].update(_r)
RIGHTS_FIELDS = ("rights", "rights_basis", "terms_clause", "observed_on", "licence_file", "retrieval_basis")


def root_of(name):
    return os.environ.get("GLC_PUB_ROOT_" + re.sub(r"\W", "_", name).upper(), COLLECTIONS[name]["root"])


def work_of(name, oid):
    c = COLLECTIONS[name]
    return "w:%s/%s" % (c["cc"], oid.strip("/"))


def manifest_file(name):
    c = COLLECTIONS[name]
    if c.get("manifest_path"):
        return os.environ.get("GLC_PUB_MANIFEST_" + re.sub(r"\W", "_", name).upper(), c["manifest_path"])
    return os.path.join(root_of(name), c["manifest"])


def manifest(name):
    """-> list of rows in manifest order (the shard order)."""
    c = COLLECTIONS[name]
    with open(manifest_file(name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=c["sep"]))


_MSHA = {}


def manifest_sha(name):
    """sha256 of the manifest file: the release a non-git holding was read at."""
    f = manifest_file(name)
    if f not in _MSHA:
        with open(f, "rb") as fh:
            _MSHA[f] = hashlib.sha256(fh.read()).hexdigest()
    return _MSHA[f]


def path_of(name, row):
    return os.path.join(root_of(name), row["path"])


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def file_hash(name, data):
    """The collection's pin of a file: sha256 hex, or the git blob id for a git-held corpus."""
    if COLLECTIONS[name].get("hash") == "git_blob":
        return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return hashlib.sha256(data).hexdigest()


AKN_FRBR = re.compile(rb"<(?:\w+:)?FRBR(Work|Expression)\b.*?</(?:\w+:)?FRBR\1>", re.S)
AKN_ATTR = {"uri": re.compile(rb"<(?:\w+:)?FRBRuri\s+value=\"([^\"]*)\""),
            "date": re.compile(rb"<(?:\w+:)?FRBRdate\s+date=\"([^\"]*)\"")}


def akn_frbr(data):
    """-> {(Work|Expression, uri|date): value} from the first FRBRWork and FRBRExpression of the file."""
    out = {}
    for m in AKN_FRBR.finditer(data[:200000]):
        for k, rx in AKN_ATTR.items():
            v = rx.search(m.group(0))
            if v and (m.group(1).decode(), k) not in out:
                out[(m.group(1).decode(), k)] = v.group(1).decode("utf-8", "replace")
    return out


def record(name, row, held, data=None):
    """The emit() record of one manifest row (data: the file bytes, for formats whose identity is in the file)."""
    c = COLLECTIONS[name]
    oid = row[c["id"]]
    work = work_of(name, oid)
    if c["fmt"] == "akn":
        f = akn_frbr(data or b"")
        uri = f.get(("Work", "uri"), "")
        src = uri if uri.startswith("http") else "git %s@%s:%s" % ("italy-law", c["commit"], row["path"])
        return dict(id=oid, work=work, expression=f.get(("Expression", "date")) or f.get(("Work", "date")) or "",
                    original_url=src, holding=c["holding"], path=row["path"], licence=c["licence_text"],
                    retrieved_at=None, revision=c.get("commit"), release=manifest_sha(name), stated=None, frbr_uri=uri,
                    ref_fn=lambda u, h, w=work: resolve(name, u, h, w), **{k: c[k] for k in RIGHTS_FIELDS})
    return dict(id=oid, work=work, expression=row[c["expression"]], original_url=row[c["url"]],
                holding=c["holding"], path=row["path"], licence=row.get(c["licence"]) or None,
                retrieved_at=None, revision=c.get("commit"), release=manifest_sha(name), stated=_int(row.get(c["stated"])),
                ref_fn=lambda u, h, w=work: resolve(name, u, h, w), **{k: c[k] for k in RIGHTS_FIELDS})


# statutes<year>[x<n>]:CHP<year><session digit><chapter, 4 digits>: x<n> is the n-th extraordinary session
# (the regular session is 0), e.g. urn:caml:statutes1952x1:CHP195210017 = Chapter 17 of the First
# Extraordinary Session of the Statutes of 1952.
CAML_STAT = re.compile(r"urn:caml:statutes(\d{4})(?:x(\d))?:CHP(\d{4})(\d)(\d{4}):caml")
NOADDR = "the publisher's markup gives no address for this citation"


def resolve(name, u, held, own):
    """Citation address -> reference columns. A cited act outside the built trees is a coverage gap
    (not_held), never a fault."""
    fmt = COLLECTIONS[name]["fmt"]
    if not u.strip():
        return dict(resolution="ambiguous", explanation=NOADDR)
    if fmt == "caml":
        m = CAML_STAT.match(u)
        if m and m.group(1) == m.group(3) and (m.group(2) or "0") == m.group(4):
            w = "w:us-ca/CA-%s-%s-CHP-%d" % (m.group(1), m.group(4), int(m.group(5)))
            if w == own:
                return dict(resolution="self", target_instrument=w)
            if w in held:
                return dict(resolution="resolved", target_instrument=w)
            return dict(resolution="not_held", explanation="statutes chapter of a year or session not built here")
        if u.startswith("urn:caml:codes:"):
            return dict(resolution="not_held", explanation="California code section; the codes are not built in this family")
        if u.startswith("urn:caml:measures"):
            return dict(resolution="not_held", explanation="bill (measure) text; bills are not held as trees")
        return dict(resolution="ambiguous", explanation="address form not recognised: " + u[:80])
    if fmt == "uslm":
        if u.startswith("/us/"):
            part = u.split("/")[2] if u.count("/") >= 2 else ""
            what = {"usc": "United States Code section", "pl": "public law", "stat": "Statutes at Large page"}.get(part, "instrument")
            return dict(resolution="not_held", explanation="cited %s is not built as a tree in this family" % what)
        return dict(resolution="ambiguous", explanation="address form not recognised: " + u[:80])
    if fmt == "akn":
        if u.startswith("#"):
            return dict(resolution="self", target_instrument=own)
        if "senato.it" in u or u.startswith("/akn/") or u.startswith("it/"):
            return dict(resolution="not_held", explanation="Senate document or act not built as a tree in this family")
        return dict(resolution="ambiguous", explanation="address form not recognised: " + u[:80])
    return dict(resolution="ambiguous", explanation="address form not recognised: " + u[:80])
