"""Mechanical checks on held court decisions (part jud), one court per call.
kinds: duplicateDesignation (numbering: decision id / official identifier twice in a court),
dateImpossible, dateMismatch (record: date unreadable, in the future, before 1600, publication before decision,
ECLI year or case-number year against the decision date), emptyBody, truncatedBody (record),
refToInactive, refToNotYet (reference: a held act or EU act cited that was repealed long before the decision's date,
or that was made after it). A cite that resolves to nothing is a coverage gap, never a fault."""
import csv, hashlib, json, os, re, sys, collections, datetime
csv.field_size_limit(10**9)
sys.path.insert(0, os.environ.get("PYTHONPATH","/data/lint/engine").split(":")[0])
B = os.environ.get("JUD_CORPORA", "/data/lint/jud/corpora")
D = os.environ.get("JUD_DATA", "/data/lint/work/mech/wlmech-jud-2/data")
TODAY = os.environ.get("JUD_AS_OF", "2026-12-16")
VER = "jud-0.16"
INACTIVE = os.environ.get("JUD_INACTIVE", "0") == "1"
FAMILY = {"duplicateDesignation": "numbering", "dateImpossible": "record", "dateMismatch": "record",
          "emptyBody": "record", "truncatedBody": "record", "refToInactive": "reference", "refToNotYet": "reference", "refToMissing": "reference"}
OID = ("official_identifier", "ECLI or other official identifier", "official_id", "ECLI", "ecli")
DT = re.compile(r"^(\d{4})-(\d{2})-(\d{2})")
ECLI = re.compile(r"^ECLI:[A-Z]{2}:[A-Z0-9.]+:(\d{4}):", re.I)
CASEY = re.compile(r"(?<![^\W\d_])[/-]((?:19|20)\d\d)\s*$")  # 0.16: a 4-digit serial after a letter prefix (2ra-2037) is not a year
DATE_WORDS = re.compile(r"\b(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|se?tiembre|octubre|noviembre|diciembre|janeiro|fevereiro|mar\u00e7o|maio|junho|julho|setembro|outubro|novembro|dezembro|gener|febrer|mar\u00e7|maig|juny|juliol|setembre|novembre|desembre)\s+(?:de|del|d\x27)\s+(?:mil|dos mil|dois mil)\b(?:\s+[^\W\d_]+){0,6}\s*$", re.I)  # 0.16: place-and-date line with the year in words
TAG = re.compile(r"<[^>]{0,400}>")
REPEAL_GAP_DAYS = int(os.environ.get("JUD_REPEAL_GAP", "1095"))

def sha16(*p): return hashlib.sha1("\x1f".join(str(x) for x in p).encode()).hexdigest()[:16]

def pdate(s):
    m = DT.match(s or "")
    if not m: return None
    try: return datetime.date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError: return False

def body_path(cdir, row, sets):
    for k in ("text_file", "file"):
        v = row.get(k)
        if v and not v.lower().endswith(".pdf") and os.path.isfile(os.path.join(cdir, v)): return v
    d = row["decision_id"]
    for sub in ("text", "texts", ""):
        for ext in (".txt", ".md", ".xml", ".html"):
            if d + ext in sets.get(sub, ()): return os.path.join(sub, d + ext)
    return None

def read_body(p):
    raw = open(p, "rb").read()
    t = raw.decode("utf-8", "replace")
    return raw, t

COURTS = {}
def courts():
    if not COURTS:
        for r in csv.DictReader(open(f"{D}/courts.csv", newline="", encoding="utf-8")):
            COURTS[r["court_id"]] = r
    return COURTS

