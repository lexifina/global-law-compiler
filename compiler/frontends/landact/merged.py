"""Merged parts (AST wave 2, F4): an article printed inside the article before it, and an operative part held
in one provision with its preamble. Scan-only readings: the adapter slices the source by line ranges, never by
these strings, and every label is kept as printed."""
import re


# 'Arto. 1.- Aprobar ...' (Nicaragua, Honduras): the article abbreviation the engine's vocabulary lacks.
ARTO = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*\s*)?)Arto\.?\s?(\d{1,3})(?=[.\-–:\s]|$)")
# 'Art. 4ª. Após as 22:00 horas ...' (br): the feminine ordinal sign printed for the masculine one, and
# 'Art..6º' with a doubled stop. Both read as 'Art. Nº' (same length, so the printed label is sliced as is).
ORD_FEM = re.compile(r"^(\s*(?:\*\*\s*)?Art\.?\s?\d{1,3})ª(?=[\s.\-–]|$)")
ORD_DOT = re.compile(r"^(\s*(?:\*\*\s*)?Art)\.\.(?=\d{1,3}[º°])")
# '## ARTÍCULO        8.    SANCIONES.' (co-ica 2020/72221): a printed run of spaces between the article word and
# its number, wider than the engine reads; collapsed in the scan only, the printed label kept.
SPACED = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*\s*)?)(ART[IÍ]CULO|Art[ií]culo|ARTIGO|Artigo|ARTICLE|Article|ARTIKEL|Artikel)"
                    r"(\s{4,})(\d{1,3})(?=[\s.:\-–]|$)")
# '## Článok 1' / 'Článok9' / 'ČLÁNOK II.' (Slovak, F5): the article word the engine's vocabulary lacks; read as
# its abbreviation 'Čl. N' in the scan only, the printed label kept. Not when the line goes on in lower case
# ('Článok 3 sa mení ...' is a sentence about an article), nor for the label printed again under its heading, nor
# once the numbering starts again at 1 (an attached document's own articles: 'Článok 1' after '## Čl. 4').
CLANOK = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*\s*)?)(?:Článok|ČLÁNOK|Clanok|CLANOK)\s?(\d{1,3}[a-z]?|[IVXLC]{1,6})(?=[.\s:\-–]|$)")
MD_CL = re.compile(r"^\s*#{1,6}\s*\**\s*Čl\.\s?(\d{1,3}|[IVXLC]{1,6})\b")
_ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def _value(x):
    """The number of an article label: '12', '12a', 'IV'; None when unreadable."""
    if x[:1].isdigit():
        return int(re.match(r"\d+", x)[0])
    v = [_ROMAN.get(ch) for ch in x.upper()]
    if not v or None in v:
        return None
    return sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))


# '<unit word> N-a' / '<unit word> N – a' alone on its line: an inserted article (Albanian 'Neni 39 – a').
SUFFIXED = re.compile(r"^\s*(?P<w>[^\W\d_]{2,14}\.?)\s{1,3}(?P<n>\d{1,3})\s?[-–—]\s?(?P<s>[^\W\d_]{1,2})\s*$")
MD_UNIT = re.compile(r"^#{1,6}\s+\**\s*(?P<w>[^\W\d_]{2,14}\.?)\s{1,3}(?P<n>\d{1,3})(?P<s>\s?[-–—]\s?[^\W\d_]{1,2})?"
                     r"\s*\**\s*(?:[.:\-–—]\s*\S.*)?$")


def prepare(scan, a, ords, classify_line):
    """Scan readings, before the ordinal pass, for article openers the generic scanner misses. Fills ords
    (line -> (printed label, number)) like the Portuguese ordinal reading; returns the scan."""
    seen, restart, last = 0, False, None    # Slovak article numbers read so far; numbering restarted (an attachment)
    for i, line in enumerate(scan):
        if line.strip() and not CLANOK.match(line):
            last = None
        if "rto" in line[:12] and (m := ARTO.match(line)):
            r = m[1] + "Art. " + m[2] + line[m.end():]
            c = classify_line(r)
            if c and c[:2] == ("art", m[2]):
                scan[i] = r
                ords[a + i] = (line[len(m[1]):m.end()].strip().rstrip("."), m[2])
        elif "\u00aa" in line[:16] and (m := ORD_FEM.match(line)):
            scan[i] = m[1] + "\u00ba" + line[m.end():]
        elif ".." in line[:8] and (m := ORD_DOT.match(line)):
            scan[i] = m[1] + ". " + line[m.end():]
        elif "LÁNOK" in line[:16].upper() and (m := CLANOK.match(line)):
            rest = line[m.end():].lstrip(" .:-–*")
            r = m[1] + "Čl. " + m[2] + line[m.end():]
            c = classify_line(r)
            n = _value(m[2])
            heading = line.lstrip().startswith("#")
            echo = not heading and last == ("Článok", n)     # the label printed again under its heading
            restart = restart or (not echo and n == 1 and seen > 0)
            if c and c[0] == "art" and not rest[:1].islower() and not echo and not restart:
                scan[i] = r
                ords[a + i] = (line[len(m[1]):m.end()].strip(), c[1])
                seen = max(seen, n or 0)
            last = ("Článok", n) if heading else None
        elif (m := MD_CL.match(line)) and (n := _value(m[1])) is not None:
            seen, last = max(seen, n), None              # the act's own '## Čl. N' headings
        elif (m := SPACED.match(line)):
            r = m[1] + m[2] + " " + m[4] + line[m.end():]
            c = classify_line(r)
            if c and c[:2] == ("art", m[4]):
                scan[i] = r
                ords[a + i] = (line[len(m[1]):m.end()].strip() + ("." if line[m.end():m.end() + 1] == "." else ""), m[4])
    return scan


def inserted(scan, a, ords):
    """After the ordinal pass, in a file whose articles are '## <word> N' headings: an article printed without
    its heading stays inside the article before it. Read it as a heading in the scan (the line ranges, never the
    text, are used), with its printed label:
    - '<word> N-a' alone on its line (mk-cair statute: 'Neni 39 – a', 'Neni 40-a' ... 'Neni 40-dh' between the
      '## Neni' headings): the heading unit word, the base number of the open article (N after '## <word> N' or
      an earlier 'N-x'), path art:N-a;
    - an ordinal opener the ordinal pass read ('Art. 4ª. Após ...' under '## Art. 3', br-itapoa), where every
      heading is echoed by its 'Art. Nº' body line: the next number after the open article, a number no heading
      holds.
    Both need at least three headings of that unit and a next line that does not open in lower case."""
    heads, nums = {}, set()
    for ln in scan:
        if (m := MD_UNIT.match(ln)) and not m["s"]:
            w = m["w"].rstrip(".").lower()
            heads[w] = heads.get(w, 0) + 1
    if not heads:
        return scan
    word, count = max(heads.items(), key=lambda kv: kv[1])
    if count < 3:
        return scan
    echo = 0
    for i, ln in enumerate(scan):
        if ln.startswith("#") and (m := MD_UNIT.match(ln)) and not m["s"] and m["w"].rstrip(".").lower() == word:
            nums.add(m["n"])
            nx = next((y for y in scan[i + 1:i + 4] if y.strip()), "")
            echo += bool(re.match(r"\s*(?:\*\*\s*)?" + re.escape(m["w"]) + r"\s?" + m["n"] + r"\s?[\u00ba\u00b0\u2070]", nx))
    cur = None
    for i, ln in enumerate(scan):
        if ln.startswith("#"):
            m = MD_UNIT.match(ln)
            cur = m["n"] if m and m["w"].rstrip(".").lower() == word and not m["s"] else None
            continue
        if cur is None:
            continue
        nxt = next((x.strip() for x in scan[i + 1:i + 4] if x.strip()), "")
        if (m := SUFFIXED.match(ln)) and m["w"].rstrip(".").lower() == word and m["n"] == cur:
            if not nxt or nxt[0].islower() or nxt.startswith("#"):
                continue
            scan[i] = "## " + ln.strip()
            ords[a + i] = (ln.strip(), m["n"] + "-" + m["s"].lower())
        elif (a + i) in ords and echo >= 3 and 2 * echo >= count and word == "art":
            n = ords[a + i][1]
            if n.isdigit() and int(n) == int(cur) + 1 and n not in nums:
                scan[i] = "## " + ln.lstrip()
                cur = n
    return scan


# The enacting verb of a resolution or decree, alone on its line after the recitals.
VERB = re.compile(r"(?:RESUELVE|RESUELVEN|DECRETA|DECRETAN|ACUERDA|ACUERDAN|ORDENA|DISPONE|HA\s+RESUELTO)\s*:?")
RECITAL = re.compile(r"(?:CONSIDERANDOS?|POR\s+TANTO|VISTOS?)\s*[:,]?", re.I)
SOLE = re.compile(r"((?:Art[ií]culo\s+)?(?:[ÚU]NICO|[ÚU]nico))\s*[.:—–-]+\s*(?=\S)")


def sole(lines, start):
    """A whole text whose recitals ('CONSIDERANDO', 'Por Tanto:') end in one enacting verb alone on its line
    ('RESUELVE'), followed by its single operative article 'ÚNICO: Aprobar ...' (Nicaraguan regional
    resolutions). The recitals are the preamble; the article runs to the end (the closing is cut later)."""
    verbs = [n for n in range(start, len(lines)) if VERB.fullmatch(lines[n].strip())]
    if len(verbs) != 1:
        return None
    v = verbs[0]
    if not any(RECITAL.fullmatch(lines[n].strip()) for n in range(start, v)):
        return None
    n = next((k for k in range(v + 1, len(lines)) if lines[k].strip()), None)
    m = SOLE.match(lines[n].strip()) if n is not None else None
    if not m or any(SOLE.match(lines[k].strip()) for k in range(n + 1, len(lines))):
        return None
    return [dict(path=['pre'], label_raw=None, context=[], a=start, b=n),
            dict(path=['art:unico'], label_raw=m[1], context=[], a=n, b=len(lines))]


# The last line of an amending provision that introduces new wording for a named unit of another act.
CUE = re.compile(r"(?:\b(?:amended|amending|replaced|substituted|inserted|added|adding|enacting|read|reads|worded)\b[^.;]{0,120}?\bas follows|"
                 r"(?:passa|passam) a (?:vigorar|viger) com a seguinte reda[çc][ãa]o|com a seguinte reda[çc][ãa]o|"
                 r"queda(?:n|r[áa]n?)? (?:as[ií]|redactad[oa]s? (?:as[ií]|de la siguiente (?:manera|forma)|"
                 r"en los siguientes t[ée]rminos))|el cual queda as[ií]|"
                 r"erh[äa]lt folgende Fassung|wird wie folgt gefasst|otrzymuj[eą] brzmienie|"
                 r"est (?:ainsi )?r[ée]dig[ée] (?:comme suit|ainsi)|est remplac[ée] par les dispositions suivantes|"
                 r"komt te luiden|ndryshohet si m[ë] posht[ë]|izteikt [šs][āa]d[āa] redakcij[āa]|"
                 r"\bzn[í]\s*:|изложить в следующей редакции|викласти в такій редакції)\s*[:\-–—]?\s*[\"“«„]?$", re.I)
