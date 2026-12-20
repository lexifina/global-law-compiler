# detector-id: wording engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, punctuation.py. It needs the rest of the engine to run.
"""extraWord and punctuation (lane L12): a word printed twice; a parenthesis opened and never closed.
Entry point for run.py: faults(row, act, pack, ctx). duplicateDesignation and designationGap are in numbering.py (L12).

Precision first (the 95% gate per kind x language family, measured by reading samples):
extraWord    only words that can never stand twice in a row in their language (articles, prepositions, conjunctions,
             'shall'); never a pronoun, a relative, a reflexive or a single letter, which double grammatically or are list
             letters; never in tables, form blanks, line-end hyphenation or middle-dot words. Languages without a list: off.
punctuation  only a '(' that is never closed in a complete provision, under both quote-aware and quote-blind reading; a stray
             ')' is not reported (list labels 'a)', '1°)', footnote markers, conversion slips). Off where quotes do not
             pair, in tables and forms, with the publisher's '((...))' markers, and where the text stops mid-sentence.
"""
from __future__ import annotations

import re

import regex

from lawlint.detectors.common import fault

# kind x language-family switches: a family listed here emits nothing for the kind
OFF = {
    "extraWord": {"en", "fr", "cis", "cjk", "sea", "nordic", "other"},
    "punctuation": {"en", "es", "pt", "nl", "cee", "cis", "nordic", "tfh", "cjk", "sea"},
}
# countries whose texts are mostly scanned print with heavy recognition noise, or flattened tables (L12p samples)
OFF_CC = {
    "extraWord": {"mz", "cv", "tl", "mr", "st", "sr"},
    "punctuation": {"so", "ga", "bj", "mg", "cm", "cd", "ht", "bi", "cg", "dj", "ps", "ci", "tn"},
}
TREATY_ID = re.compile(r"^(?:0\.|lr-0-)|verdrag/|medunarodni/|^tratat/")
TREATY_TITLE = re.compile(r"(?i)Übereinkomm|Abkommen|Protokoll|Konvention|Convenzione|Accordo|Convenio|Acuerdo|"
                          r"Protocol|Verdrag|Convenți|Convenţi|Konvencij|Overeenkomst|sporazum|ugovor|traité|ratifica|Esecuzione dell|Préstamo|"
                          r"потврђивању|potvrđivanju|EWR-Ausschuss")


def _treaty(act, row):
    """a treaty or a ratification text: printed as received, often in several languages and with the treaty's own layout"""
    aid = str((act or {}).get("act_id") or row.get("act_id") or "")
    return bool(TREATY_ID.search(aid) or TREATY_TITLE.search(str((act or {}).get("title") or "")))


CONTROL = re.compile(r"[\x00-\x08\x0e-\x1f]")      # text extracted with a broken font map: unreadable

NEVER_DOUBLE = {
    # English: no preposition that can be stranded before another ('filled in in the', 'dealt with with care')
    "en": "the of and or an shall not any such be are was were will must which its their this these those than upon "
          "within without between into",
    "fr": "de du des le la les et ou à au aux par pour dans sur avec sans est sont une",
    "es": "de del la el los las y en por para con sin sobre entre al",
    "ca": "de del els per amb sense sobre entre",
    "pt": "de ou em para por com sem pelo pela pelos pelas",      # not do/da/no/na: 'diverso do do artigo' (pronoun)
    "it": "di del della dei delle degli il lo gli e in per con su tra fra al alla nel nella dal dalla",
    "de": "und oder mit für bei durch gegen ohne des zur zum im vom beim sowie nicht",     # not 'nach' (postposition)
    "nl": "en met de tot of",                                 # not van: 'van van kracht' (OCR of names)                                # not voor/door/bij: separable verbs
    "ro": "și şi sau în cu din prin pentru privind",
    "cs": "na do od pro při podle nebo ve ze ke že",
    "sk": "na do od pre pri podľa alebo vo zo že",
    "pl": "na do od dla przy oraz lub albo się że",
    "hr": "na za od do ili iz kod prema",
    "bs": "na za od do ili iz kod prema",
    "sr": "na za od do ili iz kod prema на за од до или из код према",
    "sl": "na za od do ali iz pri",                              # not 'in': English texts in the corpus
    "bg": "на за от до или по при със във чрез съгласно",
    "mk": "на за од до или по при со во преку согласно",
    "ru": "на по для от из или при со во",
    "uk": "на по для від із або при",
    "be": "на па для ад з або пры",
    "el": "και από για προς",
    "sq": "dhe ose për nga",
    "hu": "és",
    "tr": "ve veya ile için",
    "az": "və ilə üçün",
    "ar": "في إلى عن أو",                                       # not على: names ('على على')
}
_ND = {k: {w for w in v.split() if len(w) > 1} for k, v in NEVER_DOUBLE.items()}   # one letter may be a list letter ('a e e')
DOUBLE = regex.compile(r"(?<![\w'’\-‐‑·.])(\p{L}{1,30})[  ]\1(?![\w'’\-‐‑·])")
_FORM = re.compile(r"_|…|\.\.|\t| {2}|\|")