def mk(kind, court, row, words, why, ev, det, ctx, file=None, line=None, target=None, sub=""):
    pid = f"{court}/{row.get('decision_id')}" + (f"#{sub}" if sub else "")
    words = (words or "").strip()[:300]
    return {"id": sha16(kind, pid, words), "family": FAMILY[kind], "kind": kind, "basis": "mechanical",
            "citation": ctx["cite"](row), "official_url": row.get("official_url") or row.get("source_url") or None,
            "words": words, "target_citation": target, "explanation": why,
            "evidence": json.dumps(ev, ensure_ascii=False, default=str), "detector": det, "detector_version": VER,
            "lean_decl": None, "as_of": TODAY, "corpus_commit": ctx["commit"], "second_route": None,
            "state": "candidate", "prov_id": pid, "act_id": f"{court}/{row.get('decision_id')}",
            "file": file, "line_start": line, "cc": ctx["cc"], "part": "jud"}

def oid(row):
    for k in OID:
        v = (row.get(k) or "").strip()
        if v: return v
    return ""

def case_year_field(rows):
    """True when the trailing number of the case numbers behaves as a year in this court:
    at least 200 rows match and 98% of them lie within 15 years before the decision date."""
    n = ok = 0
    for r in rows:
        mc = CASEY.search((r.get("case_number") or "").strip()); dt = pdate(r.get("date") or "")
        if not mc or not dt: continue
        n += 1; ok += (dt.year - 15 <= int(mc[1]) <= dt.year)
    return n >= 200 and ok >= 0.98 * n

def check_records(court, rows, ctx, out, st):
    ctx["case_year_ok"] = case_year_field(rows); st["case_year_field"] = int(ctx["case_year_ok"])
    seen, seen_o = {}, {}
    today = datetime.date.fromisoformat(TODAY)
    for i, row in enumerate(rows):
        ln = row["_line"]; f = f"{court}/decisions.csv"
        d = row.get("decision_id") or ""
        if d in seen:
            out.append(mk("duplicateDesignation", court, row, d, f"decision identifier {d} is held twice in this court (csv lines {seen[d]} and {ln})",
                          {"first_line": seen[d], "second_line": ln, "field": "decision_id"}, "jud-ids", ctx, f, ln, sub=f"dup{ln}"))
        else: seen[d] = ln
        o = oid(row)
        if ECLI.match(o):
            if o in seen_o and seen_o[o][1] != d:
                out.append(mk("duplicateDesignation", court, row, o, f"official identifier {o} is given to two different decisions ({seen_o[o][1]} and {d})",
                              {"first_line": seen_o[o][0], "second_line": ln, "field": "official_identifier", "other": seen_o[o][1]}, "jud-ids", ctx, f, ln, sub="oid"))
            else: seen_o.setdefault(o, (ln, d))
        ds = (row.get("date") or "").strip()
        dt = pdate(ds)
        row["_date"] = dt or None
        if not ds: st["no_date"] += 1; continue
        if dt is False:
            out.append(mk("dateImpossible", court, row, ds, f"decision date {ds} is not a calendar date", {"date": ds}, "jud-dates", ctx, f, ln, sub="date"))
            continue
        if dt is None: st["date_unparsed"] += 1; continue
        if dt > today:
            out.append(mk("dateImpossible", court, row, ds, f"decision date {ds} is after today ({TODAY})", {"date": ds}, "jud-dates", ctx, f, ln, sub="date"))
        elif dt.year < 1600:
            out.append(mk("dateImpossible", court, row, ds, f"decision date {ds} is before 1600", {"date": ds}, "jud-dates", ctx, f, ln, sub="date"))
        pub = pdate(row.get("publication_date") or "")
        if pub and dt and pub < dt:
            out.append(mk("dateMismatch", court, row, f"{ds} / {row.get('publication_date')}", f"publication date {row.get('publication_date')} is before the decision date {ds}",
                          {"date": ds, "publication_date": row.get("publication_date")}, "jud-dates", ctx, f, ln, sub="pub"))
        m = ECLI.match(o)
        if m and re.search(r"\b(REC|RECT)\b", row.get("case_number") or ""): st["ecli_skip_rectification"] += 1; m = None
        if m and dt and int(m[1]) < dt.year:
            out.append(mk("dateMismatch", court, row, f"{o} / {ds}", f"official identifier {o} carries the year {m[1]}, before the decision date {ds}",
                          {"date": ds, "ecli": o, "ecli_year": m[1]}, "jud-dates", ctx, f, ln, sub="ecli"))
        if m and dt and int(m[1]) > dt.year: st["ecli_year_later"] += 1
        cn = (row.get("case_number") or "").strip()
        mc = CASEY.search(cn)
        if mc and dt and ctx.get("case_year_ok") and (int(mc[1]) > dt.year + 1 or (int(mc[1]) == dt.year + 1 and dt.month <= 10)):
            out.append(mk("dateMismatch", court, row, f"{cn} / {ds}", f"case number {cn} carries the year {mc[1]}, after the decision date {ds}",
                          {"date": ds, "case_number": cn, "case_year": mc[1]}, "jud-dates", ctx, f, ln, sub="case"))