TARGET = re.compile(r"(?:Art(?:igo|[ií]culo|icle|ikel|\.)?|arts?\.|artigos?|art[ií]culos?|§{1,2}|Sec(?:tion|s?\.)?|sections?|Neni|"
                    r"[ČC]lanak|[Čc]l\.|Regulation|Rule)\s*(\d{1,4}(?:[\-–.]\d{1,4})?[A-Za-z]?)", re.I)
LISTED = re.compile(r"[º°ª]?\s*(?:,\s*(?:(?:and|e|y|i|und|et|en|dhe)\s+)?|(?:and|e|y|i|und|et|en|dhe)\s+)"
                    r"(\d{1,4}(?:[\-–.]\d{1,4}|-[A-Z])?[A-Za-z]?)(?![\d/])")
_PROV = ("art:", "sec:", "par:", "reg:", "rule:")


def _num(path):
    return path[0].split(":", 1)[1].lower().rstrip(".") if path and path[0].startswith(_PROV) else None


def quoted(lines, chunks, country=""):
    """New wording of another act quoted after an amending instruction, printed with its own heading
    ('Art 1° - Fica alterado o Art. 2° da lei n° 094 ..., passando a vigorar com a seguinte redação:' then
    '## Art. 2' / 'Art. 2° - O Conselho ...'; '... amended to read as follows:' then '## Sec. 41-57.'), is
    content of the amending provision, not a provision of the act. Fold the next provision into the one
    before it only where that one ends with the instruction, names the unit by number, and the next is that
    unit (same unit kind, same context); a run of named units is folded while the numbers rise and none
    repeats, so the act's own next article (a repeated number) stays a provision. A first unit numbered as
    the amending provision's own successor is uncertain (the act's own next article could be meant): never
    folded. Portuguese acts are left to their certified replacement readers (series.py); Brazilian acts are
    read here after them (FX1: '## Art. 18' under 'O inciso II do artigo 18 ... passa a vigorar com a seguinte
    redação:' was a provision of the act)."""
    if country == "pt":
        return chunks
    out, i = [], 0
    while i < len(chunks):
        c = chunks[i]
        out.append(c)
        i += 1
        n0 = _num(c["path"])
        if n0 is None:
            continue
        # the instruction ends the provision; a heading line holds it only where the heading is the
        # provision's own first line ('## ARTÍCULO 1o. Modificar el artículo 12 ..., el cual queda así:')
        end = min(c["b"], len(lines), chunks[i]["a"] if i < len(chunks) else len(lines))   # ranges may share a line
        tail = [lines[k].strip() for k in range(end - 1, c["a"] - 1, -1) if lines[k].strip()][:2]
        own = lines[c["a"]].strip()
        if (not tail or (tail[0].startswith("#") and tail[0] != own)
                or not CUE.search(" ".join(t.lstrip("#").strip() for t in reversed(tail)))):
            continue
        body = "\n".join(lines[c["a"]:end])
        named = []
        for m in TARGET.finditer(body):
            named.append(m[1])
            k = m.end()
            while (x := LISTED.match(body, k)):      # 'arts. 2º, 3º e 4º', 'Sections 5 and 6'
                named.append(x[1])
                k = x.end()
        named = [x.lower().rstrip(".").replace("–", "-") for x in named]
        if not named:
            continue
        unit, folded = c["path"][0].split(":", 1)[0], []
        while i < len(chunks):
            q = chunks[i]
            n = _num(q["path"])
            if (n is None or q["path"][0].split(":", 1)[0] != unit or q.get("context") != c.get("context")
                    or n not in named or n in folded or (folded and not _rises(folded[-1], n))
                    or (not folded and n0.isdigit() and n == str(int(n0) + 1))
                    or (country == "br" and (n == n0 or not _BR_ALTER.search(" ".join(tail))))):
                break
            folded.append(n)
            out[-1] = dict(out[-1], b=q["b"])
            i += 1
    return out


# BR (FX1): only the new wording of an existing unit ('... passa a vigorar com a seguinte redação:') under another
# number folds; the same number and inserted units ('Fica criado o artigo 2ºA ...') stay with series.py's readers.
_BR_ALTER = re.compile(r"(?i)\b(?:passa(?:m|ndo)?|passar[aã]o?)\s+a\s+vigorar\b")


def _rises(a, b):
    try:
        return float(re.sub(r"[^\d.]", "", a.split("-")[0]) or 0) <= float(re.sub(r"[^\d.]", "", b.split("-")[0]) or 0)
    except ValueError:
        return False


# Lithuanian approval stamp of an attached document: 'PATVIRTINTA' and, on that line or the next lines,
# the approving act ('... tarybos 2021 m. lapkričio 17 d. sprendimu Nr. 1-1239').
STAMP_REF = re.compile(r"(?<![^\W\d_])(?:sprendim[ou]|nutarim[ou]|įsakym[ou]|potvarki[ou])\b.{0,80}?\bNr\.\s*([0-9A-Za-z\-/ĄČĘĖĮŠŲŪŽ]+)", re.I)
LT_VERB = re.compile(r"(?:n\s?u\s?s\s?p\s?r\s?e\s?n\s?d\s?[žz]\s?i\s?a|n\s?u\s?t\s?a\s?r\s?i\s?a|[įi]\s?s\s?a\s?k\s?a\s?u|t\s?v\s?i\s?r\s?t\s?i\s?n\s?u|p\s?a\s?k\s?e\s?i\s?[čc]\s?i\s?u|n\s?u\s?s\s?t\s?a\s?t\s?a\s?u|p\s?r\s?i\s?p\s?a\s?[žz]\s?[įi]\s?s\s?t\s?u|k\s?e\s?i\s?[čc]\s?i\s?u|[įi]\s?s\s?a\s?k\s?o\s?m\s?e|t\s?v\s?i\s?r\s?t\s?i\s?n\s?a\s?m\s?e|p\s?a\s?k\s?e\s?i\s?[čc]\s?i\s?a\s?m\s?e|n\s?u\s?s\s?t\s?a\s?t\s?o\s?m\s?e)\s*:", re.I)
LT_POINT = re.compile(r"^\s*\d{1,2}\.\s+[A-ZĄČĘĖĮŠŲŪŽ]")
# the approving act's number in a stamp, as printed: 'Nr. (1.3.E.)-TSE-117', 'Nr. (1.1)TS-314', 'Nr. VAS−22',
# 'Nr. V17 – 12', 'Nr.1-31'; and the act named in any case form ('sprendimas Nr.', 'įsakymas Nr.') or by date alone
# ('tarybos 2013 m. balandžio 25 d. Nr. K-119') (F14)
STAMP_NO = re.compile(r"\bNr\.?\s*((?:\(\s*[\w.]+\s*\)\s*[-–—−]?\s*)?[^\W_][\w.\-–—−/()]*"
                      r"(?:\s*[-–—−]\s*[\w.()]+|(?<=[-–—−])\s+\d[\w.()]*)*)")
STAMP_ACT = re.compile(r"(?<![^\W\d_])(?:sprendim(?:[ou]|as)|nutarim(?:[ou]|as)|įsakym(?:[ou]|as)|potvarki(?:[ou]|s)|"
                       r"\d\s*d\.)\s.{0,80}?\bNr\.", re.I)
_REPEAL = re.compile(r"netekusi\w*\s+galios|neteko\s+galios|panaikint\w*", re.I)


def _no(x):
    x = re.sub(r"[–—−]", "-", re.sub(r"\s+", "", x)).upper()
    x = x.rstrip(".,;:")
    if x.endswith(")") and x.count("(") < x.count(")"):
        x = x[:-1].rstrip(".,;:")
    return re.sub(r"\(E\)$", "", x)


def _own_no(block, num):
    """The stamp names the act's own number, printed another way: spaced dashes ('Nr. V17 – 12' for V17-12), a minus
    sign, the front matter's '(E)' mark ('T-181 (E)'), or without its register prefix ('Nr. 1105' for 1-1105,
    'Nr. 17E-158' for V17E-158)."""
    o = _no(num)
    for m in STAMP_NO.finditer(block):
        x = _no(m[1])
        if not re.search(r"\d", x):
            continue
        if x == o or len(x) >= 3 and o.endswith(x) and (o[-len(x) - 1] == "-" or "-" in x):
            return True
    # the number without 'Nr.' after the act's name ('sprendimu T2-58')
    return bool(re.search(r"(?<![^\W\d_])(?:sprendim|nutarim|įsakym|potvarki)\w*\s+" + re.escape(num.strip())
                          + r"(?![\w\-–])", block, re.I))


_STAMP_BY = re.compile(r"(?:tarybos|Vyriausybės|direktoriaus|ministro|mero|valdybos|viršininko|pirmininko|komisijos|"
                       r"tarnybos|inspekcijos|vadovo|seniūno)\s*$", re.I)


def _stamp_word(t):
    """The stamp's word alone on its line in any letter case ('PatvirtintA', 'PATVIRTINta', 'patvirtinta'), or
    misprinted in capitals by a letter or two ('PAVIRTINTA', 'TVIRTINTA', 'PATVIRTINA') (F14)."""
    x = t.lower().rstrip(":")                     # ('Pritarta:')
    if x in ("patvirtinta", "pritarta") or len(x) <= 45 and re.fullmatch(r"(?:[^\W\d_]+\s+){1,3}patvirtinta", x):
        return True                                  # ('Forma patvirtinta', 'Blanko privalomoji forma patvirtinta')
    if not t.isupper() or not 8 <= len(x) <= 13 or not x.endswith("a"):
        return False
    prev = list(range(len("patvirtinta") + 1))     # edit distance to 'patvirtinta', at most two
    for i, ch in enumerate(x, 1):
        cur = [i]
        for j, ch2 in enumerate("patvirtinta", 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ch != ch2)))
        prev = cur
    return prev[-1] <= 2


_TITLE = re.compile(r"^[^\Wa-ząčęėįšųūž\d_]{2,}(?:[\s,–\-„“\"]+[^\Wa-ząčęėįšųūž\d_]{2,}){1,}[\s,]*$")


