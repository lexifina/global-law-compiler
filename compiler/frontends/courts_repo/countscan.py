"""Direct scan of every eligible source file for a stated provision count (B1.4 evidence over the full draw).

Used by b1.py's `countscan` step: every eligible blob at the pinned commit is read (not only the sample) and
classified:
  declared      the front matter has a key naming a count, or a body line states the number of the
                decision's own parts (pattern list SELF below);
  proven_none   no count key in the front matter and no line matching any pattern of SELF or LOOSE;
  unknown       a LOOSE pattern matches (a number next to a count word) but no SELF pattern: listed with the
                line so a reader can classify it.
The patterns are deliberately wide; LOOSE hits are never counted as "none"."""
import hashlib, json, re, unicodedata

KEY_WORDS = ("count", "total", "number_of", "num_", "provisions", "paragraphs", "articles", "عدد", "条数", "段数", "总数")
_AR_STRIP = re.compile("[\u0640\u064b-\u065f\u0670\u200e\u200f\u202a-\u202e\u2066-\u2069]")


def norm(s):
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\s+", " ", _AR_STRIP.sub("", s)).strip()


# a decision stating how many numbered parts it has (paragraphs, articles, points, pages of reasons)
SELF = [re.compile(p, re.I) for p in (
    r"本(?:判决|裁定|决定|调解|通知|案例)书?\s*(?:共|计|合计)\s*[一二三四五六七八九十百千零〇\d]+\s*[条段项页]",
    r"عدد (?:ال)?(?:مواد|فقرات|بنود|صفحات) (?:هذا |هذه )?(?:الحكم|القرار|الحكم الماثل)",
    r"(?:الحكم|القرار) (?:من|في) \d+ (?:صفحة|صفحات|فقرة|فقرات|مادة|مواد|بند|بنود)",
    r"(?:this|the present) (?:judgment|decision|ruling) (?:has|contains|consists of) \d+ (?:paragraphs|pages)",
    r"number of (?:paragraphs|pages) (?:of|in) (?:this|the) (?:judgment|decision)",
)]
# any number next to a count word: wider, never read as "none"
LOOSE = [re.compile(p, re.I) for p in (
    r"(?:共|合计|总计)\s*[一二三四五六七八九十百千零〇\d]+\s*[条段项页]",
    r"عدد (?:ال)?(?:مواد|فقرات|بنود|صفحات)",
    r"(?:يتكون|يتألف|تتكون|تتألف) .{0,30}(?:من) \d+",
    r"\b(?:total|number) of (?:paragraphs|articles|provisions|pages)\b",
    r"\bconsists of \d+ (?:paragraphs|articles|pages)\b",
)]


def fm_keys(src):
    lines = src.splitlines()
    keys = []
    if lines and lines[0].strip() == "---":
        for ln in lines[1:]:
            if ln.strip() == "---":
                break
            k, sep, _ = ln.partition(":")
            if sep and not ln.startswith((" ", "\t", "-")):
                keys.append(k.strip())
    return keys


def classify(data):
    src = data.decode("utf-8", "replace")
    keys = fm_keys(src)
    ck = [k for k in keys if any(w in k.lower() for w in KEY_WORDS)]
    self_hits, loose_hits = [], []
    for n, ln in enumerate(src.splitlines(), 1):
        t = norm(ln)
        if any(p.search(t) for p in SELF):
            self_hits.append((n, t[:160]))
        elif any(p.search(t) for p in LOOSE):
            loose_hits.append((n, t[:160]))
    cls = "declared" if (ck or self_hits) else ("unknown" if loose_hits else "proven_none")
    return dict(cls=cls, keys=keys, count_keys=ck, self=self_hits[:5], loose=loose_hits[:5])


def scan(items, classifier=classify):
    """items: iterable of (decision_id, bytes). Returns the summary dict (stated_scan.json)."""
    tot = dict(declared=0, proven_none=0, unknown=0)
    keyset, ex, unk = {}, [], []
    h = hashlib.sha256()
    n = 0
    for did, data in items:
        n += 1
        r = classifier(data)
        tot[r["cls"]] += 1
        for k in r["keys"]:
            keyset[k] = keyset.get(k, 0) + 1
        h.update(("%s\t%s\n" % (did, r["cls"])).encode())
        if r["cls"] == "declared":
            ex.append(dict(id=did, count_keys=r["count_keys"], lines=r["self"]))
        elif r["cls"] == "unknown":
            unk.append(dict(id=did, sha256=hashlib.sha256(data).hexdigest(), lines=r["loose"]))
    return dict(scanned=n, applicable=tot["declared"], matched=None if tot["declared"] else 0,
                declared=tot["declared"], proven_no_declaration=tot["proven_none"], unknown=tot["unknown"],
                front_matter_keys=dict(sorted(keyset.items())), declared_ids=ex, unknown_ids=unk,
                classes_sha256=h.hexdigest(),
                method=("every eligible blob at the pinned commit read in full; front matter keys containing any of %s; "
                        "body lines (tatweel, harakat and bidi marks removed, spaces collapsed) against SELF and LOOSE "
                        "patterns of courts_repo/countscan.py" % (list(KEY_WORDS),)))