def _line_of(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    line = text[a: len(text) if b < 0 else b]
    if len(line) > 300:
        s = max(a, pos - 150)
        return text[s:s + 300]
    return line


_FAM = {}


def _family(ctx):
    """the language family of the country (work/rows.json), as the gate reads it"""
    cc = ctx.get("cc")
    if not _FAM:
        import json
        try:
            _FAM.update({r["code"].lower(): r["fam"] for r in json.load(open("/data/lint/work/rows.json"))})
        except OSError:
            _FAM["_"] = None
    if cc not in _FAM and cc and "-" in cc:           # sub/local unit: the parent country family
        cc = cc.split("-")[0]
    return _FAM.get(cc)


# countries whose index names one language while many texts are printed in another (Latin-script words only)
ALSO = {"dz": "fr", "ma": "fr", "tn": "fr", "mr": "fr", "lb": "fr", "dj": "fr", "km": "fr", "td": "fr"}


# languages where a long word may stand twice by design (reduplication: 'zaman zaman', 'ayrı ayrı', Malay/Vietnamese)
GENERAL_OFF = {}
LONG_OK = {"faire", "staat", "laisser", "nicht", "sobre", "zaman", "ayrı", "tidak"}    # grammatical doubles (verb + noun)
LATIN_END = re.compile(r"(?:us|is|um|ae|ii|i|a|es|ensis|oides|ata|atus|ella|ina|oides)$")


def _long_skip(text, m):
    """a doubled content word the reading cannot judge: a taxonomic name ('Felis bengalensis bengalensis', '(bubalus
    bubalus)'), a flattened table row, a list, the publisher's quoted note"""
    a = text.rfind("\n", 0, m.start()) + 1
    b = text.find("\n", m.end())
    line = text[a: len(text) if b < 0 else b]
    if line.lstrip().startswith((">", "●", "•", "-", "–", "*")) or re.search(r"[●•]|\.{3}|x{4}| {3}", line):
        return True
    if re.fullmatch(r"\s*\((?:[^\W\d_]|[\s,’'-])+\)\s*", line) and len(line.split()) >= 3:
        pass                                            # a heading printed as '(Druge mjere)': words only
    elif not re.search(r"[.;:]\s*[\"”»’)\]]*\s*$", line.rstrip()):
        return True                                     # a heading, a cell or a fragment: never a running sentence
    pre = text[max(a, m.start() - 40):m.start()]
    w = m.group(1)
    cap = regex.search(r"(?:^|[\s(])(\p{Lu}\p{Ll}+)\s$", pre)
    if len(line) < 90 and cap and (LATIN_END.search(cap.group(1)) or cap.group(1).endswith("x")):
        return True                                     # 'Gavia immer immer', 'Coturnix coturnix coturnix': a name
    if LATIN_END.search(w) and re.search(r"(?:\b[A-Z][a-z]*\.?|\()\s*$", pre):
        return True                                     # genus and species, '(bubalus bubalus)'
    if re.search(r"\b[A-Z]\.?\s*[a-z]+ [a-z]+\s*$|L\.,|\b1[78]\d\d\)?,", line) and LATIN_END.search(w):
        return True
    return False
REDUP = {"tr", "az", "tk", "uz", "kk", "ky", "vi", "id", "ms", "tl", "fil", "th", "km", "lo", "my", "zh", "ja", "ko",
         "hi", "bn", "ta", "te", "ur", "fa", "sw", "so", "am", "ha", "yo", "ig", "mg", "sm", "to", "fj", "mi", "ne", "si"}
# one-letter words of the language (conjunctions, prepositions, articles): not a spaced table cell
ONE_OK = {"hr": "iuaskvoz", "bs": "iuaskvoz", "sr": "iuaskvoz", "sl": "iuaskvoz", "cs": "iuaskvoz",
          "sk": "iuaskvoz", "pl": "iwazo", "es": "yoaeu", "pt": "aoe", "it": "eaoè", "ro": "oaș", "ar": "و"}
LONG = regex.compile(r"\p{Ll}{5,30}")


def extra_words(text, lang, cc=None, pack=None):
    """[(start, word)] for words printed twice that cannot stand twice in a row in the language: a listed short word,
    or any lower-case word of five letters or more (a content word is not repeated on purpose outside reduplication)"""
    lg = (lang or "").split("-")[0]
    nd = set(_ND.get(lg) or ())
    if cc in ALSO:
        nd |= {w for w in _ND[ALSO[cc]] if w.isascii() or w[0] in "àéè"}
    long_ok = lg not in REDUP and lg != "" and not GENERAL_OFF.get(cc)
    if not nd and not long_ok:
        return []
    dok = getattr(pack, "double_ok", None) or set()
    out = []
    for m in DOUBLE.finditer(text):
        w = m.group(1)
        if w not in nd and not (long_ok and LONG.fullmatch(w) and w.casefold() not in dok and w not in LONG_OK
                                and not _long_skip(text, m)):
            continue
        win = text[max(0, m.start() - 15): m.end() + 15]
        one = ONE_OK.get(lg, "")
        sp = lambda t: [x for x in re.findall(r"(?<!\S)[^\W\d_](?!\S)", t) if x not in one]
        b1 = re.search(r"(?<!\S)([^\W\d_])\s+$", text[max(0, m.start() - 4):m.start()])
        a1 = re.match(r"\s+([^\W\d_])(?!\S)", text[m.end():m.end() + 4])
        if _FORM.search(win) or (b1 and b1.group(1) not in one) or (a1 and a1.group(1) not in one) \
                or len(sp(text[max(0, m.start() - 40):m.end() + 40])) >= 4:
            continue                                    # a form blank, a table cell, a flattened column, spaced OCR
        if lg == "fr" and w.casefold() == "en" and re.match(r"\s+\w+ant\b", text[m.end():m.end() + 30]):
            continue                                    # pronoun en + gerund en poursuivant: grammatical (wlmech-l0-10)
        line = _line_of(text, m.start())
        if _ew_skip(text, m, line):
            continue
        if lg == "es" and (cc or "").startswith("es-") and (ES_PUB_NOTE.match(line) or "Ref. BOE-" in line):
            continue                                    # Spanish state law: the publisher's consolidation note ('Se modifica por ... Ref. BOE-')
        if _lang_skip(lg, text, m):
            continue
        if "|" in line or "\t" in line or re.match(r"\s*\[\^", line):
            continue                                    # a table, or the publisher's footnote '[^7]: ...'
        a = text.rfind("\n", 0, m.start())
        b = text.find("\n", m.end())
        if len(line.strip()) < 50 and not re.search(r"[.;:,]\s*$", line):
            continue                                    # a short fragment: a form or table line
        if len(line) < 90 and not re.search(r"[.;:]\s*$", line) and (a < 0 or text[max(0, a - 1):a] == "\n" or a == 0) \
                and (b < 0 or text[b + 1:b + 2] == "\n"):
            continue                                    # a fragment between blank lines: a flattened column or page
        out.append((m.start(), m.group(0)))
    return out


ES_PUB_NOTE = re.compile(r"\s*(?:Se\s+(?:añaden?|modifica[n]?|deroga[n]?|suprimen?|numera|renumera[n]?|amplía|da\s+nueva\s+redacción)\b"
                         r"|Incluye\s+la\s+la\s+corrección|Téngase\s+en\s+cuenta\b)")

EW_NOTE = re.compile(r"(?i)derogad|pubblicat|ha disposto|ha effetto|aggiornamento|tarihli|ștampil|ştampil|semnătur|"
                     r"modificad|abrog|redac|vigencia")
EW_HEAD = re.compile(r"AGGIORNAMENTO|(?i:note all['’]art|^\s*-?\s*si riporta|travaux pr[ée]paratoires|au lieu de lire|^\s*>\s*se modifica|\(as[ií] (?:adicionad|modificad|reformad)|sala constitucional)", re.M)
EW_ANY = re.compile(r"(?i)plenipotenziari|plenipotenci[áa]rios|parecer n\.?º|procuradoria-geral|conselho consultivo da procuradoria")
MONTHS = r"(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)"


DIGIT_WORD = re.compile(r"(?:cero|uno|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|zero|um|dois|três|quatro|sete|oito|nove)\b")


def _in_quote(line, off):
    """the offset sits inside a «…» or “…” quotation on the line"""
    for o, c in (("«", "»"), ("“", "”"), ("„", "“")):
        a = line.rfind(o, 0, off)
        if a >= 0 and line.find(c, a + 1) >= off:
            return True
    return False


RO_ART = re.compile(r"\w+(?:ul|le|lor|ea|ia)\s+$")
SL_COP = re.compile(r"(?<!\w)(?:je|so|sta|bo|bodo)\s+(?:\w+\s+){0,4}$")
SL_PREP = re.compile(r"\s+(?:s|z|v|na|za|po|pri)\s")
NL_PP = re.compile(r"(?i)(?<!\w)(?:ingevolge|ingevolgde|krachtens|volgens|op grond van)\s+(?:de|deze|die|het|dit)\s+$")  # Dutch: the noun ends a prepositional phrase
NL_VERB = re.compile(r"\s+(?:worden|wordt|zijn|is|zullen|kunnen)\b")  # and the same noun is the subject: 'ingevolge de regels regels worden gesteld'
TREATY_TEXT = re.compile(r"(?i)\b(?:tega|te|tem|ovog|ovoga|ove|ovom|tohto|této)\s+(?:sporazum|konvencij|protokol|dohovor|úmluv)")


def _lang_skip(lg, text, m):
    """a repeat the language explains: Romanian 'său' printed without its diacritic before 'sau' ('teritoriul sau sau'),
    Slovene predicate noun after the copula ('je pristojni nosilec nosilec v kraju'); or a treaty's own text inside
    a ratification act ('za namene izvajanja tega sporazuma')"""
    w = m.group(1)
    before = text[max(0, m.start() - 60):m.start()]
    if TREATY_TEXT.search(text):
        return True
    if lg == "ro" and w == "sau":
        return bool(RO_ART.search(before))
    if lg == "sl" and len(w) >= 5:
        return bool(SL_COP.search(before) and SL_PREP.match(text[m.end():m.end() + 6]))
    if lg == "nl" and len(w) >= 5:
        return bool(NL_PP.search(before) and NL_VERB.match(text[m.end():m.end() + 12]))
    return False


def _ew_skip(text, m, line):
    """a doubled word the reading cannot judge: a quotation, a note, a flattened table, a fixed expression"""
    w = m.group(1)
    after = text[m.end():m.end() + 30]
    before = text[max(0, m.start() - 2):m.start()]
    if "/" in before or "\u00ad" in text[max(0, m.start() - 3):m.end() + 3]:
        return True
    if DIGIT_WORD.fullmatch(w.casefold()) and (DIGIT_WORD.match(after.strip().casefold()) or
                                                DIGIT_WORD.search(before + text[max(0, m.start() - 12):m.start()].casefold())):
        return True                                     # a number spelled digit by digit: 'cinco cinco dos dos'
    if re.match(r"\s*(?:minimis|primjer)\b", after):
        return True
    if w == "de" and (re.match(r"\s*(?:dos mil|\d{4}|" + MONTHS + r")", after, re.I) or "( )" in text[max(0, m.start() - 80):m.end() + 80]):
        return True
    ln = re.sub(r"(?i)revogad[ao]s as disposições em contrário|^\W*vigencia\W|entrar[áa] en vigencia", "", line)
    if EW_NOTE.search(ln) or NOTE_WORDS.search(ln):
        return True
    if EW_HEAD.search(text[max(0, m.start() - 400):m.start()]):
        return True                                     # an editorial note, an erratum, a treaty or opinion text
    if re.search(r"\w-\s$", text[max(0, m.start() - 3):m.start()]) or (w.casefold() == "de" and re.match(r"\s*(?:de\b|mil\b|,|\s*$)", after)):
        return True                                     # a word cut at a line end 'deman- de de'; a form blank 'de de de'
    if w.casefold() in ("terzo", "quarto", "quinto", "sesto") or (w.casefold() == "pubblica" and re.match(r"\s*(?:l['’]|il |i |la |le |gli |un)", after)):
        return True                                     # 'il secondo e il terzo terzo' (a fraction); 'funzione pubblica pubblica l'elenco' (a verb)
    lo = text.rfind("\n", 0, m.start()) + 1
    if len(line) <= 300 and _in_quote(line, m.start() - lo):
        return True
    win = text[max(0, m.start() - 80):m.end() + 80]
    others = [x for x in DOUBLE.finditer(win) if x.group(1) != w or abs(x.start() - (m.start() - max(0, m.start() - 80))) > 2]
    if len(others) >= 2:
        return True                                     # several doubled pairs together: a flattened table
    caps = regex.findall(r"\b(\p{Lu}\p{Ll}+)\s+\1\b", win)
    return len(caps) >= 2


def _quotes_pair(t):
    """the double quotes of the text pair up ('„…“', '“…”', '«…»', straight); otherwise a quotation may run on"""
    if t.count('"') % 2 or t.count("«") != t.count("»"):
        return False
    lo, hi, ro = t.count("„"), t.count("“"), t.count("”")
    return lo == hi + ro if lo else hi == ro


def _unclosed(cs, quotes):
    """positions of '(' never closed; a ')' with none open is skipped (labels, markers). quotes: skip quoted words."""
    q, stack = None, []
    for i, c in enumerate(cs):
        if quotes and q is not None:
            if c in q:
                q = None
            continue
        if quotes:
            if c == "“":
                q = "”"
                continue
            if c == "„":
                q = "“”"
                continue
            if c == "«":
                q = "»"
                continue
            if c == "»":
                q = "«"
                continue
            if c == '"':
                q = '"'
                continue
        if c == "(":
            stack.append(i)
        elif c == ")" and stack:
            stack.pop()
    return stack


TERMINAL = re.compile(r"[.;:!?。．؛]\s*[\"”»’)\]]*\s*$")
STRIP = [re.compile(r"(?m)^\s*\[\^[^\]]*\]:.*$"),                  # publisher's footnotes '[^4]: ...'
         re.compile(r"</?(?:sup|sub|b|i|em|strong|span)\b[^>]*>"),    # markup only, never the characters around it
         re.compile(r"(?<=\])\([^)\s]*\)"),                             # markdown link targets
         re.compile(r"(?:https?://|www\.)[^\s()<>\]]+"),
         re.compile(r"<[^<>\n]{0,300}?\d{4}-\d{2}-\d{2}/\d+[^<>\n]{0,300}>")]   # publisher's notes '<L 1990-07-18/37, ...>' 


STRAY_TOKEN = regex.compile(r"(?:(?<![\p{L}\d])\p{L}{3,}|(?<=\s)\d{3,}|(?<!\d)\d{4})$")
LABEL_CLOSE = regex.compile(r"(?i:(?:point|punto|ponto|pont|al[ií]n[eé]a|alin\.|lit\.|litera|lettera|letra|bod|to[čc]ka|ta[čc]ka|"
                            r"pkt|ziffer|z|nr\.?|n\.[º°o]|n°|numero|número|inciso)\s*\d{1,3}[a-z]?\s?$)|(?:(?<![\p{L}\d(])(?:\p{Ll}{1,2}|(\p{Ll})\1{1,3}|[ivxlc]{1,6}|\p{Lu})|\d{1,3}\s?[°º]|(?<![\p{L}\d(])\p{Ll}{1,2}-?(?:bis|ter))\s?$")
LABELISH = re.compile(r"(?i)^(?:points?[a-z]|[IVX]{1,4}[a-z]|\w*(?:ies|bis|ter|quater)|[ivxlcd]+|([a-z])\1{1,3}|[IOJLSZ]{2,4}|bis|ter|quater|quinquies|sexies|septies|octies|novies|decies|[a-z]{1,2}-?bis)$")


FOOTNOTE_AFTER_YEAR = regex.compile(r"(?<!\d)(?:1[89]\d\d|20[0-3]\d)\d{1,3}$")   # '19772)': year 1977 then footnote mark 2)


def stray_close(t):
    """position of a ')' that closes nothing, under both quote-aware and quote-blind reading, written directly after a
    word or a number that cannot be a list label or a footnote mark ('... Act, 1962 Act 125).'); else None"""
    found = []
    for quotes in (True, False):
        q, d, hits = None, 0, set()
        for i, c in enumerate(t):
            if quotes and q is not None:
                if c in q:
                    q = None
                continue
            if quotes and c in "“„«»\"":
                q = {"“": "”", "„": "“”", "«": "»", "»": "«", '"': '"'}[c]
                continue
            if c == "(":
                d += 1
            elif c == ")":
                pre = t[max(0, i - 40):i]
                if LABEL_CLOSE.search(pre):
                    continue                            # 'točka d)', 'lettera a)', '1°)': a designation, not a bracket
                if d:
                    d -= 1
                    continue
                m = STRAY_TOKEN.search(pre)
                nxt = t[i + 1:i + 2]
                if FOOTNOTE_AFTER_YEAR.search(pre):
                    continue                            # 'vom 9. Januar 191923).': footnote mark 23) glued to the year 1919
                if m and not LABELISH.match(m.group(0)) and (nxt == "" or nxt in ".,;: \n") \
                        and i - (t.rfind("\n", 0, i) + 1) > 8:
                    hits.add(i)
        found.append(hits)
    both = sorted(found[0] & found[1])
    return both[0] if both else None


NOTE_WORDS = re.compile(r"(?i)\b(?:pubblicat[oa] nella|n\.d\.r|исключ[её]н|утратил|утратила|изложен|abrog|repealed|amended by|"
                        r"inserted by|substituted by|reda[cç][aã]o dada|inclu[ií]d[oa] pel|revogad|anm\.|"
                        r"ndryshuar|shfuqizuar|brisan|zrušen|derogad|modificad[oa] por|shfuqizuar|brisan|zrušen|derogad|modificad[oa] por|in der fassung der bekanntmachung|il testo dell|"
                        r"aggiornamento|ha disposto|sans changement)|النص قبل التعديل|فقرة (?:أولى|أخيرة)\)|عبارة")


def _bad_line(line, pack=None):
    """a line the bracket check cannot read: a heading line, a flattened table, OCR debris, the publisher's notes"""
    toks = line.split()
    if NOTE_WORDS.search(line) or any(rx is not None and rx.search(line) for rx in (
            getattr(pack, "note_rx", None), getattr(pack, "hist_rx", None), getattr(pack, "repeal_rx", None))):
        return True
    if len(line.strip()) < 60 and not re.search(r"[.;:,]\s*$", line.strip()):
        return True                                     # a heading or a table cell
    return (line.lstrip().startswith("#") or len(re.findall(r"-{3,}", line)) >= 3 or re.search(r"\)\s*\+\s*\(", line) is not None
            or re.search(r"[^\W\d_]\([a-zà-ÿ]", re.sub(r"\((?:s|es|e|n|ne|nen|en|in|innen)\)", "", line)) is not None
            or (len(toks) >= 8 and sum(bool(re.fullmatch(r"[\d.,%/+-]+", x)) for x in toks) / len(toks) > 0.4)
            or re.search(r"[{}~]|\w[·•]\w{0,2}\s", line) is not None)


def _clean(text):
    """footnote definitions, markup tags and link targets blanked out, same length (positions stay)"""
    t = text
    for rx in STRIP:
        t = rx.sub(lambda m: " " * len(m.group(0)), t)
    return t


AR_SKIP_ACT = re.compile(r"اتفاق|معاهد|بروتوكول|^الأحكام/")


def _ar_skip(text, act, row, at, unclosed):
    """Arabic family (L18d, judged samples): a treaty or a court judgment; a formula; a quoted replacement text
    opened after a colon; a bracket printed mirrored ('(30 ديسمبر (1989', ') مركز ... هاشم)'); an OCR 'l' for '('"""
    aid = str((act or {}).get("act_id") or row.get("act_id") or "")
    if AR_SKIP_ACT.search(aid) or "∑" in text:
        return True
    ls = text.rfind("\n", 0, at) + 1
    le = text.find("\n", at)
    line = text[ls:le if le >= 0 else len(text)]
    if re.search(r"(?:^|\s)([\u0621-\u064A]{2,})\s+\1(?:\s|$)", line):
        return True                                   # a doubled word: table cells flattened into one line
    if len(re.findall(r"(?:^|\s)(?:[\u0621-\u064A]|\d{1,2}|[IVX]{1,4})\)", line)) >= 2:
        return True                                   # several list-label closers on the line: labels, not brackets
    if unclosed:
        if re.search(r":\s*$", text[max(0, at - 6):at]):
            return True
        if re.search(r"\([^()]*\(", line):
            return True
    else:
        if re.search(r"(?:^|[\s(])(?:[A-Za-z]|[\u0621-\u064A]|ألف|باء|جيم|دال|هاء|واو|زاي|حاء|طاء|ياء|أولا|ثانيا|ثالثا)\s*$", text[max(0, at - 8):at]):
            return True                               # a list label 'ألف)', 'b)', 'أ)'
        if re.match(r"\)\s*:", text[at:at + 4]):
            return True                               # an editorial note before quoted words '... التالي نصها):'
        if line.count("(") == 0 and line.count(")") >= 2:
            return True
        if re.search(r"(?:^|\s)\)\d", line):
            return True
        if re.search(r"\bl[A-ZÉÈ][a-zé]+$", text[max(0, at - 20):at]):
            return True
    return False


def unclosed_paren(text, pack=None):
    """(position, line) of a '(' opened and never closed, or None"""
    if "((" in text and "))" in text:
        return None                                     # the publisher's insertion markers ((...))
    if not _quotes_pair(text):
        return None                                     # a quotation that runs on past the provision
    if not TERMINAL.search(text.rstrip()):
        return None                                     # the provision stops mid-sentence: it may close in the next one
    t = _clean(text)
    a, b = _unclosed(t, True), _unclosed(t, False)
    if not a or not b:
        return None
    pos = a[-1]
    if pos not in b:
        return None
    line = _line_of(text, pos)
    ls = text.rfind("\n", 0, pos) + 1
    if not text[ls:pos].strip():
        return None                                     # a line that opens with '(' and never closes: a note or a cut
    if re.fullmatch(r"\s*['\u00b4`\u2019]?\d{1,2}", text[ls:pos]):
        return None                                     # "'3(Ein Rechtsanspruch": the paragraph number (3) read with its brackets lost
    if _ocr_open(text, pos, line):
        return None
    rest = t[pos + 1:]
    end = re.search(r"\n", rest)
    seg = rest[:end.start()] if end else rest
    if re.search(r"\([^()]*\)", seg):
        return None                                     # '(... (Cild I) ...': one ')' of two missing, or a nesting misread
    if re.search(r"\.{5,}|_{3,}|…{2,}", line) or _bad_line(line, pack):
        return None                                     # a form with blanks, a heading, a table, OCR debris
    if "|" in line or "\t" in line or re.search(r"\(\s*[_.…\s]*$|\(\s*[_.…]{2,}", text[pos:pos + 40].split("\n")[0]):
        return None                                     # a table cell, a form blank '(______'
    return pos, line


OCR_AFTER = re.compile(r"\((?:\s|le |la |es |pii|\d\s|l'|faction|cette|[\"'“”;:,]|[a-z]\s|lei |ella |on |orsi |del l'|nscrit|[CcE]?uvr|/>|fag|he )")
AR_LABELS = re.compile(r"(?:^|(?<=[\s\-–.:؛،]))[\u0621-\u064A] ?\((?! *\d)")


def _mirrored(text):
    """read with '(' and ')' swapped, the brackets pair up while as printed they do not"""
    sw = text.translate(str.maketrans("()", ")("))
    if _unclosed(sw, False):
        return False
    d = 0
    for c in sw:
        if c == "(":
            d += 1
        elif c == ")":
            if not d:
                return False
            d -= 1
    return True


def _ocr_open(text, pos, line):
    """a '(' that recognition noise, a mirrored right-to-left print or a page furniture line explains"""
    if OCR_AFTER.match(text, pos) or (pos and regex.match(r"\p{L}", text[pos - 1])) or (pos and re.match(r"\d\(\d", text[pos - 1:pos + 2])):
        return True
    if "www." in text[pos:pos + 60] or re.search(r"\b\d+\s*/\s*\d+\s*$", line):
        return True                                     # a page footer: an address or 'page 1/4'

    if re.search(r"[\u0600-\u06FF]", text) and _mirrored(text):
        return True                                     # ')x(': a right-to-left text printed mirrored
    if re.search(r"[\u0600-\u06FF]", line):
        seg = text[pos + 1:].split("\n")[0]
        if re.match(r"[^()]*\(", seg):
            return True                                 # '(171(': the closer printed mirrored
    elif re.search(r"[\u0600-\u06FF]", text):
        return True                                     # a Latin-script line inside an Arabic text: a translation
    if len(AR_LABELS.findall(text)) >= 2:
        return True                                     # 'أ ( ب (': letter labels
    if re.match(r"\(\d+\s*$", text[pos:]):
        return True
    return False


def _heading_line(text, pos):
    """the ')' sits on the heading line that follows 'Art. N.' at the head of the provision"""
    lines = [(m.start(), m.group(0)) for m in re.finditer(r"[^\n]+", text) if m.group(0).strip()]
    if len(lines) >= 2 and re.match(r"\s*(?:Art\.?|Articolo|Article|Artículo)\s*\d", lines[0][1]):
        a, l = lines[1]
        return a <= pos < a + len(l) and "(" not in l
    return False


PT_LATIN = regex.compile(r"(?<![\w-])\p{Lu}\p{Ll}{2,}\s+$")
PT_EPITHET = re.compile(r"[a-z]{2,}(?:us|is|ns|er|ix|ex|um|ae|ii|a|ons|or|i)")
PT_OTHER = re.compile(r"(?<!\w)(?:du|les|des|une|et|le|aux|qui|est|el|los|del|una|y|las|estará)(?!\w)")
PT_COMMON = {"para", "pela", "sua", "cada", "toda", "uma", "outra", "nova", "mesma", "nossa", "essa", "esta", "aquela", "dela", "nela"}
PT_INVIS = "\u200b\u200c\u200d\u2060\ufeff\ufffe\u00ad"


def _pt_ew_skip(text, at, w, row):
    """Portuguese family (L18d5, judged samples): a species or subspecies name ('Anser albifrons albifrons'); a form
    with blanks for the date ('em de de 19', ', de de 200X', 'n.º , de de'); a word split by an invisible character
    or by a stray space ('proprieda de de'); a French or Spanish text; a word printed three times or more nearby; a row the source marks as poor OCR"""
    end = at + 2 * len(w) + 1
    before = text[max(0, at - 40):at]
    after = text[end:end + 30]
    if (row or {}).get("quality") == "ocr_suspect":
        return True
    if PT_LATIN.search(before) and PT_EPITHET.fullmatch(w) and w not in PT_COMMON:
        return True
    if text[end:end + 1] in PT_INVIS or text[max(0, at - 1):at] in PT_INVIS:
        return True
    if w == "de":
        if re.match(r"\s*(?:19|20\dX|200X)(?![\w.:/º])(?!\s+de\b)", after) or re.search(r"(?:\bem|n\.?º\s*,|[.;:]\s*,)\s*$", before):
            return True
        if re.search(r"(?:[^u\W]i|e)da\s+$", before):
            return True
    win = text[max(0, at - 80):end + 80]
    if len(PT_OTHER.findall(win)) >= 2:
        return True
    return False


def _whole_unit(row):
    """the row holds a whole numbered unit (or the act's only text): a parenthesis cannot have opened in a parent row"""
    from lawlint.detectors.common import top_pos
    path = list(row.get("path") or [])
    tp = top_pos(path)
    return tp is None or len(path) <= tp + 1


def faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc = [], ctx["meta"], ctx["cc"]
    if not text.strip():
        return out
    fam = _family(ctx)
    lang = getattr(pack, "lang", None)
    if CONTROL.search(text) or _treaty(act, row):
        return out
    cc0 = cc.split("-")[0] if cc else cc           # a nat2/sub unit id (bj-cdij-...): its country
    if fam not in OFF["extraWord"] and cc0 not in OFF_CC["extraWord"]:
        for at, pair in extra_words(text, lang, cc, pack):
            if fam == "pt" and _pt_ew_skip(text, at, pair.split()[0], row):
                continue
            out.append(fault("extraWord", row, act, _line_of(text, at), f"'{pair}': the word is printed twice",
                             {"word": pair.split()[0], "at": at}, "wording", meta=meta, cc=cc))
    # ar: a whole-text unit (the act's only text) is read as the main body
    body = ctx.get("main_body", True) or (fam == "ar" and list(row.get("path") or []) == ["text"])
    if fam not in OFF["punctuation"] and cc0 not in OFF_CC["punctuation"] and body and 0 < len(text) <= 6000:
        hit = unclosed_paren(text, pack)
        if hit and fam == "ar" and re.search(r"[اأ]خذ\s*\($", text[max(0, hit[0] - 8):hit[0] + 1]):
            hit = None                                  # 'أخذ (أي': the letter of 'رأي' read as a bracket
        if hit and fam == "ar" and _ar_skip(text, act, row, hit[0], True):
            hit = None
        if hit:
            pos, line = hit
            out.append(fault("punctuation", row, act, line[:300], "a parenthesis is opened and never closed",
                             {"form": "unclosed", "at": pos}, "wording", meta=meta, cc=cc))
        elif _whole_unit(row) and _quotes_pair(text) and not ("((" in text and "))" in text):
            pos = stray_close(_clean(text))
            if pos is not None and (pos < 25 or _heading_line(text, pos)
                                    or re.search(r"(?i)\bnumer[io]\s+[\d), ]*$", text[max(0, pos - 40):pos])):
                pos = None
            if pos is not None and re.search(r"[\u0600-\u06FF]", text):
                seg = text[pos + 1:].split("\n")[0]
                pre = text[text.rfind("\n", 0, pos) + 1:pos]
                if re.match(r"\s*[\u0600-\u06FF][^()]*\)", seg) or re.search(r"ج ?ر|بموجب|المعدل|المضاف", pre[-120:]) \
                        or not re.search(r"[\u0600-\u06FF]", pre[-60:] + seg[:60]):
                    pos = None                          # ')xx)': an opener printed mirrored; an amendment note; a translation
                if pos is not None and fam == "ar" and re.search(r"[\u0600-\u06FF]", text) and re.search(r"(?:^|[\s\-–:؛،])\)[\u0621-\u064A][^()]*$", pre):
                    pos = None                          # ' )xx)': the opener of the same run printed mirrored
            if pos is not None and fam == "ar" and _ar_skip(text, act, row, pos, False):
                pos = None
            if pos is not None:
                line = _line_of(text, pos)
                if "|" not in line and "\t" not in line and not _bad_line(line, pack):
                    out.append(fault("punctuation", row, act, line[:300], "a parenthesis is closed that was never opened",
                                     {"form": "stray_close", "at": pos}, "wording", meta=meta, cc=cc))
    return out