def _unstamped(lines, body):
    """A document the act attaches ('Pritarti bendradarbiavimo sutarčiai ... (pridedama)'), printed after the act's
    signer line without a stamp: its title in capitals on one of its first three lines ('NVO VAIKAMS KONFEDERACIJOS
    IR' / 'ŠIRVINTŲ RAJONO SAVIVALDYBĖS BENDRADARBIAVIMO SUTARTIS'), at least eight lines of text. The line where it
    starts, else None (F14)."""
    ops = next((j for j, k in enumerate(body) if _operative(lines[k])), None)
    if ops is None:
        return None
    for j in range(ops + 1, len(body)):
        if not LT_SIGNER.fullmatch(lines[body[j]].strip()):
            continue
        if not re.search(r"(?i)\(pridedam\w*\)|\bpridedam(?:a|as|i|ą|us|os)\b",
                         " ".join(lines[k] for k in body[ops:j])):
            return None
        rest = body[j + 1:]
        while rest and (LT_SIGNER.fullmatch(lines[rest[0]].strip()) or LT_OFFICE_TAIL.fullmatch(lines[rest[0]].strip())
                        or LT_OFFICE_CONT.fullmatch(lines[rest[0]].strip())):
            rest = rest[1:]                          # (more signers, an office's last words)
        if len(rest) < 8:
            return None
        if not any(_TITLE.match(lines[k].strip()) and len(lines[k].strip()) >= 12 for k in rest[:3]):
            return None
        if any(_stamp_word(lines[k].strip()) or re.match(r"(?i)\s*(?:parengė|suderinta|vizuoja)", lines[k])
               for k in rest[:3]):
            return None
        return rest[0]
    return None


def _bare_stamp(lines, body, j, num):
    """A stamp printed without its word 'PATVIRTINTA' on the first line after the act's signer line: the approving
    body in the genitive, on up to three lines ('Kretingos rajono savivaldybės tarybos'; 'Narkotikų, tabako ir alkoholio
    kontrolės' / 'departamento direktoriaus'), then the date and the act approving 'by' number ('2009 m. birželio 30 d.
    sprendimu Nr. T2-194'); not an appendix head ('... sprendimo Nr. 5' / '1 priedas') (F14)."""
    if not j or not LT_SIGNER.fullmatch(lines[body[j - 1]].strip()):
        return False
    head = body[j:j + 3]
    if not any(_STAMP_BY.search(lines[x].strip()) for x in head) or len(lines[body[j]].strip()) > 120:
        return False
    if any(LT_SIGNER.fullmatch(lines[x].strip()) or LT_POINT.match(lines[x]) for x in head):
        return False
    nxt = body[j:j + 5]
    if not re.search(r"[^\W\d_]{3}", lines[body[j]]) or any(
            _stamp_word(lines[x].strip()) or re.search(r"(?i)patvirtint|pritart", lines[x]) for x in nxt):
        return False                                 # (a worded stamp follows: it opens the document itself)
    return bool(re.search(r"(?<![^\W\d_])(?:sprendimu|nutarimu|įsakymu|potvarkiu)\b.{0,80}?\bNr\.",
                          " ".join(lines[x].strip() for x in nxt), re.I)
                and not any(LT_APP.match(lines[x].strip()) for x in nxt))


def _signed_stamp(lines, body, j, block):
    """A stamp naming another act by number ('PATVIRTINTA ... 2007 m. ... sprendimu Nr. T-913': the document approved
    earlier, printed again as this act amends it) right after the act's signer line (among the eight lines before
    it, no numbered point between); not where the act's own text names that number as repealed ('Pripažinti
    netekusiu galios ... sprendimą Nr. 1-212')."""
    if lines[body[j]].strip().lower().startswith("pritart") or len(body) - j < 9:
        return False          # (an endorsement note closing statutes, 'PRITARTA ... protokoliniu nutarimu': no document)
    m = STAMP_ACT.search(block)
    n = m and STAMP_NO.search(block, m.end() - 3)
    near = body[max(0, j - 8):j]
    sig = [x for x in near if LT_SIGNER.fullmatch(lines[x].strip())]
    if not m or not sig or any(LT_POINT.match(lines[x]) for x in near if x > sig[-1]):
        return False
    if not n or not re.search(r"\d", n[1]):
        # the number left blank in a dated stamp ('2008 m. sausio 24 d. / sprendimu Nr.' / title): not a model form's
        # stamp ('20__ m. ____ d. sprendimu Nr. ____')
        return bool(re.search(r"\b\d{4}\s*m\.", block[:m.end()]) and "__" not in block)
    x = _no(n[1])
    for k in body[:j]:
        t = lines[k]
        if "Nr" in t and _REPEAL.search(t) and any(_no(y[1]) == x for y in STAMP_NO.finditer(t)):
            return False
    return True


# after the act's signer block: matter that is no document of its own (an endorsement, the publisher's list of
# amendments, a repealed attachment's stub 'Patvirtinta. Neteko galios nuo 2020-09-02')
_NOT_DOC = re.compile(r"(?:priedų\s+)?pakeitimai\b|suderinta\b|pritarta\b|parengė|vizuoja|rengėjas|.{0,60}neteko\s+galios",
                      re.I)
LT_APP_WIDE = re.compile(r"^\s*(?:(?:[^\d\n]{0,160}\s)?(\d{1,4})\s+(?:priedas|Priedas|PRIEDAS)|"
                         r"(?:priedas|Priedas|PRIEDAS)\s+Nr\.\s*(\d{1,4}))\s*$")


def _caps_title(t):
    letters = [ch for ch in t if ch.isalpha()]
    return len(t) >= 12 and len(letters) >= 8 and sum(ch.isupper() for ch in letters) >= 0.9 * len(letters)


def _signer_at(lines, body, j):
    """body[j] opens the act's signer block: a signer line, or an office printed on two lines ('Direktorius' /
    'vidaus tarnybos generolas      Vardas Pavardė')."""
    t = lines[body[j]].strip()
    if LT_SIGNER.fullmatch(t):
        return True
    return bool(j + 1 < len(body) and LT_OFFICE_HEAD.fullmatch(t) and len(t) <= 120
                and LT_OFFICE_TAIL.fullmatch(lines[body[j + 1]].strip()))


def _signer_end(lines, body, j):
    """The body position after the signer block opening at body[j]: signer lines, an office's two lines, the rule
    under them."""
    k = j
    while k < len(body):
        t = lines[body[k]].strip()
        nxt = lines[body[k + 1]].strip() if k + 1 < len(body) else ""
        if (LT_SIGNER.fullmatch(t) or k > j and (LT_OFFICE_TAIL.fullmatch(t) or LT_OFFICE_CONT.fullmatch(t))
                or k > j and re.fullmatch(r"[_\-–—]{3,}", t)
                or (LT_SIGNER.fullmatch(nxt) or LT_OFFICE_TAIL.fullmatch(nxt))
                and (_office_head(t) or LT_OFFICE_HEAD.fullmatch(t)
                     or len(t) <= 60 and t[:1].isupper() and not re.search(r"\d|[.;:!?]$", t))):
            k += 1
            continue
        break
    return k


def _signed_head(lines, body, stop, num=""):
    """A document the act attaches printed right after its signer block, without a stamp the stamp rules read
    ('Patvirtinta  Lietuvos Respublikos Vyriausybės' / '2002 m. ... nutarimu Nr. 1890'; '... nuostatų priedas' /
    title; 'Forma patvirtinta ...'; '... nutarimo Nr. 52' / '1171 priedas'): (its first line, its appendix head line
    or None), else None. Required: operative words before the first signer line; at least eight lines after the
    block before stop; not an endorsement, amendment list or repealed stub; within its first six lines an appendix
    head, a stamp, a title in capitals or a chapter line (FX1d, V11 class A)."""
    ops = next((j for j, k in enumerate(body) if _operative(lines[k])), None)
    if ops is None:
        return None
    for j in range(ops + 1, len(body)):
        if body[j] >= stop:
            return None
        if not _signer_at(lines, body, j):
            continue
        k = _signer_end(lines, body, j)
        rest = [x for x in body[k:] if x < stop]
        if len(rest) < 8 or _NOT_DOC.match(lines[rest[0]].strip()) or LT_POINT.match(lines[rest[0]]):
            return None
        # a stamp: only one naming the act's own number (as the edition: '... nutarimo Nr. 307 redakcija'); any other
        # head: the act attaching it ('(pridedama)') or that number; never a number the act repeals (F14 controls)
        block = " ".join(lines[x].strip() for x in rest[:9])
        own = _own_no(block, num) if num else bool(STAMP_REF.search(block))   # (no number known: as F14 reads stamps)
        attach = own or re.search(r"(?i)\(pridedam\w*\)|\bpridedam(?:a|as|i|ą|us|os)\b",
                                  " ".join(lines[x] for x in body[ops:j]))
        for y in STAMP_NO.finditer(block):          # (the act repeals the act the stamp names: no document)
            if re.search(r"\d", y[1]) and any("Nr" in lines[x] and _REPEAL.search(lines[x])
                                              and any(_no(z[1]) == _no(y[1]) for z in STAMP_NO.finditer(lines[x]))
                                              for x in body[:j]):
                return None
        for x in rest[:6]:
            t = lines[x].strip()
            if _stamp_word(t) or re.match(r"(?:PATVIRTINTA|PRITARTA|Patvirtinta\s|(?:[^\W\d_]+\s+){1,3}patvirtint[ai]\b)", t):
                return (rest[0], None) if own else None
            if not attach:
                continue
            if LT_APP_WIDE.match(t) or len(t) <= 160 and LT_APP_PLAIN.match(t):
                return rest[0], x
            if _caps_title(t) or re.match(r"[IVXL]+\s+SKYRIUS\b", t):
                return rest[0], None
        return None
    return None


def _signed_apps(lines, top, k, stop):
    """The appendices printed after the signer from line top (head line k) to stop, split at each later head whose
    number rises ('1 priedas', '4 priedas', '5 priedas': only those the act lays out anew are printed): rows as
    _appendices reads them (FX1d)."""
    m = LT_APP_WIDE.match(lines[k].strip())
    heads, n, floor = [(top, k)], int(m[1] or m[2]) if m else None, k
    for x in range(k + 1, stop):
        m = LT_APP_WIDE.match(lines[x].strip())
        if m and n is not None and int(m[1] or m[2]) > n:
            heads.append((_app_head(lines, x, floor), x))
            n, floor = int(m[1] or m[2]), x
    rows = []
    for i, ((a, at), b) in enumerate(zip(heads, [h[0] for h in heads[1:]] + [stop]), 1):
        lm = re.search(r"(?:\d{1,4}\s+)?(?:priedas|Priedas|PRIEDAS)(?:\s+Nr\.\s*\d{1,4})?", lines[at])
        lab = lm[0] if lm else lines[at].strip()
        read = _lt_read(lines, at, b)
        if read and read[0]:
            rows.extend(_lt_rows(*read, b, ["ann:p%d" % i], label=lab))
        else:
            rows.append(dict(path=["ann:p%d" % i], label_raw=lab, context=[], a=a, b=b))
    return rows


