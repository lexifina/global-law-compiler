# detector-id: numbering,reading engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, numbering.py. It needs the rest of the engine to run.
"""Numbering faults (lane L12; ports dup_labels and ... faults.py numbering).

duplicateDesignation  two live units of one act with the same label in one series ('§ 3' twice); two subdivisions of one
                      list with the same designation ('(b)' twice)
designationGap        a list skips a designation ('(2)' then '(4)'; '(vii)' then '(ix)') that is printed nowhere between
                      them; at act level only for as-enacted texts (consolidated texts drop repealed units)
Reserved and repealed units count as present.

Precision first (the 95% gate per kind x language family, measured by reading samples; work/lanes/L12.md):
- a duplicate is reported only inside a regular run ('(b) (c) (c) (d)', 'art 17, 18, 18, 19'): the units before and after
  continue the count, the two are adjacent, their words differ, no heading, quotation or amending instruction lies
  between them, and the second is not a '1'/'a' (a list that starts again)
- a gap is reported only when the skipped designation is printed nowhere in the unit (not inline, not run-in, not as a
  label on a line of its own, not as 'Article 7' anywhere in the act), the list runs on regularly around it, and no
  table, form, repeal note or amending words are near
"""
from __future__ import annotations

import json
import re
from collections import defaultdict

from lawlint.detectors.common import FAMS, _cites_out, fault, parse_structure, unit_groups, unit_text

# letters a text layer misreads for one another: '(c)' printed '(e)', '(l)' as '(i)', '(h)' as '(b)'
OCR_PAIRS = {("c", "e"), ("d", "e"), ("e", "c"), ("l", "i"), ("i", "l"), ("h", "b"), ("b", "h"), ("1", "l"), ("o", "c")}

# kind x language-family switches: a family listed here emits nothing for the kind;
# "act" / "list" name the level when only one level is off
OFF = {
    "duplicateDesignation": {"tfh", "ar", "it", "sea"},
    "designationGap": set(),
}
# act-level duplicates are off everywhere: read samples (be, al, dz) were annexes, language versions, versions in force at
# different dates and unparsed headings merged into the act's own numbering, not two units printed with one number
ACT_DUPS = False
# designationGap is off everywhere: a skipped designation can only be confirmed against the official text
GAPS = False
NO_LETTERS = {"vi": "fjwz", "tr": "qwx", "az": "qwx"}      # alphabets whose list lettering leaves these out

HEADING = re.compile(r"(?i)^\s*(?:\S{1,3}\s+)?#*\s*(?:§+\s*\d|art(?:icle|ikel|ículo|igo|icolo|icol|\.)?|section|sec\.|chapter|part|titre|title|"
                     r"capítulo|capitolo|kapitel|č[lł]\w*\.?|član\w*|чл\w*\.?|член|статья|стаття|madd[əe]\w*|المادة|"
                     r"annex\w*|anexo|allegato|schedule|anhang|anlage|príloha|příloha|прилож\w*)\b")
WRAPPED_PREV = re.compile(r"(?i)(?:\b(?:sub-?sections?|paragraphs?|sections?|articles?|of|des|du|de|del|della|di|da|do|"
                          r"der|în|la|à|al|to|in|under|letters?|letter[ae]|letras?|alíneas?|punt[oi]|points?|items?|písm\.?|bod|odst\.?|"
                          r"točka|tačka|пункт\w*|подпункт\w*)|[(\[/-])\s*$")
END_OK = re.compile(r"(?:[.;:,—–]|\b(?:and|or|et|ou|y|o|e|und|oder|i|и|или|și|sau|a|nebo|lub|albo|ili|oraz|in|ali|"
                    r"ve|veya|və|ή|και|dhe|ose|és|vagy)|[;,]\s*\w{1,6})\s*$", re.I)
