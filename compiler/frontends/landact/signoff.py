"""Municipal sign-off blocks after the last article (AST wave 2, F5): Montenegro, Slovakia, North Macedonia.

A Montenegrin decision ends its last article and then prints the act number, the place and date, the assembly,
the office and the signature ('Broj: 01-016/23-525' / 'Žabljak, 31.08.2023.godine' / 'Skupština opštine Žabljak' /
'Predsjednik Skupštine,' / 'Ivan Popović, s.r.'); a Slovak VZN prints the place and date, the mayor's name and office
and the posting record ('V Trnave dňa 14.9.2017' / 'JUDr. Peter Bročka, LL.M. v.r.' / 'primátor mesta Trnava' /
'Vyvesené dňa 14.9.2017' / 'Zvesené dňa .....').

signoff_start(A, r) -> the byte offset where that block starts inside the provision range r, or None.
The block is the longest run of such lines that reaches the end of r: every non-blank line in it is a sign-off
line, at least one is an office, a signature mark, an act number or a posting record (a date alone is not
enough), and the provision keeps words of its own before it. A bare date or an unmarked name that continues a
sentence left open on the line before (no blank line, no end punctuation) stays in the provision."""
from __future__ import annotations

import re

_SP = r"[ \t   ]"
_UP = "A-ZÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽĆĐŚŹÇËÜÖŁŃЀ-ЯЁЂЃЄЅІЇЈЉЊЋЌЍЎЏ"
_LO = "a-záäčďéíĺľňóôŕšťúýžćđśźçëüößłńа-яёђѓєѕіїјљњћќѝўџ"
_W = "[%s%s'’-]" % (_UP, _LO)

NUM = re.compile(r"(?i)^(?:broj|број|br\.|бр\.|numri|numër|numer|nr\.|číslo|č\.\s?j\.|čj\.|број на акт)\s*:?\s*(?:[^\W\d_]{1,3}[\s.\-]*)?"
                 r"[\w.]*\d[\w\-–/., ]{0,40}$")
_MONTH = (r"(?:januar|februar|mart|april|maj|jun|jul|avgust|august|septemb|oktob|novemb|decemb|јануар|фебруар|"
          r"март|април|мај|јун|јул|август|септемб|октоб|новемб|децемб|janu[áa]r|febru[áa]r|marc|apr[íi]l|m[áa]j|j[úu]n|"
          r"j[úu]l|augus|septemb|okt[óo]b|novemb|decemb|janar|shkurt|prill|qershor|korrik|gusht|shtator|tetor|n[ëe]ntor|"
          r"dhjetor|јануари|февруари|мај|јуни|јули|септември|октомври|ноември|декември)\w*")
DATE = re.compile(r"(?:\d{1,2}\.\s?\d{1,2}\.\s?(?:i|и|a|and|,)\s)?\d{1,2}\.\s?\d{1,2}\.\s?(?:19|20)\d\d|\d{1,2}\.?\s+" + _MONTH + r"\.?\s+(?:19|20)\d\d", re.I)
_DATE_LINE = re.compile(r"^(?:(?:prej|datë|data|datum|od|дата|од)\s*:\s*)?(?:(?:V|Vo|U|В|У|Në)\s+)?(?:[%s][%s'’.\-]*(?:\s+[%s%s][%s'’.\-]*){0,3}\s*,?\s*)?"
                        r"(?:dňa|dna|dne|дана|dana|më)?\s*(?:%s)\s*\.?\s*(?:godine|године|god\.|год\.|г\.|g\.|godina|година|viti)?\.?$"
                        % (_UP, _LO, _UP, _LO, _LO, DATE.pattern), re.I)
BODY = re.compile(r"^(?:skup[šs]tin[ae]|скупштин[ае]|kuvendi|кувенд|opštin[ae]|општин[ае]|glavni grad|главни град|"
                  r"prijestonic[ae]|пријестониц[ае]|mestsk[éeá] zastupite[ľl]stv[oa]|obecn[éeá] zastupite[ľl]stv[oa]|"
                  r"mesto|obec|совет(?:от)? на општина|këshilli|keshilli|komuna|komuna e|odbor povjerenika|одбор повјереника)\b[^.;:]{0,70}$", re.I)