def attached(lines, chunks, whole, fm):
    """Documents a Lithuanian decision, order or resolution approves ('Patvirtinti ... nuostatus
    (pridedama)') are printed after its signer, each under an approval stamp: 'PATVIRTINTA' / '... tarybos'
    / '2021 m. lapkričio 17 d.' / 'sprendimu Nr. 1-1239'. They were held inside the decision's provision.
    Each stamped document becomes an annex [stamp, next stamp or end); chunks inside them are folded in.
    Required: the stamp names an approving act by number (the act's own number where the front matter has
    one, printed any way: _own_no; another act's, or none in a dated stamp, right after the act's signer line:
    _signed_stamp), and operative words (the enacting verb or a numbered point) precede it. The stamp's word may be
    misprinted or left out (_stamp_word, _bare_stamp); without stamp or appendix head, a document the act attaches
    is read after its signer line (_unstamped) (F14)."""
    if not chunks:
        return chunks, whole
    start = chunks[0]["a"]
    num = str((fm or {}).get("number") or "").strip() if isinstance(fm, dict) else ""
    body = [k for k in range(start, len(lines)) if lines[k].strip()]
    stamps = []
    for j, k in enumerate(body):
        t = lines[k].strip()
        if not (t.startswith(("PATVIRTINTA", "PRITARTA")) or _stamp_word(t)
                or t.startswith(("Patvirtinta ", "Pritarta ")) and STAMP_REF.search(t)
                or _bare_stamp(lines, body, j, num)):
            continue          # (a council endorses the statutes of its school or agency: 'PRITARTA ... sprendimu Nr.')
        if not any(_operative(lines[x]) for x in body[:j]):
            continue          # (the stamp line in any letter case alone: 'PatvirtintA', 'PATVIRTINta', F14)
        block = " ".join(lines[x].strip() for x in body[j:j + 7])
        own = re.escape(num).replace("\\-", "[-–—]")      # 'Nr. TS–29' for TS-29
        long = " ".join(lines[x].strip() for x in body[j:j + 9])   # (an approving office named over five lines)
        if (STAMP_REF.search(block) and (not num or re.search(r"\bNr\.\s*" + own + r"(?![0-9A-Za-z])", block))
                or num and _own_no(long, num) or _signed_stamp(lines, body, j, long)):
            # the own number, also as the edition ('... sprendimo Nr. T1-78 redakcija'); the stamp's document opens
            # at its appendix number printed above it ('1 priedas' / 'PATVIRTINTA ...')
            stamps.append(body[j - 1] if j and LT_APP.match(lines[body[j - 1]].strip()) else k)
    if not stamps:
        res = _appendices(lines, chunks, whole, body)
        if (t0 := _unstamped(lines, body)) is None:
            sh = _signed_head(lines, body, len(lines), num) if res[0] is chunks else None
            if sh is None:
                return res
            if sh[1] is not None:              # appendices printed after the signer (FX1d)
                top = sh[0]
                out = [dict(c, b=top) if c["b"] > top else c for c in chunks if c["a"] < top]
                return out + _signed_apps(lines, top, sh[1], len(lines)), False
            t0 = sh[0]                         # a document printed after the signer, unstamped (FX1d)
        if res[0] is not chunks:      # appendices after it: the document stands before the first, reads in points;
            app = lambda c: c.get("parent_attachment") or str((c.get("path") or [""])[0]).startswith("ann")
            end = max((c["b"] for c in res[0] if not app(c)), default=0)       # the appendices stay as read
            if not t0 < end or _lt_read(lines, t0, end) is None:
                return res
            out = [dict(c, b=t0) if c["b"] > t0 else c for c in res[0] if not app(c) and c["a"] < t0]
            out += lt_parts(lines, t0, end, "ann:1") or [dict(path=["ann:1"], label_raw=None, context=[], a=t0, b=end)]
            return out + [c for c in res[0] if app(c)], False
        stamps = [t0]
    # stamps printed one above the other ('Forma patvirtinta ... įsakymu Nr. A1-104' / 'PATVIRTINTA ... sprendimu Nr.
    # 1-58'): one head; a stamp at most six lines below the one before opens no document of its own (F14)
    pos = {k: j for j, k in enumerate(body)}
    stamps = [k for i, k in enumerate(stamps) if not i or pos.get(k, 0) - pos.get(stamps[i - 1], 0) > 6
              or lines[stamps[i - 1]].strip().lower().startswith("pritart")]   # (a school council's endorsement
    #                                                                          closing the statutes before: kept)
    # a document or appendices printed after the act's signer block before the first stamp ('Patvirtinta  Lietuvos
    # Respublikos Vyriausybės' with its act on the next lines; '... nutarimo Nr. 52' / '1 priedas'): open there (FX1d)
    pre, first = [], stamps[0]
    sh = _signed_head(lines, body, stamps[0], num)
    if sh is not None and pos.get(stamps[0], 0) - pos.get(sh[0], 0) > 6:
        if sh[1] is not None:
            pre, first = _signed_apps(lines, sh[0], sh[1], stamps[0]), sh[0]
        else:
            stamps.insert(0, sh[0])
            first = sh[0]
    out = []
    for c in chunks:
        if c["a"] >= first:
            continue
        out.append(dict(c, b=first) if c["b"] > first else c)
    out.extend(pre)
    for n, (s, e) in enumerate(zip(stamps, stamps[1:] + [len(lines)]), 1):
        out.extend(lt_parts(lines, s, e, "ann:%d" % n)
                   or [dict(path=["ann:%d" % n], label_raw=None, context=[], a=s, b=e)])
    return out, False


# The signer block at the end of a Lithuanian decision, order or resolution: one line per signer, office then a
# wide gap then the name ('Mero pavaduotojas      Tomas Gulbinas', 'Ministras Pirmininkas      Vardas Pavardė').
_LT_OFFICE = (r"(?:mer[eė]s?|meras|pavaduotoj(?:as|a)|ministr\w*|Pirminink\w*|direktor(?:ius|ė)|"
              r"viršinink(?:as|ė)|seniūn(?:as|ė)|vadov(?:as|ė)|Prezident(?:as|ė)|sekretori(?:us|ė)|valdytoj(?:as|a)|"
              r"komisar(?:as|ė)|kontrolier(?:ius|ė)|prokuror(?:as|ė))")
_LT_NAME = (r"(?:[A-ZĄČĘĖĮŠŲŪŽ][a-ząčęėįšųūž]+(?:[ -][A-ZĄČĘĖĮŠŲŪŽ][a-ząčęėįšųūž]+){1,3}"
            r"|[A-ZĄČĘĖĮŠŲŪŽ]{2,}(?:[ -][A-ZĄČĘĖĮŠŲŪŽ]{2,}){0,3})")   # (or in capitals: 'ALGIRDAS BRAZAUSKAS', F14)
LT_SIGNER = re.compile(r"(?=.{0,80}\b" + _LT_OFFICE + r")[A-ZĄČĘĖĮŠŲŪŽ][^\d]{2,90}?\s{3,}" + _LT_NAME, re.I)
# an office printed on two lines ('Energetikos ministras,' / 'laikinai einantis ekonomikos ir inovacijų ministro pareigas
# Žygimantas Vaičiūnas'; 'Aplinkos ministras, pavaduojantis' / 'žemės ūkio ministrą      Valentinas Mazuronis'): the
# second holds the wide gap and the name, the first the office; or its last words alone on the next line
# ('Direktoriaus pavaduotoja,      Violeta Latvienė' / 'pavaduojanti direktorių') (F10)
LT_OFFICE_HEAD = re.compile(r"(?=.{0,100}\b" + _LT_OFFICE + r")[A-ZĄČĘĖĮŠŲŪŽ][^\d]{2,118}(?<![.;:!?])", re.I)
LT_OFFICE_TAIL = re.compile(r"[^\W\d][^\d]{1,120}?\s{3,}" + _LT_NAME, re.I)
LT_OFFICE_CONT = re.compile(r"(?:laikinai\s+)?(?:einant|pavaduojant)\w*\s[^\d]{2,80}", re.I)


def _office_head(t):
    """A line that opens an office printed on two lines: the office, ending with a comma or with 'pavaduojantis' /
    'einantis', or short; no signer line itself."""
    return bool(LT_OFFICE_HEAD.fullmatch(t) and not LT_SIGNER.fullmatch(t)
                and (t.endswith(",") or re.search(r"(?:pavaduojant|einant)\w*$", t, re.I) or len(t) <= 60))


def lt_signer(A, r):
    """Byte offset where the trailing signer lines of a Lithuanian act's provision start, or None. Only
    whole lines at the very end of the provision, each an office and a name set apart by a wide gap; an office may
    run over two lines, the first ending with a comma ('Aplinkos ministras,' / 'pavaduojantis ... ministrą   Name')."""
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    rows, pos = [], s0
    for ln in text.split("\n"):
        rows.append((pos, ln))
        pos += len(ln.encode("utf-8")) + 1
    # an agreement or endorsement note at the end ('SUDERINTA' / 'Lietuvos statistikos departamento' / '2015 m.
    # lapkričio 24 d. raštu Nr. SD-857'; 'PRITARTA' / 'Mokyklos tarybos 2011-11-22 posėdžio' / 'protokoliniu nutarimu'),
    # at most eight lines: closing, from the signer above it where there is one (F14)
    tail = [i for i, (p, ln) in enumerate(rows) if ln.strip()][-8:]
    agree = next((i for i in tail if rows[i][1].strip().lower().rstrip(":").strip() in ("suderinta", "pritarta")), None)
    note = None
    if agree is not None and re.search(r"(?i)protokol|nutarim|posėdž|raštu|sprendim|įsakym",
                                       " ".join(ln for _, ln in rows[agree:])):
        note, rows = rows[agree][0], rows[:agree]
    cut, rule, pending, cont, opt = None, False, None, None, False
    nz = [(p, ln.strip()) for p, ln in rows if ln.strip()]
    above = {nz[i][0]: nz[i - 1][1] for i in range(1, len(nz))}
    for p, ln in reversed(rows):
        t = ln.strip()
        if not t:
            continue
        if opt:                                      # the office's first line above a signer line ('Energetikos
            opt = False                              # ministras,' / 'laikinai einantis ... pareigas   Name')
            if _office_head(t):
                cut = p
                continue
            # its first words alone between two signers ('Laikinai einantis' / 'teisingumo ministro pareigas   Name';
            # 'VALDYMO REFORMŲ IR' / 'SAVIVALDYBIŲ REIKALŲ MINISTRAS   NAME') (F14)
            if (len(t) <= 60 and not re.search(r"\d|[.;:!?]$", t) and t[:1].isupper()
                    and LT_SIGNER.fullmatch(above.get(p, ""))):
                cut = p
                continue
        if pending is not None:                      # an office on two lines: its first line holds the office
            if LT_OFFICE_HEAD.fullmatch(t) and not LT_SIGNER.fullmatch(t):
                cut, pending = p, None
                continue
            break                                    # (a second line without it stays text)
        if cont is not None:                         # the office's last words alone after the signer's line
            if not LT_SIGNER.fullmatch(t):
                break
            cut, cont, opt = p, None, True
            continue
        if LT_SIGNER.fullmatch(t):
            cut, opt = p, True
            continue
        if LT_OFFICE_TAIL.fullmatch(t):
            pending = p
            continue
        if cut is None and LT_OFFICE_CONT.fullmatch(t):
            cont = p
            continue
        if cut is None and not rule and re.fullmatch(r"[_\-–—]{3,}|part_[0-9a-f]{32}_end", t):
            rule = True                              # the rule printed under the signer ('______________'), or the
            #                                          export's part end mark (F14)
            continue
        break
    if cut is None:
        cut = note
    if cut is None or not A[s0:cut].strip():
        return None
    return cut