COORD = re.compile(r"\d\s*[°º'′\"ʹʺ]")
QUOTE = re.compile(r'[“”„«»"]')
MULTICOL = re.compile(r"\S\s+\(?\d{1,3}[.)°º]\s+\S.*\s\(?\d{1,3}[.)°º]\s")   # 'N. x M. y' on one line: columns
LABELLED = re.compile(r"^\s*(?:[-*>•–—]\s*)?(?:\(?[0-9A-Za-z]{1,4}[.)°º]|\([0-9A-Za-z]{1,4}\)|[IVXLC]{1,5}\s*[-–.]|\d{1,3}\s*[-–—])(?:\s|$)")
CONJ_START = re.compile(r"(?i)^(?:or|and|et|ou|y|o|e|und|oder|și|sau|i|ili|и|или|a|nebo|lub|albo|ve|veya|və)\b")
HEAD_LIKE = re.compile(r"^[^.;,]{0,60}:?\s*$")
FIGURES = re.compile(r"^\s*[\d\s.,%€$£/-]+\s*$")
MIDLABEL = re.compile(r"\S\s+(?:\d{1,3}|[a-z])\)\s+\S")      # '... 50 % 1) engagements': no '(' before the label
VERSION_NOTE = re.compile(r"(?i)\((?:reda[cç][aã]o|inclu[ií]d|revogad|renumerad|acrescid|vide\b|vig[eê]ncia|nova reda|modifi|abrog|"
                          r"ins[eé]r|remplac|amended|inserted|substituted|repealed|deleted|omitted|derogad|añadid|"
                          r"brisan|izmijenjen|ndryshuar|shfuqizuar|aufgehoben|eingefügt|zrušen|vypuštěn|uchylon)"
                          r"|^\W*\w{1,4}[.)]\s*\(?\s*(?:brisan|brisano|revogad|abrog|repealed|deleted|omitted|aufgehoben|zrušen|"
                          r"uchylon|derogad|[.…]{3,})")
RUNIN = re.compile(r"[.;:]\s+(?:\(?\d{1,3}\s?[-.)°º]|\(?[a-z]\)|\*|•|[IVX]{1,4}\.)\s+\S")
TABLE = re.compile(r"\||\t| {3,}|_{3,}|\.{4,}|…{2,}")
_FAM = {}
# an act whose title names a treaty: the texts print the treaty, its annexes and protocols one after another
TREATY_TITLE = re.compile(r"(?i)ratif|\bconvention|agreement|treaty|protocol|convenio|tratado|acuerdo|\baccord\b|конвенц|соглашен|"
                          r"договор|созишнома|шартнома|saziş|konvens|müqavilə|sporazum|ugovor|umow|smlouv|zmluv|verdrag|"
                          r"overeenkomst|tratat|\bacord\b|pakt\b|anlaşma|sözleşme|abkommen|übereinkommen|accordo|trattato")
# a parent designation run in before its first child: '(ג)(1) ...', '(e) (1) ...', 'Art.120. - (1) ...'
PARENT_RUNIN = re.compile(r"^\s*\(\w{1,4}\)\s*\(\w{1,4}\)|(?i:\b(?:art|§)\S*\s*\d+\w*\.?\s*[-–—]\s*\(1\))")
# the text after the label opens with another label ('4. (а) ...', '(b) (I) ...') or is an abbreviation ('121. gr. a.')
INNER_LABEL = re.compile(r"^\(?\w{1,4}\)\s|^\w{1,6}\.(?:\s+\w{1,3}\.)?\s*$|^(?:gr|kafli|kafla|tölul|mgr)\b\.?")
# an item that is an amending instruction ('2. Lid 2 komt te luiden', '5. Article 15 of the basic law, after paragraph 4.')
AMEND_ITEM = re.compile(r"(?i)^(?:lid|artikel|article|art\.|član|člen|neni|paragraph|subsection|section|punt|točka)\s+\d+\w*\b.{0,80}"
                        r"(?:luid|als volgt|as follows|komt te|toegevoegd|ingevoegd|after|before|replaced|substitut|amended|"
                        r"inserted|deleted|repealed|mijenja|dodaje|briše|ndryshohet|shtohet)")
INTRO_NEW = re.compile(r"(?i)(?:luidt|luiden|als volgt|as follows|komt te|following|the following|glasi|ndryshohet|si vijon|"
                       r"substitute|insert|:)\s*$")
CITE_TAIL = re.compile(r"(?i)^(?:of\b|in\b|bendi|kohdan|tölul|of subsection|;|,|\)|$)")



CATCH_TAIL = re.compile(r"\s*(?:S\s?[KkLl(]\S{0,2}\s*[NnLl]\S{0,2}\s*[\w()]{0,8}\s*[A-Z]?|PRES\w*.*|R\s?E\s?P\s?U.*)\s*$")

PAGE_STAMP = re.compile(r"(?:\bS\s?[KkIl1]\(?|\bli?l[ir]\.?1?|\bl{2,3}\.1|:ll\()\s*\S{0,4}\s*[\dOoIl(][\w(,. ]{1,12}?\s*A\b")
HEAD_STAMP = re.compile(r"R\s?E\s?P\s?[uUrR]|PR\s?ES\s?ID|REPUBLI")


DEEP = 6
LABEL_ONLY = re.compile(r"\s*\(?\w{1,4}[.)\]]?\s*")


def _with_next(lines, i):
    """the line of a label, joined with the next line when the label stands alone on its line ('(2)\n Der Betrag ...')"""
    l = lines[i]
    if LABEL_ONLY.fullmatch(l) and i + 1 < len(lines) and lines[i + 1].strip():
        return l.strip() + " " + lines[i + 1].strip()
    return l