OFFICE = re.compile(r"^(?:potpredsjedni(?:k|ca)|predsjedni(?:k|ca)|predsjednik|председни(?:к|ца)|предсједни(?:к|ца)|"
                    r"потпредсједни(?:к|ца)|kryetar(?:i|ja|e)?|nënkryetar\w*|primátor(?:ka)?|primator(?:ka)?|starost(?:a|ka)|"
                    r"zástupca|zástupkyňa|prednost(?:a|ka)|hlavn[ýá] kontrol[óo]r\w*|gradonačelni(?:k|ca)|"
                    r"градоначелни(?:к|ца)|претседател\w*|градоначалник|kryetari|sekretar\w*|секретар\w*|"
                    r"glavni administrator|главни администратор|v\.\s?d\.\s|в\.\s?д\.\s|izvršni direktor|direktor(?:ica)?|"
                    r"директор(?:ица)?|zástupca starostu)\b[^.;]{0,70}$", re.I)
_TITLE = r"(?:(?:М-r|M-r|М-р|Ing|Mgr|JUDr|MUDr|PhDr|RNDr|PaedDr|ThDr|MVDr|PharmDr|Bc|doc|prof|Dipl|dipl|mr|Mr|dr|Dr|MSc|mgr|ing|мр|др|проф)(?:\.\s*|\s+)(?:[a-z]{2,4}\.\s*)?)"
_NAME_TOKEN = r"(?:[%s](?:[%s'’\-]+|\.)|[%s](?:\s[%s]){2,})" % (_UP, _LO + _UP, _UP, _UP + _LO)
_SUFFIX = r"(?:,?\s*(?:PhD|CSc|DrSc|MBA|LL\.\s?M|MPH|ArtD|DiS)\.?)*"
SIGN = re.compile(r"(?i:(?:,?\s*(?:s\.\s?r|v\.\s?r|с\.\s?р|d\.\s?v|v\.\s?l)\.?)+|,?\s*\(?(?:s\.\s?r|v\.\s?r|с\.\s?р)\.?\)?)$")
NAME = re.compile(r"^%s*%s(?:\s+%s){1,4}%s$" % (_TITLE, _NAME_TOKEN, _NAME_TOKEN, _SUFFIX))
TITLED = re.compile(r"^%s+" % _TITLE)
MARK = re.compile(r"^(?:M\.\s?P\.|L\.\s?S\.|М\.\s?П\.|MP|v\.\s?r\.|s\.\s?r\.)$")
POSTED = re.compile(r"(?i)^(?:vyvesen[éýá]|zvesen[éýá]|zverejnen[éýá]|vyvesenie|zvesenie|zverejnenie|schv[áa]len[éýá]|"
                    r"n[áa]vrh (?:vzn|v[šs]eobecne)|vzn (?:vyvesen|zverejnen|schv[áa]len|nadobudl)|d[áa]tum (?:vyvesenia|"
                    r"zvesenia|zverejnenia|schv[áa]lenia)|zverejnen[éýá] na|tekst i spastruar|пречистен текст|pre[čc]i[šs][ćc]en[i]? tekst|[úu]činn[éý](?=\s*(?:dňa|od)?\s*:)|objavljen[ao]? u|објављен[ао]? у)\b.{0,140}$")
PAGE = re.compile(r"(?i)^(?:služben[ia] list|службени лист|strana \d|страна \d|\d{1,4}$|- ?\d{1,4} ?-$)")
EXPL = re.compile(r"(?i)^(?:obrazloženje|образложење|arsyetim(?:i)?|dôvodová správa|образложение)\s*:?$")
ANCHOR = {"office", "sign", "num", "posted", "mark", "pdate"}
_END = (".", "!", "?", ":", ";", "”", "“", '"', ")", "»", "«", "’")