LT_TOP = re.compile(r"\s*(\d{1,2})\.\s+\S")
LT_FIRST = re.compile(r"\s*(?:1\.\s+)?(?:Pakeičiu|Tvirtinu|Patvirtinu|Nustatau|Įsakau|Pripažįstu|Skiriu|Pavedu|Įpareigoju|"
                      r"Leidžiu|Panaikinu|Papildau|Keičiu|Ištaisau|Nurodau|Įgalioju|Atšaukiu|Sudarau|Steigiu|"
                      # an order of one officer more ('1. Teikiu ...') or of two signing together ('1. P a k e i č i a m e')
                      r"Teikiu|Suteikiu|Paskiriu|Įtraukiu|Išbraukiu|Patikslinu|"
                      r"Pakeičiame|Tvirtiname|Patvirtiname|Nustatome|Įsakome|Pripažįstame|Skiriame|Pavedame|Įpareigojame|"
                      r"Leidžiame|Panaikiname|Papildome|Keičiame|Ištaisome|Nurodome|Įgaliojame|Atšaukiame|Sudarome|"
                      r"Steigiame|Teikiame|Suteikiame|Paskiriame|Įtraukiame|Išbraukiame|Patiksliname)\b")
# a verb printed with its letters spaced ('1. P a k e i č i u', 'K e i č i u'): read joined (F5)
_SPACED_WORD = re.compile(r"^(\s*(?:1\.\s+)?)((?:[^\W\d_] ){3,}[^\W\d_])(?=[\s,:]|$)")


_FIRST_ANY = re.compile(LT_FIRST.pattern, re.I)


def _despace(line):
    m = _SPACED_WORD.match(line)
    return m[1] + m[2].replace(" ", "") + line[m.end():] if m else line


def _first(line):
    """A first operative line: an unspaced verb, or a spaced one in either case ('t v i r t i n u ... (pridedama).'
    after 'Vadovaudamasis ...,': the verb inside the enacting sentence)."""
    return bool(LT_FIRST.match(line) or _SPACED_WORD.match(line) and _FIRST_ANY.match(_despace(line)))
# the same verbs printed spaced ('P a k e i č i u'): an operative head the preamble must not hold
LT_SPACED_FIRST = re.compile(r"\s*(?:P\s?a\s?k\s?e\s?i\s?č\s?i\s?u|T\s?v\s?i\s?r\s?t\s?i\s?n\s?u|P\s?a\s?t\s?v\s?i\s?r\s?t\s?i\s?n\s?u|N\s?u\s?s\s?t\s?a\s?t\s?a\s?u|Į\s?s\s?a\s?k\s?a\s?u|P\s?r\s?i\s?p\s?a\s?ž\s?į\s?s\s?t\s?u|S\s?k\s?i\s?r\s?i\s?u|P\s?a\s?v\s?e\s?d\s?u|Į\s?p\s?a\s?r\s?e\s?i\s?g\s?o\s?j\s?u|L\s?e\s?i\s?d\s?ž\s?i\s?u|P\s?a\s?n\s?a\s?i\s?k\s?i\s?n\s?u|P\s?a\s?p\s?i\s?l\s?d\s?a\s?u)\b", re.I)


def _quoted_before(lines, a, b):
    """A quotation opened before line b and still open there (amended text quoted before the verb). A title line that
    opens with the quoted title of the act it amends ('„branduolinės ... NUTRAUKIMAS“ PATVIRTINIMO“ PAKEITIMO') closes
    its quotation before the verb: lines opening with „ count only while more „ than “ are printed before b."""
    starts = [lines[k].lstrip()[:1] for k in range(a, b) if lines[k].lstrip().startswith(("„", "“", '"'))]
    if not starts:
        return False
    if any(x != "„" for x in starts):
        return True
    t = "\n".join(lines[a:b])
    return t.count("„") > t.count("“")


def lt_decision(lines, chunks):
    """The decision text of a Lithuanian decision, order or resolution held as one provision: the title block
    and the preamble run to the enacting verb ('... taryba nusprendžia:', 'Vyriausybė n u t a r i a:',
    'į s a k a u:'); the numbered points after it ('1. Patvirtinti ...', '2. Pripažinti ...') are the
    provisions (pt:N), sub-points ('1.1.') stay in their point; an unnumbered operative text after the verb
    stays one provision after the preamble. Required: a verb line with no quotation opened before it; points open right after it and run
    1, 2, 3 ... without a gap."""
    if not chunks or chunks[0]["path"] != ["text"]:
        return chunks
    c = chunks[0]
    a, b = c["a"], c["b"]
    verbs = [k for k in range(a, b) if LT_VERB.search(lines[k])]
    if verbs:
        if _quoted_before(lines, a, verbs[0]):
            return chunks
        v = verbs[0]      # later verb lines belong to quoted or amended text inside the operative part
        rest = [k for k in range(v + 1, b) if lines[k].strip()]
    else:
        # an order whose first point carries its verb ('1. Pakeičiu ... išdėstau taip:', 'Tvirtinu ...')
        first = next((k for k in range(a, b) if _first(lines[k])), None)
        if first is None:
            return _lt_inline(lines, chunks)
        if _quoted_before(lines, a, first) or any(LT_SPACED_FIRST.match(lines[k]) for k in range(a, first)):
            return chunks
        rest = [k for k in range(first, b) if lines[k].strip()]
    if not rest:
        return chunks
    if not (m := LT_TOP.match(lines[rest[0]])) or m[1] != "1":
        # one unnumbered operative text after the verb ('Pakeisti ... nuostatus ...'): preamble + that text
        return [dict(c, path=["pre"], label_raw=None, b=rest[0]), dict(c, a=rest[0])] + chunks[1:]
    points, want = [], 1
    for k in rest:
        m = LT_TOP.match(lines[k])
        if m and m[1] == str(want):
            points.append(k)
            want += 1
    out = [dict(c, path=["pre"], label_raw=None, b=points[0])]
    for n, (s, e) in enumerate(zip(points, points[1:] + [b]), 1):
        out.append(dict(path=["pt:%d" % n], label_raw="%d." % n, context=[], a=s, b=e))
    return out + chunks[1:]


# Slovak attachments: 'Príloha č. 1 k VZN č. 18/2024', 'PRÍLOHA č. 2' alone on its line, after the act's text.
SK_ANN = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:Príloha|PRÍLOHA|Priloha|PRILOHA|Příloha|PŘÍLOHA)\s*(?:č\.|c\.|číslo|č)?\s*(\d{1,2}|[lI](?!\w))\b\.?\s*(.*?)\s*(?:\*\*)?\s*$")
SK_TO = re.compile(r"(?:k|ku)\s+(?:VZN|všeobecne|nariadeniu|uzneseniu)", re.I)


# the one attachment of an act printed without a number ('Príloha' alone on its line, '## Príloha')
SK_ANN_ALONE = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:Príloha|PRÍLOHA|Příloha|PŘÍLOHA)\s*(?:\*\*)?\s*$")


def _sk_no(x):
    return 1 if x in ("l", "I") else int(x)         # 'Príloha č. l': the figure 1 read as a letter (OCR)


def sk_heads(lines, start):
    """Line indexes of the attachment heads of a Slovak act, numbered 1, 2, ... in order: the head alone on
    its line or followed only by 'k VZN ...'; a list of attachments (a head followed by another head) and
    titled list entries ('Príloha č. 1     Tlačivo ...') are no heads; the act must have text before. 'Príloha č. l'
    (OCR) reads 1, 'Příloha' as 'Príloha'; the one attachment may be printed 'Príloha' alone, without a number."""
    heads = []
    for k in range(start, len(lines)):
        m = SK_ANN.match(lines[k])
        if not m or (m[2] and not SK_TO.match(m[2])):
            continue
        nxt = next((x for x in lines[k + 1:k + 4] if x.strip()), "")
        if SK_ANN.match(nxt):
            continue
        heads.append((k, _sk_no(m[1])))
    if not heads:                                # one attachment without a number, after the act's text
        alone = [k for k in range(start, len(lines)) if SK_ANN_ALONE.match(lines[k])]
        if len(alone) == 1 and not SK_ANN.match(next((x for x in lines[alone[0] + 1:alone[0] + 4] if x.strip()), "")):
            heads = [(alone[0], 1)]
    if not heads or heads[0][1] != 1:
        return []
    out = [heads[0]]
    for k, n in heads[1:]:
        if n == out[-1][1] + 1:
            out.append((k, n))
    if not any(lines[x].strip() for x in range(start, out[0][0])):
        return []
    return out


def sk_attached(lines, chunks, heads):
    """The act's chunks end at its first attachment head; each attachment is an annex up to the next head."""
    p0 = heads[0][0]
    out = []
    for c in chunks:
        if c["a"] >= p0:
            continue
        out.append(dict(c, b=p0) if c["b"] > p0 else c)
    starts = [k for k, _ in heads]
    for (k, n), e in zip(heads, starts[1:] + [len(lines)]):
        if SK_ANN_ALONE.match(lines[k]):          # an unnumbered head: counted, as the shared reading, its word the label
            out.append(dict(path=["ann:c1"], label_raw=lines[k].strip().lstrip("#*").strip().rstrip("*").strip(),
                            context=[], a=k, b=e))
            continue
        out.append(dict(path=["ann:%d" % n], label_raw=lines[k].strip().lstrip("#*").strip().rstrip("*").strip(),
                        context=[], a=k, b=e))
    return out, False


# The enacting verb of a Slovak VZN held as one text: 'vydáva' (alone on its line, ending the legal basis '... v znení
# neskorších predpisov vydáva toto', or opening the title 'vydáva toto všeobecne záväzné nariadenie ...'),
# 'v y d á v a'; not 'ktorým sa vydáva' in the title of another act.
SK_VERB = re.compile(r"(?<!\bsa )(?<![\w])(?:vydáva|v y d á v a)(?![\w])")
SK_VERB_TAIL = re.compile(r"(?i)^[\s:]*(?:pre\s+územie\s+[^:]{0,60}?\s*)?(?:(?:toto|tento|nasledovné|takto)\b)?[\s:]*")
SK_TITLE = re.compile(r"(?i)^\s*(?:toto\s+|tento\s+)?(?:v[šs]eobecne\s+z[áa]v[äaá]zn[ée]\s+nariadeni|vzn\b|nariadeni|"
                      r"dodatok|doplnok|zmenu\b|zmeny\b)")