def _catchword(a: str, b: str) -> bool:
    """a holds only one or two words (a page-foot stamp may follow) and b starts with them: a page catchword."""
    ta = re.sub(r"^\W*\w{1,4}[.)]\s*", "", a.strip())
    tb = re.sub(r"^\W*\w{1,4}[.)]\s*", "", b.strip())
    ta = CATCH_TAIL.sub("", ta).strip(" .…,;")
    wa = re.findall(r"[^\W_]+", ta)
    wb = re.findall(r"[^\W_]+", tb)
    m = PAGE_STAMP.search(a) or HEAD_STAMP.search(a)
    if m and len(wb) >= 2:                              # a page-foot stamp ('SK No 012345 A', often misread)
        wpre = re.findall(r"[^\W_]+", re.sub(r"^\W*\w{1,4}[.)]\s*", "", a[:m.start()].strip()))
        if 0 < len(wpre) <= 3 and wpre[0][:3].lower() == wb[0][:3].lower():
            return True
    if not (wa and len(wb) > 3 and wa[0].lower() == wb[0].lower()):
        return False
    if len(wa) <= 2 and [w.lower() for w in wa] == [w.lower() for w in wb[:len(wa)]]:
        return True
    rest = wa[1:]                                      # a stamp read badly: no ordinary lower-case word after the first
    noise = len(re.findall(r"[!?*=',/|]", ta)) + sum(1 for w in rest if len(w) == 1 and w.isupper())
    return len(ta) < 60 and noise >= 2 and not any(len(w) >= 3 and w.islower() for w in rest)

PT_FOREIGN = re.compile(r"(?<![\w'-])(?:the|shall|of|and|party|parties|les|des|du|une|aux|est|iha|sira|ida-ne'e|ne'e|tama|husi|nia|ba|hodi|no\s+partisipasaun)(?![\w'-])", re.I)


def _family(cc):
    if not _FAM:
        try:
            _FAM.update({r["code"].lower(): r["fam"] for r in json.load(open("/data/lint/work/rows.json"))})
        except OSError:
            _FAM["_"] = None
    if cc not in _FAM and cc and "-" in cc:           # sub/local unit: the parent country family
        cc = cc.split("-")[0]
    return _FAM.get(cc)


STOP = {  # a few words that mark the language of a unit: parallel language versions of one act share their numbers
    "fr": "le la les des du et est sont dans pour par une qui au aux sur",
    "nl": "het van een voor met zijn wordt worden niet aan bij door ook naar",
    "de": "der die das und ist sind wird werden nicht mit für auf dem den ein eine",
    "en": "the of and is are shall be any such with this that which",
    "it": "il della delle degli sono nella nel per con che gli dei",
    "es": "el los las del que por con para una se sus",
    "pt": "os das dos que com para uma pelo pela não são",
    "ro": "și sau în din pentru prin care este sunt cu",
    "sq": "dhe të në për nga që është janë",
    "sr": "и у на за од да се је су",
    "hu": "és az egy hogy nem vagy szerint",
    "ar": "في من على إلى أن التي الذي",
    "ru": "и в на по для что не или",
    "cs": "a v se na je z o k do nebo podle který která",
    "pl": "i w z na do się jest lub oraz przez które",
    "bg": "и на за от да се е са по или",
    "el": "και του της των το να με σε από για",
    "tr": "ve bir bu ile için olan veya",
    "az": "və bir bu ilə üçün olan və ya",
    "rn": "canke mu ku ico ari ivyo kandi uko iyo vyo ivy",
    "rw": "cyangwa mu ku icyo ari ibyo kandi uko iyo byo",
    "tet": "iha ba no ida tenke husi hodi sira ne ebé ka mak nian atu",
}
_STOP = {k: set(v.split()) for k, v in STOP.items()}
_CYR = {"ru": "cyr", "sr": "cyr", "bg": "cyr"}
CIS_AMEND = re.compile(r"(?i)замени|изложить|дополнить|исключить|внести|утратив|замінити|викласти|доповнити|виключити|внест|редакц|слова|словом|замяніць|выкласці|дапоўніць|выключыць|бառ|բառ|փոխարինել|լրացնել|շարадрել|ուժը կորցրած|\bВ\s+(?:[\w-]+\s+){0,2}(?:Закон|[Кк]одекс|Указ|[Пп]остановлени)|\bУ\s+(?:[\w-]+\s+){0,2}(?:Закон|[Кк]одекс)|вводится в действие|набира|набуття чинност")


def _lang_of(s):
    ws = re.findall(r"\w+", (s or "").lower())
    if len(ws) < 6:
        return None
    best = max(_STOP, key=lambda k: sum(w in _STOP[k] for w in ws))
    return best if sum(w in _STOP[best] for w in ws) >= 2 else None