END_OK = re.compile(r"[.!?:;)\]»”\"'’\u3002\uff09\u0964\u06d4]\s*$")
FUNC = ("de da do das dos e em no na o a os as para por com que ao " "der die das den dem des und oder mit von zu im in auf für bei nach aus dass " "le la les un une des du et ou à au aux en dans pour par sur que qui " "el los las y del al con por para un una " "the a an and or of to in on for with by from that " "il lo gli di e o per con su che " "het een en van op voor met aan te " "och att av på för med till " "ja tai sekä että " "és a az hogy " "i w na z do że oraz " "a v na s z do že " "и в на с за по от до че или " "и в на с за по от до что или")
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")
ENDDATE = re.compile(r"(\d{1,4}|\u65e5|\u5e74)\s*$")
FUNC_END = re.compile(r"\b(?:" + "|".join(sorted(set(FUNC.split()), key=len, reverse=True)) + r")\s*$", re.I)
SIGN = re.compile(r"(^\s*Ciente\s*:|(?:^|\t|\s)w\.g\.\s|\bJs\s+\d+/\d+\s+jug\s*$|Gerichtsschreiber|Gerichtsschreiberin|greffi[eè]re?|cancelliere|Registrar|Clerk|Secretar[yi]o?|Escriv[aã]o|Kanzler|Pr[äa]sident(in)?\b|Richter(in)?\b)", re.I)
PRODUCER = re.compile(r"(created (with|by)|generated (with|by)|trial version|pdffactory|converted (with|by)|autenticarDocumento|\bpowered by\b)", re.I)
URLEND = re.compile(r"(https?://|www\.)\S+\s*$", re.I)
CLOSING = re.compile(r"^\s*(Dada|Dado|Fait|Done|Given|Hecho|Feito|Gegeben)\s+(en|em|\u00e0|a|at|in|zu)\s+\S", re.I)
ABBR_END = re.compile(r"(?:^|[\s(,;])(?:[^\W\d_]{1,3}\.)+[^\W\d_]{1,3}\s*$")
ROMAN_END = re.compile(r"\b(?:vol|amend|art|cap|tit|lib|t)\.\s?[IVXL]{1,4}\s*$", re.I)
STRAY_END = re.compile(r"[^\W\d_]{2,}[.!?][^\W\d_]\s*$")
FOOT = re.compile(r"(P\s?a\s?g\s?e|\bpage|\bseite|\bp\u00e1gina|\bstr\.|\bstrana|\d)\s*$", re.I)
WORD = re.compile(r"[^\W\d_]{2,}")
def fragment(last, ctx):
    """last word of the text when it occurs at most twice in this court's sampled decisions and starts a word used 20+ times"""
    v = ctx.get("vocab")
    if not v: return None
    m = re.search(r"([^\W\d_]{2,})\s*$", last)
    if not m: return None
    w = m[1].lower()
    if v.get(w, 0) > 2: return None
    return m[1] if w in ctx.get("prefixes", ()) else None