SK_POINT = re.compile(r"^\s*(?:#+\s*)?(?:\(?\d{1,3}[.)]|§|[čČ]l(?:\.|ánok)|[A-Z]\)|[a-z]\))\s")
SK_THUS = re.compile(r"(?i)^\s*(?:takto|nasledovne|nasledovné)\s*:?\s*$")
SK_SOLE = re.compile(r"^\s*(?:#{1,6}\s*)?\**\s*((?:Článok|ČLÁNOK|Čl\.)\s*([0-9]{1,3}|[IVXLC]{1,6}))\.?\s*\**\s*$")


def sk_decision(lines, chunks):
    """A Slovak VZN with no articles, or one article, held as one text (an amending act of numbered points, a short
    decree): the title block, the legal basis and the enacting verb ('Mesto Trenčín na základe ... vydáva') with the
    title it enacts printed after it ('všeobecne záväzné nariadenie mesta Trenčín č. 2/2025, ktorým sa mení ...',
    up to the first blank line, and a 'takto:' line after it) are the preamble; the text after it stays one
    provision, the act's only article where it opens with one ('## Článok 1', 'Článok I.'). Required: the verb
    before any numbered point, quotation or signature; at most twelve title lines; text after them that is not a
    sign-off line or another markdown heading."""
    from . import signoff
    if not chunks or chunks[0]["path"] != ["text"]:
        return chunks
    c = chunks[0]
    a, b = c["a"], c["b"]
    v = None
    for k in range(a, b):
        t = lines[k]
        if (SK_POINT.match(t) or t.lstrip().startswith(("„", "“", '"'))
                or signoff.kind(t.strip()) in ("sign", "mark", "titled")):
            return chunks
        if SK_VERB.search(t):
            v = k
            break
    if v is None:
        return chunks
    m = SK_VERB.search(lines[v])
    tail = lines[v][m.end():]
    rest = tail[SK_VERB_TAIL.match(tail).end():].strip()
    if rest and not SK_TITLE.match(rest):
        return chunks                                # the verb inside a sentence that goes on
    if rest:
        start = v                                    # 'vydáva toto Všeobecne záväzné nariadenie ...'
    else:
        start = next((k for k in range(v + 1, b) if lines[k].strip()), b)
        if start < b and not SK_TITLE.match(lines[start]):
            start = None                             # no title printed after the verb: the preamble ends there
    end = v + 1
    if start is not None and start < b:
        stop = next((k for k in range(start + 1, b) if not lines[k].strip()), b)
        if stop - start > 12 or any(SK_POINT.match(lines[k]) for k in range(start + 1, stop)):
            return chunks
        end = stop
        nxt = next((k for k in range(end, b) if lines[k].strip()), b)
        if nxt < b and SK_THUS.match(lines[nxt]):
            end = nxt + 1
    body = next((k for k in range(end, b) if lines[k].strip()), None)
    if body is None or signoff.kind(lines[body].strip()) is not None:
        return chunks
    sole = SK_SOLE.match(lines[body])
    if sole and any((o := SK_SOLE.match(lines[k])) and o[2] != sole[2] for k in range(body + 1, b)):
        return chunks                                # more articles the splitter did not read: not one article
    if sole:
        text = dict(c, a=body, path=["art:%s" % sole[2].lower()], label_raw=sole[1])
    elif lines[body].lstrip().startswith("#"):
        return chunks
    else:
        text = dict(c, a=body)
    return [dict(c, path=["pre"], label_raw=None, b=body), text] + chunks[1:]


# The structure of a document a Lithuanian act approves (nuostatai, aprašas, taisyklės): chapters 'I SKYRIUS' (title on
# the next line) or 'I. BENDROSIOS NUOSTATOS', and points '1.', '2.', ... numbered on through the chapters.
LT_CHAP = re.compile(r"^\s*(?:#{1,6}\s*)?([IVXLC]{1,7})(?:\.?\s+SKYRIUS(?:\s+[A-ZĄČĘĖĮŠŲŪŽ][A-ZĄČĘĖĮŠŲŪŽ ,\-–„“\"]{2,})?\s*$|"
                     r"\.\s+[A-ZĄČĘĖĮŠŲŪŽ][A-ZĄČĘĖĮŠŲŪŽ ,\-–„“\"]{2,}$)")
# the same chapter lines in other letter case ('I skyrius', 'IV Skyrius', 'XiiI SKYRIUs') and Roman-numbered titles in
# sentence case ('I. Bendrosios nuostatos', 'II. finansinių ataskaitų auditas'): read only where the whole document
# then reads in order (chapters holding points); otherwise the strict reading above applies
LT_CHAP_ANY = re.compile(r"^\s*(?:#{1,6}\s*)?(?:([IVXLCivxlc]{1,7})\.?\s+(?i:skyrius)(?:\s+\S.*)?|"
                         r"([IVXLC]{1,7})\.\s+[^\W\d_].{1,158}?(?<![.;,:]))\s*$")
# a point: 'N. text', also printed without the space ('6.Taisyklėse vartojamos sąvokos:')
LT_PT = re.compile(r"^\s*(\d{1,3})\.\.?(?:\s+\S|(?=[A-ZĄČĘĖĮŠŲŪŽ]))")   # (also '1..Vilniaus', F14)
LT_APP = re.compile(r"^\s*(?:(?:[^\d\n]{0,160}\s)?(\d{1,2})\s+(?:priedas|Priedas|PRIEDAS)|"
                    r"(?:priedas|Priedas|PRIEDAS)\s+Nr\.\s*(\d{1,2}))\s*$")   # ('1 Priedas', 'Priedas Nr. 1', F14)


def _app_no(m):
    return int(m[1] or m[2])


def _app_label(line):
    """The appendix head as printed: '1 priedas', 'Priedas Nr. 1', 'priedas'."""
    t = line.strip()
    m = re.search(r"(?:\d{1,2}\s+)?(?:priedas|Priedas|PRIEDAS)(?:\s+Nr\.\s*\d{1,2})?$", t)
    return m[0] if m else t
_ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


# the document's closing rule, or the end mark of a part of the official export ('part_8dfd23d5..._end', F14)
_RULE = re.compile(r"[_\-–—]{5,}|part_[0-9a-f]{32}_end")
LT_APP_PLAIN = re.compile(r"^(?:.{0,400}\s)?(?:priedas|Priedas|PRIEDAS)$")


def _plain_app(lines, last, e):
    """The one appendix of an approved document printed without a number after its last point: (its first line, its
    head line), else None. After the document's closing rule ('______________'), its head line ('priedas', '... tvarkos
    aprašo priedas') among the next twelve lines, at least three lines of text there; without the rule, the head
    standing alone after a blank line: the document's name in the genitive above it ('Negyvenamųjų pastatų ...' /
    '... tvarkos aprašo' / 'priedas', as _app_head reads it) or on its line ('... tvarkos aprašo priedas'), text
    after it (F14)."""
    rule = next((k for k in range(last + 1, e) if _RULE.fullmatch(lines[k].strip())), None)
    if rule is not None:
        after = [k for k in range(rule + 1, e) if lines[k].strip()]
        if len(after) >= 3:
            for k in after[:12]:
                if LT_APP_PLAIN.match(lines[k].strip()):
                    return after[0], k
    for k in range(last + 1, e):
        t = lines[k].strip()
        if not LT_APP_PLAIN.match(t) or len(t) > 160 or lines[k - 1].strip():
            if not (t.lower() == "priedas" and k - 1 > last):
                continue
        if sum(1 for x in range(k + 1, e) if lines[x].strip()) < 2:
            return None
        top = _app_head(lines, k, last)
        if top < k:
            return top, k
        if not lines[k - 1].strip() and re.search(r"(?:o|ų|os|ės|io|ių|aus|ijos)\s+(?:priedas|Priedas|PRIEDAS)$", t):
            return k, k
    return None


def _app_head(lines, k, floor):
    """Where the head of the appendix at line k ('1 priedas') starts: the name of the document it belongs to,
    printed above it in the genitive without end stop ('Elektroninių įslaptintų dokumentų' / 'valdymo taisyklių' /
    '1 priedas'), up to four lines after a blank line; or the act it belongs to ('Kėdainių rajono savivaldybės
    tarybos' / '2025 m. vasario 20 d.' / 'sprendimo Nr. TS-34' / '1 priedas', F14), up to five lines after a blank
    line or a signer line; k where no such block stands there (not above floor)."""
    top = k
    while top - 1 > floor and lines[top - 1].strip() and k - top < 5 and not LT_SIGNER.fullmatch(lines[top - 1].strip()):
        top -= 1
    if (top < k and top - 1 > floor and re.search(r"(?:sprendimo|nutarimo|įsakymo|potvarkio)\b.{0,40}\bNr\.",
                                                   " ".join(lines[top:k]), re.I)
            and not any(LT_POINT.match(lines[x]) or re.search(r"[.;:!?]$", lines[x].strip()) and
                        not re.search(r"\bNr\.\s*\S+$|\bd\.$", lines[x].strip()) for x in range(top, k))):
        return top
    j, top = k - 1, k
    while j > floor and k - j <= 8:                   # (a wrapped name: up to eight lines, F14)
        t = lines[j].strip()
        if not t or LT_SIGNER.fullmatch(t):        # (or right under the act's signer line, FX1d)
            break
        if (re.search(r"[.;:!?)]$", t) or re.match(r"[\d„“\"\-–•]", t) or len(t) > 120
                or t.startswith("(") and k - j > 1):   # ('(teikti paslaugas) Birštono savivaldybės' inside the
            return k                                      # name, not on its last line, FX1d)
        top = j
        j -= 1
    if top == k or lines[j].strip() and not LT_SIGNER.fullmatch(lines[j].strip()) or j <= floor:
        return k
    if not re.search(r"(?:o|ų|os|ės|io|ių|aus|ijos)$", lines[k - 1].strip()):
        return k
    return top


def _roman(s):
    """Value of a Roman numeral, read from the right: a digit below a larger one after it counts minus (the same
    as the usual reading for well-formed numerals; 'IIX', printed for VIII, reads 8)."""
    total, top = 0, 0
    for x in reversed([_ROMAN[ch] for ch in s]):
        total += -x if x < top else x
        top = max(top, x)
    return total


def _pt_no(line):
    m = LT_PT.match(line)
    return int(m[1]) if m else None


_ROMAN_LOOKALIKE = str.maketrans({"\u0399": "I", "\u0406": "I", "\u04C0": "I", "\u0425": "X", "\u03A7": "X",
                                  "\u0421": "C", "\u03F9": "C"})


def _chap_no(t, any_case):
    """The chapter number of a chapter line, else 0 (any case: LT_CHAP or LT_CHAP_ANY). Greek or Cyrillic capitals
    printed for the Roman letters ('ΙΙ. BENDROVĖS VEIKLOS TIKSLAI' with Greek iota) read as them (F14)."""
    t = t.translate(_ROMAN_LOOKALIKE)
    m = LT_CHAP.match(t)
    if m:
        return _roman(m[1])
    m = any_case and LT_CHAP_ANY.match(t)
    return _roman((m[1] or m[2]).upper()) if m else 0