def kind(t: str):
    """The sign-off line kind of one stripped line, or None."""
    s = re.sub(_SP + "+", " ", t).strip().lstrip("#*> ").rstrip("* ").strip()
    if not s or len(s) > 160:
        return None
    if MARK.match(s):
        return "mark"
    if NUM.match(s):
        return "num"
    if POSTED.match(s):
        return "posted"
    if len(s) <= 80 and OFFICE.match(s.rstrip(",:")) and len(s.split()) <= 8:
        return "office"
    if len(s) <= 90 and BODY.match(s.rstrip(",:")) and len(s.split()) <= 7:
        return "body"
    if len(s) <= 80 and len(s.split()) <= 9 and _DATE_LINE.match(s):
        return "pdate" if re.match(r"(?i)^(?:v|vo|u|в|у|në)?\s*[^\W\d_]{3,}", s) else "date"
    if PAGE.match(s):
        return "page"
    if re.fullmatch(r"[%s][%s]{2,24}" % (_UP, _LO), s):
        return "word"                               # a place name alone ('Shkup') between the date and the office                               # masthead or page line between the block and an explanation
    if len(s) <= 80 and s.upper() == s and sum(ch.isalpha() for ch in s) >= 4 and not s.endswith("."):
        return "caps"                               # the body or company name printed in capitals
    cols = re.split(r"[ \t\u00a0]{3,}", t.strip().lstrip("#*> ").rstrip("* ").strip())
    if len(cols) > 1 and all(kind(c) in ("sign", "titled", "office") for c in cols):
        return "sign" if any(kind(c) == "sign" for c in cols) else "titled"   # two signers side by side
    core = SIGN.sub("", s).strip().rstrip(",")
    if len(s) <= 80 and NAME.match(core):
        if core != s.rstrip(","):
            return "sign"
        return "titled" if TITLED.match(core) else "name"
    return None


_SIGNED = {"sign", "name", "titled", "mark", "office"}


def _lines(A, r):
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    lines, pos = [], s0
    for ln in text.split("\n"):
        lines.append((pos, ln))
        pos += len(ln.encode("utf-8")) + 1
    return lines


def _start(lines, kinds, k, stop):
    while k < stop:
        if not kinds[k]:
            k += 1
            continue
        prev = lines[k - 1][1].strip() if k else ""
        nxt = next((kinds[j] for j in range(k + 1, stop) if kinds[j]), None)
        if kinds[k] in ("date", "pdate", "name") and prev and not prev.endswith(_END):
            k += 1                                   # a date or bare name continuing an open sentence stays
        elif kinds[k] in ("caps", "page", "word") and nxt != "office":
            k += 1                                   # capitals or a page line belong to the block only above an office
        else:
            break
    return k


def _valid(A, s0, lines, kinds, k, stop):
    if k == 0 or k >= stop:
        return False
    rest = [x for x in kinds[k:stop] if x]
    if not set(rest) & ANCHOR or ("name" in rest and not set(rest) & {"office", "sign"}):
        return False
    return bool(A[s0:lines[k][0]].strip())          # the provision keeps words of its own


def signoff_start(A: bytes, r):
    """The start of a sign-off block that ends the range (or an explanation after it), or None."""
    lines = _lines(A, r)
    if not lines:
        return None
    kinds = [kind(ln) if ln.strip() else "" for _, ln in lines]
    stop = next((n for n in range(len(lines) - 1, 0, -1) if EXPL.match(lines[n][1].strip())), len(lines))
    k = stop                                         # an explanation printed after the signature goes with it
    while k > 0 and kinds[k - 1] is not None:
        k -= 1
    k = _start(lines, kinds, k, stop)
    return lines[k][0] if _valid(A, r[0], lines, kinds, k, stop) else None