def _words(s):
    return set(re.findall(r"\w{3,}", (s or "").lower()))


def _similar(a, b, cut=0.6):
    wa, wb = _words(a), _words(b)
    return bool(wa and wb) and len(wa & wb) / max(1, min(len(wa), len(wb))) >= cut


def _printed(label, lines):
    """the designation is printed somewhere in these lines: '(f)', 'f)', 'f.' or 'f' as a label of its own line, or run in"""
    e = re.escape(label)
    rx = re.compile(r"\(\s*" + e + r"\s*\)|(?<![\w(])" + e + r"\s?[)°º]|^[\s\-*>#]*\(?\s*" + e + r"\s*(?:[).:°º\-–—]|\s|$)|"
                    r"(?<![\w(.,/])" + e + r"\.\s" + (r"|(?<![\w(.,/:§-])" + e + r"\s+[A-ZÀ-Ý]" if label.isdigit() else ""),
                    re.M | (re.I if not label.isdigit() else 0))
    return any(rx.search(l) for l in lines)


def _noted(label, lines):
    """the designation is named in a bracketed note ('[Editorial Note; Paragraph (f) omitted]')"""
    rx = re.compile(r"\[[^\]]*\(\s*" + re.escape(label) + r"\s*\)[^\]]*\]?")
    return any(rx.search(l) for l in lines)


def _act_printed(n, rows):
    rx = re.compile(r"(?im)(?:art\w*\.?|§|section|sec\.|č[lł]\w*\.?|član\w*|чл\w*\.?|член|статья|стаття|madd[əe]\w*|"
                    r"المادة|regulation|rule|reg\.)\s*" + str(n) + r"(?![\d])|^[\s#*]*" + str(n) + r"\s*[.)°º\-–]")
    return any(rx.search((r.get("text") or "")) or str(r.get("label_raw") or "").strip(" .()§") == str(n) for r in rows)


# CJK lists (L18e): items printed '一、' or '一　' and paragraphs '２　' at the start of a line; parse_structure does not
# read these forms. A duplicate only where the list runs v-1, v, v, v+1 (or ends after the second v)
_CJK_CC = {"jp", "tw", "mo", "kp"}   # cn, kr: not read (cn hits were amending decisions)
_CJK_K = "〇一二三四五六七八九十百"
_CJK_FW = str.maketrans("０１２３４５６７８９", "0123456789")
_CJK_PARA = re.compile(r"^([０-９0-9]{1,3})\u3000(?=\S)")
_CJK_ITEM = re.compile(r"^([%s]{1,4})(?:\u3000|、)(?=\S)" % _CJK_K)


_BRANCH = re.compile(r"^\s*[(（]?\s*[0-9０-９]{1,4}\s*[)）]?\s*(?:の|之|의)\s*[0-9０-９一二三四五六七八九十]")


def _all_twice(dups, second):
    """True when the duplicate pairs of this list form a run of three or more consecutive values (each label twice)."""
    key = (tuple(second.path[:-1]), second.style)
    vals = sorted({b.value for a, b in dups if (tuple(b.path[:-1]), b.style) == key})
    return len(vals) >= 3 and vals == list(range(vals[0], vals[0] + len(vals)))


def _cjk_val(s):
    s = s.translate(_CJK_FW)
    if s.isdigit():
        return int(s)
    from lawlint.grammars import ja
    return ja.to_int(s)


def _cjk_dups(lines):
    seqs, cur = [], {"p": [], "i": []}
    for n, ln in enumerate(lines):
        m, lv = _CJK_PARA.match(ln), "p"
        if not m:
            m, lv = _CJK_ITEM.match(ln), "i"
        if not m:
            continue
        v = _cjk_val(m.group(1))
        if v is None:
            continue
        if lv == "p":
            seqs.append(cur["i"])
            cur["i"] = []
        cur[lv].append((v, n, m.group(1)))
    seqs += [cur["i"], cur["p"]]
    res = []
    for s in seqs:
        vs = [x[0] for x in s]
        if len(set(vs)) < len(vs) - 1:
            continue                                   # several repeats: lists merged
        for k in range(2, len(s)):
            if vs[k] == vs[k - 1] and vs[k - 2] == vs[k] - 1 and (k + 1 >= len(s) or vs[k + 1] == vs[k] + 1):
                if lines[s[k - 1][1]].strip() != lines[s[k][1]].strip():
                    res.append((s[k - 1][1], s[k][1], s[k][2]))
    return res