# A section line of a chapter ('PIRMASIS SKIRSNIS', 'Antrasis skirsnis', 'TREČIAS SKIRSNIS', 'II SKIRSNIS'), its
# caption on the next line (FX1b, V11 class C: the caption was held at the end of the point before).
LT_SEC = re.compile(r"^\s*(?:#{1,6}\s*)?(?:([^\W\d_]{4,16})|([IVXLC]{1,7})\.?)\s+(?i:skirsnis)\s*$")
_LT_ORD = ("PIRM", "ANTR", "TRECI", "KETVIRT", "PENKT", "SEST", "SEPTINT", "ASTUNT", "DEVINT", "DESIMT", "VIENUOLIKT",
           "DVYLIKT", "TRYLIKT", "KETURIOLIKT", "PENKIOLIKT", "SESIOLIKT", "SEPTYNIOLIKT", "ASTUONIOLIKT",
           "DEVYNIOLIKT", "DVIDESIMT")
_LT_PLAIN = str.maketrans("ČŠŽĘĖĄĮŲŪ", "CSZEEAIUU")


def _sec_no(t):
    """The number of a section line (LT_SEC: an ordinal word or a Roman number before 'SKIRSNIS'), else 0."""
    m = LT_SEC.match(t)
    if not m:
        return 0
    if m[2]:
        return _roman(m[2])
    w = m[1].upper().translate(_LT_PLAIN)
    w = w[:-4] if w.endswith("ASIS") else w[:-2] if w.endswith("AS") else ""
    return _LT_ORD.index(w) + 1 if w in _LT_ORD else 0


def _none_later(lines, k, e, want, n):
    """None of the numbers want .. n-1 a point skips is printed as a point after line k (before e)."""
    return not any(_pt_no(lines[j]) in range(want, n) for j in range(k + 1, e))


def _holds_next(lines, k, e, want, any_case):
    """The first point after the heading line k (within its next eight lines, before another heading) is point want."""
    seen = 0
    for j in range(k + 1, e):
        t = lines[j].strip()
        if not t:
            continue
        n = _pt_no(t)
        if n is not None:
            return n == want or want < n <= want + 60 and _none_later(lines, j, e, want, n)
        seen += 1
        if seen > 8 or _chap_no(t, any_case):
            return False
    return False


def _lt_scan(lines, s, e, any_case, secs=None):
    """Chapters, points and point numbers of the approved document [s, e) (see lt_parts). Sections numbered again
    from I inside a chapter ('III. TURTO APSKAITYMAS' / 'I. BENDROSIOS NUOSTATOS' / points / 'II. KONFISKUOTO ...'),
    each holding the next point, go to secs (the next section number before the next chapter number, F14); a
    chapter II holding the next point opens the chapters where chapter I's heading is not printed or not readable
    ('i. Bendrosios nuostatos') and points stand before it (F14)."""
    chaps, points, nums, want, last, num = [], [], [], 1, "", 0
    snum = 0                                         # the open section number in the current chapter (0: none)
    wnum = wall = wchap = 0                          # the last 'N-TASIS SKIRSNIS' number, overall, and its chapter
    tail = next((k for k in range(s + 1, e) if LT_APP.match(lines[k].strip())), e)   # numbers looked for up to here
    for k in range(s + 1, e):
        t = lines[k].strip()
        if not t:
            continue
        if points and (LT_APP.match(t) or re.fullmatch(r"part_[0-9a-f]{32}_end", t)):
            break                                    # the appendices begin: no points of the document after it
        sn = _sec_no(t) if secs is not None and chaps and points else 0
        cur = wnum if wchap == len(chaps) else 0     # (word-numbered sections, counted apart from Roman ones)
        if (sn and (sn == cur + 1 or not cur and sn == wall + 1 or cur + 1 < sn <= cur + 3)
                and _holds_next(lines, k, e, want, any_case)):
            secs.append(k)                           # a section line of the chapter holding the next point; its
            wnum = wall = sn                         # caption is the next line (numbered on or again per chapter)
            wchap = len(chaps)
            last = t
            continue
        r = _chap_no(t, any_case)                    # (nor after the export's part end mark, F14)
        if (r and secs is not None and chaps and snum and points
                and (r == snum + 1 or snum + 1 < r <= snum + 3 and not 0 < r - num <= 3)
                and _holds_next(lines, k, e, want, any_case)):
            secs.append(k)                           # the next section of the chapter (repealed ones left out)
            snum = r
        elif r and (not chaps and r == 1 or chaps and 0 < r - num <= 3
                    or any_case and chaps and r == num and points and points[-1] > chaps[-1]
                    or not chaps and r == 2 and points and _holds_next(lines, k, e, want, any_case)):
            chaps.append(k)                          # (any case: a chapter number printed twice, 'II.' 'II.' 'III.')
            num, snum = r, 0
        elif r == 1 and secs is not None and chaps and not snum and points and _holds_next(lines, k, e, want, any_case):
            secs.append(k)                           # the chapter's first section
            snum = 1
        elif (r and r != 1 and chaps and points and points[-1] > chaps[-1] and LT_CHAP.match(t)
              and _holds_next(lines, k, e, want, any_case)):
            chaps.append(k)                          # a chapter line with its number misprinted or out of order
            num, snum = max(num, r), 0               # ('III.', 'VI.' for IV, 'V.', 'VI.'), holding the next point (F14)
        elif not r:
            n = _pt_no(t)
            ok = (last.endswith((".", ";", ":", "!", "?")) or _chap_no(last, any_case) or not lines[k - 1].strip()
                  or (chaps and points and chaps[-1] > points[-1]) or (secs and points and secs[-1] > points[-1]))
            if n == want and (want == 1 or ok):
                points.append(k)
                nums.append((n, True))
                want += 1
            elif (n and points and (want < n <= want + 3 and ok or want < n <= want + 60 and _chap_no(last, any_case))
                  and not any(_pt_no(lines[j]) in range(want, n) for j in range(k + 1, max(tail, k + 1)))):
                points.append(k)                     # numbers left out of the source ('13.' then '16.'), none later;
                #                                      more right after a heading (repealed points left out, F14)
                nums.append((n, True))
                want = n + 1
            elif (points and re.match(r"\s*%d\.1\.\s" % want, t)
                  and not any(_pt_no(lines[j]) == want for j in range(k + 1, max(tail, k + 1)))):
                # a point printed without its number, its sub-points numbered ('28.1.' after point 27): it opens at
                # its lead-in line ('... vykdomos šios veiklos:') where that line stands alone after point 27's text
                j = next((x for x in range(k - 1, points[-1], -1) if lines[x].strip()), None)
                lead = (j is not None and lines[j].rstrip().endswith(":") and not re.match(r"\s*\d", lines[j])
                        and any(lines[x].strip() for x in range(points[-1] + 1, j)))
                points.append(j if lead else k)
                nums.append((want, False))
                want += 1
        last = t
    return chaps, points, nums


def _after_rule(lines, k):
    """A rule ('______________') among the five lines above line k: the document before it has ended there (FX1d)."""
    above = [x for x in range(max(0, k - 12), k) if lines[x].strip()][-5:]
    return any(_RULE.fullmatch(lines[x].strip()) or re.fullmatch(r"[_\-–—]{3,}", lines[x].strip()) for x in above)


def _inner_rows(lines, read, stop, steps, label=None):
    """_lt_rows of an appendix read in points, and the appendices printed after its last point ('1 priedas' /
    'VEIKSMO ĮGYVENDINIMO KONCEPCIJA' of a model contract), numbered on from the first, as annexes inside it; they
    were held in its last point (FX1d, V11 class B)."""
    chaps, points = read[0], read[1]
    last = (points or chaps or [None])[-1]
    apps, n = [], None
    if last is not None:
        for k in range(last + 1, stop):
            m = LT_APP.match(lines[k])
            if m and (n is None or _app_no(m) == n):
                apps.append(k)
                n = _app_no(m) + 1
    if not apps:
        return _lt_rows(*read, stop, steps, label=label)
    lab_at, floor = list(apps), last
    for i, k in enumerate(apps):
        apps[i] = _app_head(lines, k, floor)
        floor = k
    rows = _lt_rows(*read, apps[0], steps, label=label)
    for m, (k, b) in enumerate(zip(apps, apps[1:] + [stop]), 1):
        rows.append(dict(path=["ann:p%d" % m], label_raw=_app_label(lines[lab_at[m - 1]]), context=list(steps),
                         parent_attachment=list(steps), a=k, b=b))
    return rows


def lt_parts(lines, s, e, step):
    """The approved document [s, e) (its stamp on line s) as an annex with children: its chapters (divisions, the
    chapter line and title as heading) and points (provisions pt:N, label 'N.'); the stamp and title before the
    first chapter or point are the annex heading; sub-points ('1.1.') and lists stay in their point; its appendices
    after the last point ('1 priedas', '2 priedas' ... in order) are annexes inside it, and no point follows one. Required:
    points 1, 2, 3 ... in order (a number opens a point only where it is the next one and the line before ends a
    sentence or a heading, or a blank line comes before it; numbers the source leaves out are skipped, at most three
    and only where none of them is printed later; a point printed without its number opens at its sub-point N.1.),
    at least two; chapters I, II, III ... in order, a gap of at most two (repealed chapters left out; a chapter line
    out of that order stays text), the first before point 1, each holding a point; chapter lines in other letter
    case are read only where the document so reads. None when the document does not read so (it stays one annex
    node)."""
    read = _lt_read(lines, s, e)
    if read is None:
        return None
    chaps, points, nums, bodies, secs, base = read
    apps, n = [], None                               # its appendices after the last point: '1 priedas', '2 priedas'
    for k in range((points or chaps)[-1] + 1, e):
        m = LT_APP.match(lines[k])
        if m and (n is None or _app_no(m) == n or n < _app_no(m) <= n + 9 and _after_rule(lines, k)):
            apps.append(k)
            n = _app_no(m) + 1
    lab_at = list(apps)
    floor = (points or chaps)[-1]
    for i, k in enumerate(apps):
        apps[i] = _app_head(lines, k, floor)
        floor = k
    if not apps and (plain := _plain_app(lines, (points or chaps)[-1], e)):
        apps, lab_at = [plain[0]], [plain[1]]
    rows = _lt_rows(chaps, points, nums, bodies, secs, base, apps[0] if apps else e, [step])
    for n, (k, stop) in enumerate(zip(apps, apps[1:] + [e]), 1):
        lab = _app_label(lines[lab_at[n - 1]])
        inner = _lt_read(lines, lab_at[n - 1], stop, inner=True)
        if inner and inner[0]:
            # an appendix read in chapters and points of its own (a model contract: 'I SKYRIUS' / 'SUTARTIES
            # DALYKAS' / '1. ...'): an annex inside the document with its chapters and points
            rows.extend(_inner_rows(lines, inner, stop, [step, "ann:p%d" % n], label=lab))
        else:
            rows.append(dict(path=["ann:p%d" % n], label_raw=lab, context=[step], parent_attachment=step,
                             a=k, b=stop))
    return rows