TRUNC_END = re.compile(r"(?:,|\b(?:" + "|".join(sorted(set(FUNC.split()), key=len, reverse=True)) + r"))\s*$", re.I)
def body_text(raw, path):
    t = raw.decode("utf-8", "replace")
    if path.endswith((".xml", ".html")): t = TAG.sub(" ", t)
    return t

def check_body(court, row, path, raw, t, ctx, out, st):
    ln = 1; f = f"{court}/{path}"
    core = re.sub(r"\s+", "", t)
    cjk = len(CJK.findall(core)) > len(core) // 2
    if len(raw) == 0 or len(core) < 20 or (len(core) < 80 and not cjk and not END_OK.search(t.rstrip()) and not ENDDATE.search(t.rstrip())):
        out.append(mk("emptyBody", court, row, t.strip()[:120], f"the decision text holds {len(core)} characters besides spaces",
                      {"bytes": len(raw), "chars": len(core)}, "jud-body", ctx, f, ln, sub="body"))
        return
    want = (row.get("text_sha256") or "").strip().lower()
    if want and len(want) == 64 and hashlib.sha256(raw).hexdigest() != want:
        st["text_sha_mismatch"] += 1
    lines = [x for x in t.rstrip().split("\n") if x.strip()]
    while lines and PRODUCER.search(lines[-1]):
        cont = lines.pop().lstrip()[:1].islower(); st["trunc_drop_producer_line"] += 1
        # a producer line that starts in lower case continues the line before it: drop that line too
        if cont and lines and not END_OK.search(lines[-1].rstrip()): lines.pop(); st["trunc_drop_producer_cont"] += 1
    if lines and URLEND.search(lines[-1]): st["trunc_skip_url"] += 1; return
    last = lines[-1].strip() if lines else ""
    frag = fragment(last, ctx) if (len(last) >= 40 and len(core) > 400 and not END_OK.search(last)) else None
    if "\u2026" in last[-20:] or "..." in last[-20:]: st["trunc_skip_ellipsis"] += 1; return
    if FOOT.search(last): st["trunc_skip_footer"] += 1; return
    if DATE_WORDS.search(last): st["trunc_skip_date_words"] += 1; return
    if SIGN.search(last): st["trunc_skip_signature"] += 1; return
    if CLOSING.search(last): st["trunc_skip_closing"] += 1; return
    if ROMAN_END.search(last) or ABBR_END.search(last): st["trunc_skip_abbrev"] += 1; return
    if STRAY_END.search(last): st["trunc_skip_stray_letter"] += 1; return
    if len(last) >= 40 and len(core) > 400 and not END_OK.search(last) and (FUNC_END.search(last) or frag):
        if frag: st["trunc_fragment"] += 1
        out.append(mk("truncatedBody", court, row, last[-160:], "the decision text ends inside a sentence: its last line runs to the end of the file with no closing punctuation"
                      + (f", and its last word '{frag}' is the start of a longer word used in this court's decisions" if frag else ", after a function word"),
                      {"bytes": len(raw), "last_line_chars": len(last), "fragment": frag or None}, "jud-body", ctx, f, len(t.rstrip().split("\n")), sub="trunc"))