def numbering_faults(act_id, rows, act, st, pack, ctx) -> list:
    out = []
    meta, cc = ctx["meta"], ctx["cc"]
    fam = _family(cc)
    dup_on = fam not in OFF["duplicateDesignation"]
    gap_on = GAPS and fam not in OFF["designationGap"]
    dup_act_on = ACT_DUPS and dup_on and (fam, "act") not in OFF["duplicateDesignation"]
    gap_act_on = gap_on and (fam, "act") not in OFF["designationGap"]
    by_prov = {r["prov_id"]: r for r in rows}
    if dup_act_on:
        out += _act_dups(st, by_prov, act, meta, cc, ctx["as_of"])
    # ---- act level gaps: as-enacted texts only
    if gap_act_on and (act or {}).get("history") == "enacted":
        seq = sorted(((u.seq, int(lab), u) for (ser, lab), us in st["tops"].items() if (not ser or ser in FAMS) and lab.isdigit() for u in us[:1]),
                     key=lambda x: x[0])
        labs = {v for _, v, _ in seq}
        for k, ((s1, v1, u1), (s2, v2, u2)) in enumerate(zip(seq, seq[1:])):
            if v2 - v1 != 2 or (v1 + 1) in labs:
                continue                               # one unit skipped, no more
            prev_ok = k == 0 or seq[k - 1][1] == v1 - 1
            next_ok = k + 2 >= len(seq) or seq[k + 2][1] == v2 + 1
            if not (prev_ok and next_ok) or u1.amending or u2.amending or _act_printed(v1 + 1, rows):
                continue
            row = by_prov.get(u2.prov_id)
            if row is None or (row.get("quality") or "ok") != "ok":
                continue
            ev = {"before": v1, "after": v2, "skipped": [v1 + 1]}
            out.append(fault("designationGap", row, act, u2.text_head[:200],
                             f"{u1.code} {v1} is followed by {u2.code} {v2}: {v1 + 1} is printed nowhere", ev, "numbering",
                             meta=meta, cc=cc))
    # ---- inside each unit
    for key, _tp, grp in unit_groups(rows):
        if any((r.get("quality") or "ok") != "ok" for r in grp):
            continue
        if any(r.get("in_force_to") and str(r["in_force_to"])[:10] <= ctx["as_of"] for r in grp[:1]):
            continue
        text, offs = unit_text(grp)
        if pack.amend_rx and pack.amend_rx.search(text):
            continue                                   # amending words: the designations are those it inserts
        lines = text.split("\n")
        line_row = []
        for k, r in enumerate(grp):
            n = len(text_part(text, offs, k).split("\n"))
            line_row += [k] * n
        stc = parse_structure(lines)
        order = {id(d): i for i, d in enumerate(stc.desigs)}

        def siblings(d):
            return [x for x in stc.desigs if x.path[:-1] == d.path[:-1] and x.style == d.style and x.wrap == d.wrap]

        if gap_on and stc.gaps:
            bare_lines = _cites_out(pack, text).split("\n")
            nskip = defaultdict(int)
            for before, skipped, after in stc.gaps:
                nskip[(before.line, after.line)] += 1
            repeal = getattr(pack, "repeal_rx", None)
            for before, skipped, after in stc.gaps:
                span = lines[before.line:after.line + 1]
                if nskip[(before.line, after.line)] > 1:
                    continue                           # two or more skipped: a misread or a cut, not one slip
                if (skipped, after.label) in OCR_PAIRS or (before.label, after.label) in OCR_PAIRS:
                    continue
                if after.style in ("lower", "upper") and (skipped.lower() in ("j", "k", "q", "w", "x", "y")
                                                          or skipped.lower() in NO_LETTERS.get(pack.lang, "")):
                    continue                           # lettering that leaves out j, k, q, w, x, y
                if not (before.label.isascii() and after.label.isascii()):
                    continue                           # national alphabets (č, ş, ñ ...) are not counted
                if _printed(skipped, bare_lines) or _noted(skipped, lines):
                    continue                           # printed somewhere: inline, run in, on a line of its own
                if any(re.search(r"\(\s*" + re.escape(before.label) + r"\s*\)\s*(?:to|-|–|and|à|a|bis|al)\s*\(", l) for l in span):
                    continue                           # a range '(3) to (5)'
                if after.line - before.line > 40 or any(TABLE.search(l) or HEADING.match(l) or MULTICOL.search(l) for l in span):
                    continue
                if repeal and any(repeal.search(l) for l in span):
                    continue                           # a repeal note near the gap
                sib = siblings(after)
                i = sib.index(after) if after in sib else -1
                if i < 0 or (i + 1 < len(sib) and sib[i + 1].value != after.value + 1):
                    continue                           # the list does not run on regularly after the gap
                j = sib.index(before) if before in sib else -1
                if j < 0 or (j > 0 and sib[j - 1].value != before.value - 1):
                    continue
                row = grp[line_row[after.line]] if after.line < len(line_row) else grp[-1]
                w = "\n".join(l for l in (lines[before.line][:300], lines[after.line][:300]))
                if w.split("\n")[-1] not in (row.get("text") or ""):
                    w = lines[after.line][:300]
                ev = {"before": "/".join(before.path), "skipped": skipped, "after": "/".join(after.path), "style": after.style}
                # a consolidated text may leave out a repealed subdivision without a placeholder: read the official text
                basis = "mechanical" if (act or {}).get("history") == "enacted" else "reading"
                out.append(fault("designationGap", row, act, _in_row(row, w),
                                 f"({before.label}) is followed by ({after.label}): ({skipped}) is printed nowhere between them",
                                 ev, "numbering", basis=basis, meta=meta, cc=cc))
        if not dup_on or TREATY_TITLE.search((act or {}).get("title") or ""):
            continue
        if fam == "cjk" and cc in _CJK_CC and not any("#suppl" in (r.get("prov_id") or "") for r in grp[:1]):
            for n1, n2, lab in _cjk_dups(lines):
                l1, l2 = lines[n1], lines[n2]
                row = grp[line_row[n2]] if n2 < len(line_row) else grp[-1]
                ev = {"path": lab, "first_line": l1[:160], "second_line": l2[:160]}
                out.append(fault("duplicateDesignation", row, act, _in_row(row, l2[:300]),
                                 f"two subdivisions of one list are designated ({lab})", ev, "numbering",
                                 meta=meta, cc=cc))
        runs = defaultdict(set)
        for first, second in stc.dups:
            runs[(tuple(second.path[:-1]), second.style)].add(second.value)
        for first, second in stc.dups:
            l1, l2 = _with_next(lines, first.line), _with_next(lines, second.line)
            rv = runs[(tuple(second.path[:-1]), second.style)]
            if len(second.path) >= DEEP:
                continue                               # nesting this deep: the outline was lost, the two labels are in different lists
            if len(rv) >= 3 and min(rv) <= 2:
                continue                               # most labels of the list repeat: two language versions or two lists merged
            if len(rv) >= 3 and max(rv) - min(rv) == len(rv) - 1 and _all_twice(stc.dups, second):
                continue                               # every label of a consecutive run printed twice ((9)(9)(10)(10)...): two lists or columns interleaved (jp-osaka)
            if any(_BRANCH.match(x) for x in (l1, l2)):
                continue                               # a branch number ('(212)の２', '2의2', '十之一'): an inserted item, not a repeat (jp-kawasaki)
            sib0 = siblings(second)
            i0 = sib0.index(second) if second in sib0 else -1
            if second.value == 1 and not (i0 == 1 and sib0[0] is first and i0 + 1 < len(sib0)
                                          and sib0[i0 + 1].value == 3 and sib0[i0 + 1].line > second.line):
                continue                               # a list that starts again at 1 / a / i (kept: '(1) (1) (3)')
            if second.style == "lower" and second.label in ("i", "v", "x"):
                continue                               # a letter or a Roman numeral: the words cannot tell which
            if l1[:40] == l2[:40] or _similar(l1[len(first.label) + 3:], l2[len(second.label) + 3:], 0.95):
                continue                               # a line printed twice, or two versions of one item
            if COORD.search(l1[:16]) or COORD.search(l2[:16]):
                continue                               # coordinates or figures at the start of a line
            between = lines[first.line + 1:second.line]
            kids = {d.line for d in stc.desigs if first.line < d.line < second.line and len(d.path) > len(first.path)
                    and tuple(d.path[:len(first.path)]) == tuple(first.path)}
            if any((LABELLED.match(l) and first.line + 1 + k not in kids) or FIGURES.match(l) or QUOTE.search(l)
                   or HEADING.search(l) for k, l in enumerate(between) if l.strip()):
                continue                               # other designations, figures or quotation marks between: levels
            if any(PARENT_RUNIN.search(l) for l in between + [l2]) and not PARENT_RUNIN.search(l1):
                continue                               # a parent run in before the second: '(ג)(1)', 'Art.120. - (1)'
            nb = [l.strip() for l in between if l.strip()]
            if any(l.startswith("#") for l in nb) or (fam == "nordic" and nb):
                continue                               # a heading, or (Nordic texts) a new paragraph between them
            if any(INTRO_NEW.search(l.strip()) and l.strip().endswith(":") and len(l.strip()) > 15 for l in nb):
                continue                               # a list introduced between them
            if any(VERSION_NOTE.search(l) or (pack.repeal_rx and pack.repeal_rx.search(l)) for l in (l1, l2)):
                continue                               # a repealed or earlier version printed beside the current one
            if MIDLABEL.search(l1) or MIDLABEL.search(l2) or (QUOTE.search(l1) if fam != "cis" or CIS_AMEND.search(l1 + " " + l2) else QUOTE.search(l1[:12])):
                continue                               # a list restarting mid-line ('... 50 % 1) engagements')
            t1 = re.sub(r"\([^)]*\)", "", l1).strip(" .;,e")[len(first.label) + 2:].strip()
            t2 = re.sub(r"\([^)]*\)", "", l2).strip(" .;,e")[len(second.label) + 2:].strip()
            if t1 and t2 and (t1.startswith(t2[:30]) or t2.startswith(t1[:30])):
                continue                               # the same item with and without its note
            if any(RUNIN.search(l) for l in lines[first.line:second.line]):
                continue                               # a parent designation run in mid-line ('... agricole. 3- La direction')
            if any(HEADING.match(l) or TABLE.search(l) or QUOTE.match(l.strip()[:1] or " ") for l in between):
                continue                               # a heading between them: two units, one boundary not parsed
            if any(re.search(r"(?:\.\s?){3}\s*$|…\s*$", l.rstrip()) for l in (l1, l2)):
                continue                               # form fields to fill in ('1. Name ...')
            if any(re.search(r"[~\\|]|[a-zà-ú]\d[a-zà-ú]|\b\d[a-z]{2,}", l) for l in (l1, l2)):
                continue                               # scanned-text noise: the labels cannot be trusted
            if _catchword(l1, l2) or _catchword(l2, l1):
                continue                               # a page catchword: the first words of the next page printed at the page foot
            la, lb = _lang_of(l1), _lang_of(l2)
            if fam == "cis":                            # cis: Cyrillic stop words overlap (uk, be, ru read as ru / sr / bg); compare scripts
                la, lb = (_CYR.get(la, la), _CYR.get(lb, lb))
            if bool(la) != bool(lb):
                k, o = (la, l2) if la else (lb, l1)
                wo = re.findall(r"[^\W\d_]+", re.sub(r"^\W*\w{1,4}[.)]", "", o).lower())
                if (len(wo) >= 4 and not any(w in _STOP.get(k, ()) for w in wo) and k in ("fr", "en", "rn", "rw")
                        and sum(w in _STOP.get(k, ()) for w in re.findall(r"\w+", (l1 if la else l2).lower())) >= 3):
                    continue                           # one line clearly in a language, the other with none of its words
            if la and lb and la != lb:
                continue                               # two language versions side by side
            if QUOTE.search(l1[:12]) or QUOTE.search(l2[:12]) or any(TABLE.search(l) or MULTICOL.search(l) for l in (l1, l2)):
                continue
            if len(l1) - len(l1.lstrip()) != len(l2) - len(l2.lstrip()):
                continue                               # indented differently: two levels
            b1 = re.sub(r"^\s*(?:[-*>•]\s*)*\(?\w{1,4}[.)°º]\)?\s*", "", l1)
            b2 = re.sub(r"^\s*(?:[-*>•]\s*)*\(?\w{1,4}[.)°º]\)?\s*", "", l2)
            if not b1 or not b2 or b1[:1].isupper() != b2[:1].isupper() or CONJ_START.match(b1) or CONJ_START.match(b2):
                continue                               # one starts in capitals, the other not: two levels; or a cite wraps
            if INNER_LABEL.search(b1) or INNER_LABEL.search(b2) or AMEND_ITEM.search(b1) or AMEND_ITEM.search(b2) \
                    or CITE_TAIL.search(b1) or CITE_TAIL.search(b2):
                continue                               # a sub-label, an abbreviation, an amending instruction or a cite tail
            if HEAD_LIKE.match(b1) or HEAD_LIKE.match(b2) or re.search(r"\[\(|\)\]", l1 + l2):
                continue                               # a heading ('3. Kısmi sigorta:'), or amendment bracket markup
            if pack.amend_rx and (pack.amend_rx.search(l1) or pack.amend_rx.search(l2)):
                continue
            prev1 = next((lines[j] for j in range(first.line - 1, -1, -1) if lines[j].strip()), "")
            if WRAPPED_PREV.search(prev1.rstrip()):
                continue                               # the first is a citation wrapped onto a new line
            prev2 = next((lines[j] for j in range(second.line - 1, -1, -1) if lines[j].strip()), "")
            if not END_OK.search(prev2.rstrip()) or WRAPPED_PREV.search(prev2.rstrip()):
                continue                               # the line before does not end an item: a citation wrapped
            if re.match(r"^\s*\(?\w{1,4}[).]\s*(?:,|and\b|or\b|to\b|of\b|shall\b|\.{3,}|…)", l2):
                continue                               # the text after the label runs on in lower case: a wrapped cite
            if fam == "pt" and len(PT_FOREIGN.findall(l1 + " " + l2)) >= 2:
                continue                               # pt family: an English, French or Tetum text beside the Portuguese
            if pack.lang == "en" and cc.startswith("au-") and _au_not_dup(l1, l2, first, between):
                continue                               # Australian state law: a note citing "Section 5 (2)", a list restarted at (1), or "OR" alternatives
            sib = siblings(second)
            i = sib.index(second) if second in sib else -1
            if i < 1 or sib[i - 1] is not first:
                continue
            if i + 1 < len(sib) and sib[i + 1].value not in (second.value + 1, second.value + 2):
                continue                               # the list does not run on after the second
            if i >= 2 and sib[i - 2].value != first.value - 1:
                continue
            if i == 1 and first.value != 1:
                continue                               # the run before the first does not start where it should
            row = grp[line_row[second.line]] if second.line < len(line_row) else grp[-1]
            ev = {"path": "/".join(second.path), "first_line": l1[:160], "second_line": l2[:160]}
            out.append(fault("duplicateDesignation", row, act, _in_row(row, l2[:300]),
                             f"two subdivisions of one list are designated ({second.label})", ev, "numbering",
                             meta=meta, cc=cc))
    return out