def _chap_body(lines, c, d):
    """(first, stop) of the text of a chapter that holds no point (definitions without numbers, the parties'
    signatures and details closing a model contract): after its line and, for 'V SKYRIUS' alone, its title line;
    up to the next chapter d or an appendix head. None when it holds no text."""
    t = lines[c].strip()
    skip = 1 if re.fullmatch(r"(?:#{1,6}\s*)?[IVXLCivxlc]{1,7}\.?\s+(?i:skyrius)", t) else 0
    j = c + 1
    while j < d:
        if lines[j].strip():
            if not skip:
                break
            skip -= 1
        j += 1
    if j >= d or LT_APP.match(lines[j].strip()):
        return None
    stop = next((k for k in range(j + 1, d) if LT_APP.match(lines[k].strip())), d)
    return j, stop


def _lt_read(lines, s, e, inner=False):
    """(chapters, points, numbers, chapter bodies) of the document [s, e) where it reads so (lt_parts), else None.
    A chapter holding no point holds its text as one unnumbered provision, where it has text; a document without
    numbered points may read as chapters alone (I., II., ... in order, at least two; outside an appendix only
    chapter lines as LT_CHAP prints them; at most 12 lines before the first: a licence form's fields are no
    heading)."""
    for any_case in (True, False):
        secs = []
        chaps, points, nums = _lt_scan(lines, s, e, any_case, secs)
        alone = (len(chaps) >= 2 and not points and (inner or not any_case)
                 and sum(1 for k in range(s + 1, chaps[0]) if lines[k].strip()) <= 12)   # (not a form's fields)
        first = _chap_no(lines[chaps[0]].strip(), any_case) if chaps else 0
        before = sum(1 for p in points if chaps and p < chaps[0])
        if before and not (first == 2 or first == 1 and before <= 2) or len(points) < 2 and not alone:
            continue          # (points before the first chapter only where it is chapter II, or one or two points
            #                    printed before chapter I: '1. Šis ... aprašas ...' / 'I. BENDROSIOS NUOSTATOS', F14)
        if not inner and sum(1 for k in range(s + 1, min(points[:1] + chaps[:1])) if lines[k].strip()) > 30:
            continue          # a form's fields before point 1 (licence forms, 50-66 lines) are no heading: one annex

        bodies, ok = {}, True
        for c, d in zip(chaps, chaps[1:] + [e]):
            if not any(c < p < d for p in points):
                bodies[c] = _chap_body(lines, c, d)
                ok = ok and bodies[c] is not None
        if ok:
            return chaps, points, nums, bodies, secs, (first - 1 if before else 0)
    return None


def _lt_rows(chaps, points, nums, bodies, secs, base, end, steps, label=None):
    """The rows of a document read by _lt_read: points pt:N under steps (the approved document 'ann:N', or
    'ann:N', 'ann:pK' for an appendix inside it), in chapters chap:K (K counted from II where chapter I's heading
    is not printed) and their sections sec:J, and the text of a chapter without points (txt:K); the first row opens
    the annex. A point that opens a chapter and its first section together marks where the section's heading
    starts (inner_head)."""
    pa = steps[0] if len(steps) == 1 else list(steps)
    items = [(p, "pt", i) for i, p in enumerate(points)] + [(b[0], "txt", c) for c, b in bodies.items() if b[0] < end]
    items.sort()
    rows = []
    for x, (p, kind, i) in enumerate(items):
        ctx = list(steps)
        ch = max((n for n, c in enumerate(chaps, 1) if c < p), default=None)
        sc = None
        if ch:
            ctx.append("chap:%d" % (ch + base))
            sc = max((n for n, y in enumerate((y for y in secs if chaps[ch - 1] < y), 1) if y < p), default=None)
            if sc:
                ctx.append("sec:%d" % sc)
        if kind == "pt":
            stop = min([q for q in points[i + 1:i + 2] + [y for y in chaps + secs if y > p] + [end]])
            no, printed = nums[i]
            rows.append(dict(path=["pt:%d" % no], label_raw="%d." % no if printed else None, context=ctx,
                             parent_attachment=pa, a=p, b=stop))
        else:
            rows.append(dict(path=["txt:%d" % (ch + base)], label_raw=None, context=ctx, parent_attachment=pa,
                             a=p, b=min(bodies[i][1], end)))
        if x == 0 or (chaps and rows[-1]["context"] != rows[-2]["context"]):
            rows[-1]["display_head"] = True
        if x and sc == 1 and rows[-2]["context"][:len(ctx) - 1] != ctx[:-1]:
            rows[-1]["inner_head"] = max(y for y in secs if y < p)    # the chapter's heading, then its section's
    rows[0]["counted_annex"] = steps[-1]
    if len(steps) > 1 or label:
        rows[0].update(annex_path=list(steps), annex_label=label)
    if chaps:
        rows[0]["inner_head"] = chaps[0]
    return rows


# The enacting verb anywhere in its line, printed spaced or not ('... taryba n u s p r e n d ž i a išdėstyti ...').
LT_VERB_INLINE = re.compile(r"(?<!\w)" + LT_VERB.pattern.rsplit(r"\s*:", 1)[0] + r"(?!\w)", re.I)


def _operative(line):
    return bool(LT_VERB.search(line) or LT_VERB_INLINE.search(line) or LT_POINT.match(line) or _first(line))


def _appendices(lines, chunks, whole, body):
    """The appendices of a Lithuanian decision or order printed after its text ('1 priedas' / '(Lietuvos Respublikos
    Vyriausybės ... nutarimo Nr. 961 redakcija)' / form): each is an annex up to the next ('2 priedas') or the end.
    Required: operative words before the first, the heads numbered on in order, each alone on its line."""
    ops = next((j for j, k in enumerate(body) if _operative(lines[k])), None)
    if ops is None:
        return chunks, whole
    apps, n = [], None
    for k in body[ops + 1:]:
        m = LT_APP.match(lines[k].strip())
        if m and (n is None or _app_no(m) == n):
            apps.append(k)
            n = _app_no(m) + 1
    if not apps and (one := _one_app(lines, body, ops)):
        top, k = one
        out = [dict(c, b=top) if c["b"] > top else c for c in chunks if c["a"] < top]
        read = _lt_read(lines, k, len(lines))
        if read:                                     # (read into its points, as an approved document)
            return out + _lt_rows(*read, len(lines), ["ann:p1"], label=lines[k].strip()), False
        return out + [dict(path=["ann:p1"], label_raw=lines[k].strip(), context=[], a=top, b=len(lines))], False
    if not apps:
        return chunks, whole
    labs, floor = list(apps), body[ops]
    for i, k in enumerate(apps):
        apps[i] = _app_head(lines, k, floor)
        floor = k
    out = [dict(c, b=apps[0]) if c["b"] > apps[0] else c for c in chunks if c["a"] < apps[0]]
    for i, (a, b) in enumerate(zip(apps, apps[1:] + [len(lines)]), 1):
        lab = _app_label(lines[labs[i - 1]])
        read = _lt_read(lines, labs[i - 1], b)
        if read and read[0]:
            # an appendix that is a document in chapters and points of its own ('1 priedas' / '... NUOSTATAI' /
            # 'I. BENDROSIOS NUOSTATOS' / '1. ...'): read as an approved document is (F14)
            out.extend(_inner_rows(lines, read, b, ["ann:p%d" % i], label=lab))
            continue
        out.append(dict(path=["ann:p%d" % i], label_raw=lab, context=[], a=a, b=b))
    return out, False



def _one_app(lines, body, ops):
    """The one appendix of a decision printed without a number after its signer: its head block ('Širvintų rajono
    savivaldybės tarybos' / '2016 m. rugsėjo 29 d.' / 'sprendimo Nr. 1-285' / 'priedas'), at most five lines
    standing alone after a blank line and naming the act ('sprendimo|nutarimo|įsakymo ... Nr.'), then text: (the
    block's first line, the 'priedas' line), else None (F14)."""
    sig = None
    for j in range(ops + 1, len(body)):
        k = body[j]
        t = lines[k].strip()
        if LT_SIGNER.fullmatch(t):
            sig = k
            continue
        if sig is None or t.lower() != "priedas" or len(body) - j < 3:
            continue
        top = k
        while top - 1 > sig and lines[top - 1].strip() and k - top < 8:
            top -= 1
        if top == k or lines[top - 1].strip() and top - 1 != sig:
            return None
        if not (re.search(r"(?:sprendimo|nutarimo|įsakymo|potvarkio)\b.{0,40}\bNr\.", " ".join(lines[top:k]), re.I)
                or re.search(r"(?:o|ų|os|ės|io|ių|aus|ijos)$", lines[k - 1].strip())):
            return None          # (or the document it belongs to, in the genitive: '... tvarkos aprašo' / 'priedas')
        return top, k
    return None


def _lt_inline(lines, chunks):
    """A decision whose enacting verb has no colon: at the end of its line ('... taryba nusprendžia' / 'pakeisti ...')
    or inside it ('... taryba n u s p r e n d ž i a išdėstyti ...'). The preamble ends with the verb; the operative
    text after it, on the next line or in the same line, stays one provision; a verb opening point 1 opens the
    points (1., 2., ... in order). Required: no quotation before it."""
    c = chunks[0]
    a, b = c["a"], c["b"]
    for k in range(a, b):
        t = lines[k]
        m = LT_VERB_INLINE.search(t)
        if m:
            break
    else:
        return chunks
    if _quoted_before(lines, a, k + 1):
        return chunks
    if re.match(r"\s*1\.", t):                    # the verb opens point 1 ('1.T v i r t i n u', '1. P r i p a ž i s t u')
        pts, want = [], 1
        for j in range(k, b):
            mm = re.match(r"\s*(\d{1,2})\.\s*[^\d\s.]", lines[j])
            if mm and mm[1] == str(want):
                pts.append(j)
                want += 1
        out = [dict(c, path=["pre"], label_raw=None, b=pts[0])]
        for n, (s_, e_) in enumerate(zip(pts, pts[1:] + [b]), 1):
            out.append(dict(path=["pt:%d" % n], label_raw="%d." % n, context=[], a=s_, b=e_))
        return out + chunks[1:]
    rest = t[m.end():].lstrip(" :\t\u00a0")
    if not rest.strip():
        body = next((j for j in range(k + 1, b) if lines[j].strip()), None)
        if body is None:
            return chunks
        return [dict(c, path=["pre"], label_raw=None, b=body), dict(c, a=body)] + chunks[1:]
    off = len(t[:len(t) - len(rest)].encode("utf-8"))
    return [dict(c, path=["pre"], label_raw=None, b=k + 1), dict(c, a=k, inline_start=off)] + chunks[1:]