ACTS = {}
def lookup(cc):
    if cc in ACTS: return ACTS[cc]
    sys.path.insert(0, "/data/lint/engine")
    import pyarrow.parquet as pq
    from lawlint.detectors.citations import ActLookup
    p = f"{D}/index/{cc}/acts.parquet"
    if not os.path.exists(p): ACTS[cc] = None; return None
    acts = {r["act_id"]: r for r in pq.read_table(p).to_pylist()}
    if cc == "se":  # index rows are sections (number = section): the act is the SFS year/number prefix of act_id
        sec = acts; acts = {}
        for a in sec.values():
            m = re.match(r"^(\d{4})/0*(\d+)(?:[-/]|$)", a["act_id"])
            if not m: continue
            k = m.group(1) + "/" + m.group(2)
            acts.setdefault(k, {"act_id": k, "number": m.group(1) + ":" + m.group(2), "year": int(m.group(1)), "kind": None,
                                "title": None, "status": "unknown", "status_source": "corpus", "in_force_to": None})
        ACTS[cc] = (acts, ActLookup(acts)); return ACTS[cc]  # section-level status rows are not lifted to the act
    if cc == "hu":  # index rows carry no number: take the Roman numeral from the act_id slug (YYYY-evi-N-torveny)
        for a in acts.values():
            m = re.search(r"/(\d{4})-evi-([ivxlcdm]+)-torveny$", a["act_id"])
            if a.get("number") is None and m and str(a.get("year")) == m.group(1): a["number"] = m.group(2).upper()
    sp = f"{D}/index/{cc}/status.parquet"
    if os.path.exists(sp):
        for r in pq.read_table(sp).to_pylist():
            a = acts.get(r.get("act_id"))
            if a is not None and (r.get("confidence") or 0) >= 0.9 and r.get("status"):
                a["status"] = r["status"]; a["status_source"] = "official"
                if r.get("in_force_to"): a["in_force_to"] = r["in_force_to"]
    ACTS[cc] = (acts, ActLookup(acts)); return ACTS[cc]

PACKS = {}
def pack(lang):
    if lang not in PACKS:
        sys.path.insert(0, "/data/lint/engine")
        from lawlint.grammars.loader import load
        try: PACKS[lang] = load(lang)
        except Exception: PACKS[lang] = None
    return PACKS[lang]

EU_LANGS = None
def eu_find(t, lang):
    global EU_LANGS
    from lawlint.ref import eu_cite
    eu_cite.REF = f"{D}/ref/eu"
    if EU_LANGS is None: EU_LANGS = set(eu_cite.forms()["languages"])
    if lang not in EU_LANGS: return []
    try: return eu_cite.find(t, lang)
    except Exception: return []

_COV = {}
def reg_cov(A, yy, L):
    """share of numbers 1..max held in the EU register for year yy and sector-3 type L, and that max"""
    k = (yy, L)
    if k not in _COV:
        ns = [int(x[6:]) for x in A if len(x) == 10 and x[:5] == "3" + yy and x[5] == L and x[6:].isdigit()]
        mx = max(ns) if ns else 0
        _COV[k] = (len(set(ns)) / mx if mx else 0.0, mx)
    return _COV[k]

def lineno(t, pos): return t.count("\n", 0, pos) + 1
def snip(t, a, b): return re.sub(r"\s+", " ", t[max(0, a - 60):b + 40]).strip()