def signoff_split(A: bytes, r):
    """(start, after) of a complete sign-off block printed before more matter (an attachment the splitter did not
    see: a plan, a programme, a form, a table): number or date, office or signature, three lines or more, ending
    on the signature; after is where the matter after it starts. None when there is no such block."""
    lines = _lines(A, r)
    if not lines:
        return None
    kinds = [kind(ln) if ln.strip() else "" for _, ln in lines]
    n = 1
    while n < len(lines):
        if kinds[n] is None or not kinds[n]:
            n += 1
            continue
        b = n
        while b < len(lines) and kinds[b] is not None:
            b += 1
        end = max((j for j in range(n, b) if kinds[j] in _SIGNED | {"posted"}), default=None)
        k = _start(lines, kinds, n, b)
        if end is not None and k <= end and _valid(A, r[0], lines, kinds, k, end + 1):
            run = [x for x in kinds[k:end + 1] if x]
            after = next((j for j in range(end + 1, len(lines)) if lines[j][1].strip()), None)
            prev = lines[k - 1][1].strip()
            signed = "office" in run and set(run) & {"sign", "titled", "name"}
            if (after is not None and (signed or len(run) >= 3 and set(run) & {"num", "date", "pdate"} and set(run) & {"office", "sign"})
                    and (signed or not prev or prev.endswith(_END))):
                return lines[k][0], lines[after][0]
        n = b
    return None


_ME_ART = re.compile(r"^#*\s*(?:Član|Члан|ČLAN|ЧЛАН)\s*\d")
_SQ_ART = re.compile(r"^#*\s*(?:Neni|NENI)\s*(\d+)\.?\s*$")
_SQ_OPEN = re.compile(r"^(?:Në bazë|Bazuar në|Në përputhje|Duke u bazuar|Në mbështetje)\b")


def second_text(lines, chunks):
    """A Montenegrin municipal act printed in Montenegrin and then again in Albanian (Tuzi, Ulcinj): after the
    signature ('Fadil Kajoshaj, s.r.') the Albanian text repeats the act ('Bazuar në nenin 38 ...' / 'VENDIM' /
    '## Neni 1' ...). It was read as more articles of the act (Neni 1 after Član 8), with the Montenegrin sign-off
    and the Albanian preamble inside the last Montenegrin article. The Albanian text becomes one language-version
    part (step 'ann:sq') from its first line to the end: its preamble, then its articles. Required: a flat act
    (no divisions), its own articles labelled Član/Члан, then articles Neni 1..n in order, a signature line
    between the last own article and Neni 1 with text after it, and either as many Albanian articles as own
    ones or an Albanian enacting formula ('Në bazë të', 'Bazuar në') opening that text."""
    if any(c.get("context") or c.get("parent_attachment") for c in chunks):
        return chunks
    j = next((i for i, c in enumerate(chunks) if c["a"] < len(lines) and _SQ_ART.match(lines[c["a"]].strip())), None)
    if not j:
        return chunks
    own, sq = chunks[:j], chunks[j:]
    arts = own[1:] if own[0]["path"] == ["pre"] else own
    if not arts or any(c["path"] == ["pre"] or not _ME_ART.match(lines[c["a"]].strip()) for c in arts):
        return chunks
    if any(c["path"] != ["art:%d" % n] or c["a"] >= len(lines)
                                   or (m := _SQ_ART.match(lines[c["a"]].strip())) is None or m[1] != str(n)
                                   for n, c in enumerate(sq, 1)):
        return chunks
    stop = sq[0]["a"]
    sig = max((k for k in range(arts[-1]["a"] + 1, stop) if kind(lines[k].strip()) == "sign"), default=None)
    start = next((k for k in range(sig + 1, stop) if lines[k].strip()), None) if sig is not None else None
    if start is None or arts[-1]["b"] != stop or (len(sq) != len(arts) and not _SQ_OPEN.match(lines[start].strip())):
        return chunks
    out = own[:-1] + [dict(own[-1], b=start),
                      dict(path=["pre"], label_raw=None, context=["ann:sq"], parent_attachment="ann:sq",
                           a=start, b=stop, display_head=True, version="sq")]
    return out + [dict(c, context=["ann:sq"], parent_attachment="ann:sq") for c in sq]