AU_NOTE_CITE = re.compile(r"^\s*Section\s+\d+[A-Z]{0,3}\s*\(")


def _au_one(label):
    """the first label of a list in the style of LABEL: (1), (a), (A) or (i)"""
    if label.isdigit():
        return "1"
    if label and set(label) <= set("ivxl"):
        return "i"
    return "A" if label.isupper() else "a"


def _au_not_dup(l1, l2, first, between):
    """Australian state law (en): the pair is not two items of one list"""
    if AU_NOTE_CITE.match(l1) or AU_NOTE_CITE.match(l2):
        return True                                    # a note cross-reference: "Section 24G(2) provides that ..."
    one = re.escape("(" + _au_one(first.label) + ")")
    if first.label != _au_one(first.label) and any(re.match(r"^\s*" + one + r"\s", l) for l in between):
        return True                                    # the list starts again at (1) between them: another rule
    return any(l.strip() in ("OR", "or") for l in between)   # alternative model clauses


def _act_dups(st, by_prov, act, meta, cc, as_of):
    """two live units of the act with one label, adjacent in a regular run of the series ('17, 18, 18, 19')"""
    out = []
    if sum(1 for units in st["tops"].values() if len([u for u in units if not u.inactive]) > 1) > 2:
        return out                                     # many labels twice: the act's structure is misread
    series = defaultdict(list)
    for (ser, lab), units in st["tops"].items():
        for u in units:
            if not u.inactive:
                series[ser].append((u.seq, lab, u))
    for ser, us in series.items():
        us.sort(key=lambda x: x[0])
        vals = [int(lab) if lab.isdigit() else None for _, lab, _ in us]
        for k in range(1, len(us)):
            (s1, lab, a), (s2, lab2, b) = us[k - 1], us[k]
            if lab != lab2 or vals[k] is None or vals[k] < 2:
                continue
            v = vals[k]
            if k < 2 or vals[k - 2] != v - 1:
                continue                               # the unit before the pair continues the count
            if k + 1 < len(us) and vals[k + 1] not in (v + 1, v + 2):
                continue                               # the unit after the pair continues it
            if k + 1 < len(us) and vals[k + 1] == v:
                continue
            if a.amending or b.amending or a.text_head[:60] == b.text_head[:60] or _similar(a.text_head, b.text_head, 0.5):
                continue                               # the same unit printed twice, or two versions of it
            la, lb = _lang_of(a.text_head), _lang_of(b.text_head)
            if la != lb or la is None:
                continue                               # two language versions of one act (be, ch, ca, lu ...)
            rows = [by_prov.get(x.prov_id) for x in (a, b)]
            if any(r is None or (r.get("quality") or "ok") != "ok" for r in rows):
                continue
            if any(r.get("in_force_from") and str(r["in_force_from"])[:10] > as_of for r in rows):
                continue
            if (rows[0].get("heading") or "") and rows[0].get("heading") == rows[1].get("heading"):
                continue                               # one heading twice: a later version printed beside the current one
            ev = {"label": lab, "series": list(ser), "first": a.prov_id, "second": b.prov_id}
            out.append(fault("duplicateDesignation", rows[1], act, b.text_head[:200],
                             f"two units of this act are designated {b.code} {lab}", ev, "numbering", meta=meta, cc=cc))
    return out


def text_part(text, offs, k):
    a = offs[k][1]
    b = offs[k + 1][1] - 1 if k + 1 < len(offs) else len(text)
    return text[a:b]


def _in_row(row, w):
    t = row.get("text") or ""
    if w in t:
        return w
    for l in w.split("\n"):
        l2 = re.sub(r"^\s*\(?\w{1,4}[).]\s*", "", l)[:120]
        if l2 and l2 in t:
            return l2
    return t[:200]