REPEAL_CTX = re.compile(r"(отмян|отмен|aufheb|aufgehob|abrog|repeal|zrušen|zrušuj|intrekk|ingetrokk|derog|uchyl|kumot|upphäv|ophæv|kehtetu|ersetz|replac|remplac|vervang|nahraz|ex-|bývalé|former|ancien|vormalig|früher)", re.I)
NOTE_CTX = re.compile(r"(сноска|в редакции|вводится в действие|введен[аоы]? в действие|внесены изменени|с изменениями|дополнен[аоы]? |исключен[аоы]? |изложен[аоы]? в|отменен|утратил[аио]? силу|виносок|в редакції|зі змінами|втратив|as amended|amended by|inserted by|substituted by|repealed by|in der fassung|eingef[uü]gt|ge[aä]ndert|modifi[ée]|modificat|sostituit|abrogat|introdotto|zuletzt)", re.I)
EECTAG = re.compile(r"/(?:EGK|EEC|CEE|EWG|EHS|EOK|EEG|EØF|ETY|ΕΟΚ|ЕИО|EHK|EMK)\b")  # EEC-tagged acts are all from 1993 or earlier: n/yy/EEC is number first
CONSOL = re.compile(r"(Сноска\.|Виноска\.|в редакции [^.]{0,80}от \d|в редакції [^.]{0,80}від \d|as amended by|in der Fassung)")
def check_refs(court, row, path, t, ctx, out, st):
    dt = row.get("_date")
    if not dt: return
    lang = (row.get("language") or ctx["lang"] or "").split(";")[0].split(",")[0].strip().lower()[:5]
    if lang in ("und", "") and court.startswith(("ba-", "me-")): lang = "bs"  # untagged Bosnian-court texts: read with the bs pack (same written standard)
    f = f"{court}/{path}"; t = t[:400000]
    hits = {}; miss = {}
    lk = lookup(ctx["cc"]) if ctx["cc"] else None
    pk = pack(lang) if (lk and lang) else None
    if pk is not None:
        try: cits = list(pk.citations(t))
        except Exception: cits = []; st["cite_errors"] += 1
        for c in cits:
            if not (c.act_number and c.act_year): st["cite_national_no_number"] += 1; continue
            st["cites_national"] += 1
            r, ids = lk[1].find(c)
            if r != "hit": st["cite_" + r] += 1; continue
            st["cite_hit"] += 1
            a = lk[0][ids[0]]
            hits.setdefault(("n", ids[0]), (c.raw, c.start, c.end, a, c.act_year))
    for m in eu_find(t, lang):
        y4 = re.findall(r"(?:19|20)\d\d", m["raw"])
        if not m.get("found"):
            st["cites_eu_unresolved"] += 1
            c = str(m.get("celex") or "")
            if (m.get("form") in ("act", "hu") and m.get("kind") in ("regulation", "directive", "decision") and len(c) == 10
                    and c[1:5] in y4 and 1958 <= int(c[1:5]) <= dt.year and not m.get("order_swapped")):
                miss.setdefault(c, m)
            continue
        if not str(m["celex"]).startswith("3"): st["cites_eu_nonlegis"] += 1; continue
        if not y4: st["cites_eu_no_4digit_year"] += 1
        if y4 and m["celex"][1:5] not in y4: st["cites_eu_year_disagrees"] += 1; continue
        st["cites_eu_hit"] += 1
        a = {"act_id": "eu/" + m["celex"], "title": m.get("celex"), "status": m.get("status"), "status_source": "official",
             "in_force_to": m.get("in_force_to"), "year": m["celex"][1:5]}
        hits.setdefault(("e", m["celex"]), (m["raw"], m["start"], m["end"], a, m["celex"][1:5]))
    for (src, aid), (raw, a0, a1, a, ay) in hits.items():
        tgt = f"{a.get('title') or aid} ({aid})"
        ev = {"cite": raw, "target_act": aid, "act_status": a.get("status"), "act_in_force_to": str(a.get("in_force_to") or ""),
              "decision_date": dt.isoformat(), "source": "eu" if src == "e" else "national"}
        y = str(ay or a.get("year") or "")[:4]
        if src == "n" and y not in raw: st["cite_year_not_in_text"] += 1; continue
        if y.isdigit() and int(y) > dt.year and (src == "n" or y in raw):
            if src == "e" and int(y) > 1993 and EECTAG.search(raw): st["skip_notyet_eec_tag_number_first"] += 1; continue
            if NOTE_CTX.search(t[max(0, a0 - 250):a1 + 150]): st["skip_notyet_amendment_note"] += 1; continue
            if CONSOL.search(t): st["skip_notyet_consolidated_text"] += 1; continue
            out.append(mk("refToNotYet", court, row, snip(t, a0, a1), f"the decision dated {dt} cites {raw.strip()}, an act of {y}",
                          ev, "jud-refs", ctx, f, lineno(t, a0), target=tgt, sub=f"ny:{aid}"))
            continue
        if not INACTIVE: continue
        to = str(a.get("in_force_to") or "")[:10]
        if REPEAL_CTX.search(t[max(0, a0 - 90):a0]): st["skip_repeal_context"] += 1; continue
        if a.get("status") in ("repealed", "expired") and a.get("status_source") == "official" and pdate(to):
            ay4 = str(ay or "")[:4]
            if ay4.isdigit() and pdate(to).year <= int(ay4): st["skip_end_same_year_as_act"] += 1; continue
            gap = (dt - pdate(to)).days
            if gap > REPEAL_GAP_DAYS:
                ev["days_after_end"] = gap
                out.append(mk("refToInactive", court, row, snip(t, a0, a1),
                              f"the decision dated {dt} cites {raw.strip()}, which is {a.get('status')} since {to}",
                              ev, "jud-refs", ctx, f, lineno(t, a0), target=tgt, sub=f"in:{aid}"))

    if miss:
        from lawlint.ref import eu_cite as _ec
        _A = _ec.acts()
    for c, m in miss.items():
        a0, a1 = m["start"], m["end"]
        yy, nn = c[1:5], c[6:]
        alt = [x for L in "RLDF" for x in (f"3{yy}{L}{nn}",) if x in _A]
        if alt: st["skip_missing_other_kind"] += 1; continue
        if c[5] == "D": st["skip_missing_decision_register_gap"] += 1; continue
        _cov, _mx = reg_cov(_A, yy, c[5])
        if _cov < 0.95 and int(nn) <= _mx: st["skip_missing_register_year_incomplete"] += 1; continue
        if REPEAL_CTX.search(t[max(0, a0 - 90):a0]): st["skip_missing_repeal_context"] += 1; continue
        st["eu_missing"] += 1
        kindw = {"R": "regulation", "L": "directive", "D": "decision"}[c[5]]
        ev = {"cite": m["raw"], "celex_read": c, "decision_date": dt.isoformat(), "source": "eu",
              "register": "ref/eu/acts.parquet (EU register, CELEX sector 3, all years)", "checked": [f"3{yy}{L}{nn}" for L in "RLDF"]}
        out.append(mk("refToMissing", court, row, snip(t, a0, a1),
                      f"the decision cites {m['raw'].strip()}; the EU register holds no regulation, directive, decision or framework decision numbered {c[1:5]}/{int(c[6:])} (CELEX {c} and its R, L, D, F variants), nor under the reversed number",
                      ev, "jud-refs", ctx, f, lineno(t, a0), target=f"EU {kindw} {c[1:5]}/{int(c[6:])} ({c})", sub=f"mi:{c}"))

EUCC = set("at be bg cy cz de dk ee es fi fr gr hr hu ie it lt lu lv mt nl pl pt ro se si sk".split())
NATREF = {"cz", "nl", "fr", "ee"} | set(x for x in os.environ.get("JUD_NATREF", "").split(",") if x)
def corpus_commit(cdir):
    p = os.path.join(cdir, "decisions.csv")
    return "sha256:" + hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

def run(court, outroot):
    cdir = os.path.join(B, court)
    st = collections.Counter(); out = []
    meta = courts().get(court, {})
    p = os.path.join(cdir, "decisions.csv")
    if not os.path.exists(p): return {"court": court, "error": "no decisions.csv"}
    rows = []
    with open(p, newline="", encoding="utf-8", errors="replace") as fh:
        for i, r in enumerate(csv.DictReader(fh)):
            r = {(k or "").strip(): (v or "") for k, v in r.items()}
            r["_line"] = i + 2; rows.append(r)
    pre = court.split("-")[0]
    cc = pre if len(pre) == 2 else None
    langs = collections.Counter((r.get("language") or "").split(";")[0].split(",")[0].strip().lower()[:5] for r in rows[:2000])
    name = meta.get("name_en") or meta.get("name") or court
    ctx = {"cc": cc if cc in NATREF else None, "eu": (cc in EUCC) or pre == "eu", "lang": (langs.most_common(1) or [("", 0)])[0][0],
           "commit": corpus_commit(cdir),
           "cite": lambda r: f"{name}, {(r.get('case_number') or oid(r) or r.get('decision_id')).strip()}, {r.get('date') or 'undated'}"}
    check_records(court, rows, ctx, out, st)
    ctx["vocab"] = vocab(cdir, rows)
    ctx["prefixes"] = {x[:i] for x, n in ctx["vocab"].items() if n >= 20 for i in range(2, len(x) - 1)}
    sets = {}
    for sub in ("text", "texts", ""):
        d = os.path.join(cdir, sub)
        if os.path.isdir(d): sets[sub] = set(os.listdir(d))
    for r in rows:
        bp = body_path(cdir, r, sets)
        if not bp: st["no_body"] += 1; continue
        st["bodies"] += 1
        raw = open(os.path.join(cdir, bp), "rb").read()
        t = body_text(raw, bp)
        n0 = len(out)
        check_body(court, r, bp, raw, t, ctx, out, st)
        if len(out) > n0 and out[-1]["kind"] == "emptyBody": continue
        if ctx["cc"] or ctx["eu"]:
            check_refs_wrap(court, r, bp, t, ctx, out, st)
    od = os.path.join(outroot, court); os.makedirs(od, exist_ok=True)
    seen = set(); res = []
    for f in out:
        if f["id"] in seen: continue
        seen.add(f["id"]); res.append(f)
    with open(od + "/faults.jsonl.tmp", "w", encoding="utf-8") as fh:
        for f in res: fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    os.replace(od + "/faults.jsonl.tmp", od + "/faults.jsonl")
    kinds = collections.Counter(f["kind"] for f in res)
    summ = {"court": court, "as_of": TODAY, "detector_version": VER, "corpus_commit": ctx["commit"],
            "corpus_commit_note": "corpus is not a git tree: sha256 prefix of decisions.csv", "rows": len(rows),
            "lang": ctx["lang"], "national_refs": bool(ctx["cc"]), "eu_refs": ctx["eu"],
            "faults": dict(kinds), "stats": dict(st)}
    json.dump(summ, open(od + "/summary.json", "w"), ensure_ascii=False, indent=1)
    return summ

def vocab(cdir, rows, k=300):
    """word counts over a seeded sample of this court's decision texts (for the truncation fragment test)"""
    sets = {s: set(os.listdir(os.path.join(cdir, s))) for s in ("text", "texts", "") if os.path.isdir(os.path.join(cdir, s))}
    rs = [r for r in rows]; import random as _r; _r.Random(f"20261216:{cdir}").shuffle(rs)
    v = collections.Counter(); n = 0
    for r in rs:
        if n >= k: break
        bp = body_path(cdir, r, sets)
        if not bp: continue
        try: t = body_text(open(os.path.join(cdir, bp), "rb").read()[:300000], bp)
        except OSError: continue
        n += 1; v.update(w.lower() for w in WORD.findall(t))
    return v

def check_refs_wrap(court, r, bp, t, ctx, out, st):
    if not ctx["eu"]:
        # national references only
        global eu_find
        saved = eu_find
        eu_find = lambda t, lang: []
        try: check_refs(court, r, bp, t, ctx, out, st)
        finally: eu_find = saved
    else:
        check_refs(court, r, bp, t, ctx, out, st)

def _one(a):
    court, outroot = a
    try: return run(court, outroot)
    except Exception as e: return {"court": court, "error": repr(e)[:300]}

if __name__ == "__main__":
    import multiprocessing
    outroot = os.environ.get("JUD_OUT", os.path.expanduser("/data/lint/jud/results"))
    cs = sys.argv[1:]
    n = int(os.environ.get("JUD_PROCS", "1"))
    with multiprocessing.Pool(n) as pool:
        for s in pool.imap_unordered(_one, [(c, outroot) for c in cs]):
            print(json.dumps({k: s.get(k) for k in ("court", "rows", "faults", "error")}, ensure_ascii=False), flush=True)
