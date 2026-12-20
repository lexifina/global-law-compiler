"""Where a provision's own words end inside the extent the splitter gave it (verify3 be4b3751, B1.3/B1.7).

close_provision(A, r) -> (r_own, pieces). r is the trimmed byte range of one provision; r_own is the part
holding the provision's own words; pieces is a list of (kind, start, end, info) covering the rest in order,
each trimmed, so no byte is dropped and none is in two nodes. Kinds:
  mixed    unresolved parallel enumerations printed across the same rows;
  disp     a Spanish final-part provision printed on a line of its own ('Disposición adicional única.-'):
           a provision beside the article it was printed after; info: path, label;
  note     a detached editorial note;
  head     a chapter line with its number only ('Rozdział 8.' and its title line): a division heading;
  instr    the head of the next instrument in a printed journal issue ('UCHWAŁA NR ...', indented or not),
           with the page-number lines before it: matter after the act;
  annex    an annex head ('Załącznik do uchwały nr ...', 'ANEXO') and what follows it;
  trailing the closing matter: the place and date or office line ('Palácio ..., Recife, 23 de outubro de
           2026', 'GABINETE DA PREFEITA', 'Dado en Canarias, a 4 de marzo de 2024.') and the signatures.
Balanced quotations are never cut; only an explicit execution formula may interrupt
the first line, after its operative sentence."""
from __future__ import annotations

import re
import unicodedata

from ..common.execution_formula import execution_line, formulas
from ..common.furniture import place_date_line, trailing_for
from ..common.heading_sets import headings_for
from ..common.span_close import close_span

INSTR_HEAD = re.compile(r"^(UCHWAŁA|ZARZĄDZENIE|POROZUMIENIE|ROZPORZĄDZENIE|OBWIESZCZENIE|DECYZJA)\s+(NR|Nr)\b")
PL_HEAD = re.compile(r"^(?:rozdzia[łl]|dzia[łl])\s+(?:[IVXLCDM]+|\d+[a-z]?)\.?$", re.I)
# 'Załącznik Nr 2 do Uchwały Nr ...' (the caption block over an attachment, FX2); and the attachment's own bare label
# 'Załącznik Nr 2' printed again under it.
ANNEX_PL_CAP = re.compile(r"^za[łl][aą]cznik\s+nr\.?\s*(\d+[a-z]?)\s+do\s+(?:uchwa[łl]y|zarz[aą]dzenia|porozumienia)\b",
                          re.I)
ANNEX_PL_BARE = re.compile(r"Załącznik [Nn]r\.? +([0-9]+[a-z]?)")
DISP_LINE = re.compile(r"^(?:Disposici[óo]n|DISPOSICI[ÓO]N)\s+(adicional|transitoria|derogatoria|final|ADICIONAL|"
                       r"TRANSITORIA|DEROGATORIA|FINAL|derradeira|DERRADEIRA)\s+([^\W\d_]+|\d+)\s*(?:\.|-|–|—|$)")
ANNEX_PL = re.compile(r"^za[łl][aą]cznik(?:\s+nr\s*\S+)?(?:\s+do\s+(?:uchwa[łl]y|zarz[aą]dzenia|porozumienia)"
                      r"(?:\s+nr\b.*)?)?\s*$", re.I)
SCHEDULE = re.compile(r'(?:SCHEDULE|Schedule|APPENDIX|Appendix) (?:[A-Z]|“[A-Z]”|"[A-Z]")'
                      r'(?: to By-law No\. (?=[^\n]*[0-9]).{1,60})?')
ANNEX_CAP = re.compile(r"^(?:ANEXO|ANEXOS|ANNEX|ANNEXE|ANLAGE|BIJLAGE)(?:\s+(?:[IVXLC]+|\d+|[ÚU]NICO))?\.?$")
CLOSE_WORDS = ("Palácio", "PALÁCIO", "Palacio", "PALACIO", "Gabinete", "GABINETE", "Sala das Sessões",
               "SALA DAS SESSÕES", "Prefeitura Municipal de", "PREFEITURA MUNICIPAL DE", "Paço Municipal",
               "PAÇO MUNICIPAL", "Dado en", "Dada en", "DADO EN", "DADA EN")
YEAR = re.compile(r"\b(?:1[89]|20)\d\d\b")
PAGE_LINE = re.compile(r"^(?:\d{1,6}|.*\bPoz\.\s*\d+)$")
OPEN_Q, SHUT_Q = "“«", "”»"
PT_SIGN = re.compile(r"\d{1,2} de [a-zç]+ de (?:19|20)\d\d\. [-–—] (?:A Diretora|O Diretor), .{1,180}\.")
FR_DATE = re.compile(r"Fait à [^,]{1,60}, [a-zéûô]{3,12} (?:19|20)\d\d\.?")
EXEC = '. En foi de quoi, ont apposé leur signature '
# Unmarked display matter after an act's numbered words. Match the whole display,
# not e.g. "Part 7, Division 3 is deleted" or "CAPÍTULO II de outra lei".
DIV_LINE = re.compile(
    r"(?:(?i:cap[ií]tulo|t[ií]tulo|secci[óo]n|se[cç][aã]o|part|division|chapter)\s+"
    r"(?:[IVXLCDM]+|\d+|[ÚU]NICO|[ÚU]NICA)(?:(?:\.[ªº]?|\s*[-–—:])(?:\s*([A-ZÀ-Þ].{0,176}))?)?"
    r"|[A-ZÇĞİÖŞÜ]{4,24} BÖLÜM|第[0-9一二三四五六七八九十百]+[編章節款](?:[　 ]+.{1,48})?)")
_LANGS = ('es', 'fr', 'en', 'de', 'vi', 'id', 'pt')
_ES_OPEN = formulas('es')
BARE_ART = re.compile(r"(?i:art(?:[ií]culo|igo|\.)?)\s*\d{1,4}[oº°ª]?\s*[-—–.:]*")
GERMAN = re.compile(r"[A-ZÄÖÜ][A-Za-zÄÖÜßäöü \-]{1,55}, (?:den |am )?\d{1,2}\.\d{1,2}\.\d{4}\.?")
TRANS = re.compile(r'TRANSITORIOS(?: \d{4})?')
ORDINAL = re.compile(r'(?:ART[IÍ]CULO )?(PRIMERO|SEGUNDO|TERCERO|CUARTO|QUINTO|SEXTO|S[ÉE]PTIMO|OCTAVO|NOVENO|D[ÉE]CIMO|[ÚU]NICO)(?:\.|[.—-])')
REMAINDER = re.compile(r'ANNEX\.\s+[A-Z]|Annexe : [A-Z]|RESERVATIONS AND DECLARA')


# Match only the division families for which the rendering has a distinct
# display. In particular a US Section line is not a French Section caption.
_SCHEDULES = tuple(map(re.compile, headings_for('en_schedule', default=False)))
_FORM = re.compile(r'Reg\.\s*\d+\s{3,}FORM\s+[A-Z0-9]{1,4}\s*$')
_RULE = re.compile(r'\s*_{6,}\s*$')
_DIVISIONS = tuple(map(re.compile, headings_for(
    'ko', 'nl', 'fr', 'de', 'hu_final', 'es_ord', 'id', 'us_cfr', default=False)))
_HEADS = (re.compile(DIV_LINE.pattern + r'\s*$'), _FORM) + _DIVISIONS + _SCHEDULES
# A certificate can recur on every page before the genuine tail. Only
# _certificate consumes it, after the division label has been found.
_TRAILS = trailing_for('es', 'de', 'en', 'pt')


def _shared(A, r, lines):
    if len(lines) < 2:
        return -1, None
    p, kind = close_span(A, *r, headings=_HEADS, trailing=_TRAILS, strip_md=True,
                         heading_max=200, bind_forward=(_RULE,))
    if kind:
        for i, (a, v) in enumerate(lines):
            if a >= p and v.strip():
                return i, kind
    return -1, None


def _schedule(lines, n, t):
    if _RULE.fullmatch(t):
        following = next((v.strip() for _, v in lines[n+1:n+5] if v.strip()), '')
        return _FORM.fullmatch(following)
    if any(p.fullmatch(t) for p in _SCHEDULES):
        for _, v in lines[n+1:n+8]:
            x = v.strip()
            if re.fullmatch(r'(?:Part|PART) (?:1|I)(?:: [A-Z].{0,100})?', x):
                return True
            if x and (len(x) > 240 or not x[0].isupper() or x.endswith(('.', ';'))):
                break
    return False


def _certificate(A, r, lines, n):
    # A printed signature verification pair, sometimes between the chapter
    # number and caption. Keep the page number with the certificate, not the title.
    if len(lines)-n > 20 or not any('Assinado por' in v for _, v in lines[n:]):
        return None
    p, why = close_span(A, lines[n][0], r[1], headings=(), trailing=('Assinado por',), strip_md=True)
    if why:
        for k in range(n+1, len(lines)-1):
            if (lines[k][0] >= p and re.match(r'Assinado por \d+ pessoas?:', lines[k][1].strip())
                    and lines[k+1][1].strip().startswith('Para verificar a validade das assinaturas')):
                j = k+2
                while j < len(lines) and (not lines[j][1].strip() or lines[j][1].strip().isdigit()):
                    j += 1
                if j < len(lines) and lines[j][1].strip().startswith('ESTADO DE '):
                    # A municipal masthead printed at the next page break.
                    if any(v.strip().startswith(('Fone/Fax', 'PREFEITURA MUNICIPAL')) for _, v in lines[j+1:]):
                        j = len(lines)
                return k, j
    return None


def _display(lines, n, t, cert):
    if t.endswith((';', ',', ':', '”', '»')) or _RULE.fullmatch(t) or _FORM.fullmatch(t):
        return False
    if any(p.fullmatch(t) for p in _SCHEDULES):
        return False
    if t.startswith(('Section ', 'SECTION ')) and not re.match(
            r'(?:Section|SECTION) (?:\d+|[IVXLCDM]+)(?:re|RE|ère|ERE|bis|ter|quater)?(?:\. - | : |$)', t):
        return False
    match = DIV_LINE.fullmatch(t)
    if match and not t[0].isupper() and t[0] != '第':
        return False
    if t.endswith('.') and (not match or match[1]):
        return False
    if cert:
        lines = lines[:cert[0]] + lines[cert[1]:]
    # The following caption may wrap or include a subdivision. Do not turn
    # a whole chapter of unsegmented text into a heading.
    if len(lines)-n > 16:
        return False
    rest = [v.strip() for _, v in lines[n+1:] if v.strip()]
    if len(rest) > 6 or any(len(x) > (250 if x.isupper() else 175) or x.endswith(';')
                           or re.match(r'\(?\d', x) for x in rest):
        return False
    for caption in rest:
        if caption.endswith('.') and not caption.isupper():
            # Short nominal titles after a chapter label, not an operative sentence.
            if (len(rest) != 1 or not t.startswith(('Capítulo ', 'Capitulo '))
                    or len(caption.split()) > 9 or not re.fullmatch(
                        r'(?:[A-ZÁÉÍÓÚÑ][a-záéíóúñ]*(?:ción|miento|ciones)|Disposiciones) [^.;:]{1,85}\.'
                        r'|[A-ZÁÉÍÓÚÑ][a-záéíóúñ]*(?:ción|miento), [^.;:]{1,85}\.', caption)):
                return False
    return bool(rest or not match or match[1] or t.isupper() or t[0] == '第')


_APPENDIX_ID = re.compile(r'LAMPIRAN(?:\s+[IVXLCDM\d]+)?\s*:?')


_ORDER = r'(?:Publique|Registre|Cumpra)-se'
_MUNICIPAL_ORDERS = re.compile(
    rf'{_ORDER}(?:[,;. ]+(?:e )?{_ORDER}){{0,2}}[,;.!]?|Publique-se na forma da lei\.', re.I)


_VN_SIGNED = re.compile(r'\([Đđ]ã ký\)')
_VN_OFFICE = re.compile(r'(?:KT\. THỦ TƯỚNG(?: CHÍNH PHỦ)? PHÓ THỦ TƯỚNG|THỦ TƯỚNG CHÍNH PHỦ) ')


def _vn_execution(lines, n, t):
    # A release can flatten the whole distribution list or put the signature
    # indicator after the final name. Do not cut at a title in running text.
    if n == len(lines)-1:
        if 'Nơi nhận' in t[:14]:
            return bool(re.fullmatch(r'Nơi nhận\s+:\s*-\s+.+;\s*-\s+.*Lưu:\s*.+', t))
        if not (t.endswith('ký)') or t.startswith(('KT.', 'THỦ TƯỚNG', '(Đã ký)', '(đã ký)'))):
            return False
        row = ' '.join(t.split())
        if m := _VN_OFFICE.match(row):
            row = row[m.end():]
        elif _VN_SIGNED.search(row):
            if not (row.startswith(('(Đã ký) ', '(đã ký) ')) or row.endswith((' (Đã ký)', ' (đã ký)'))):
                return False
            row = _VN_SIGNED.sub('', row, count=1).strip()
        else:
            return False
        words = row.split()
        return (2 <= len(words) <= 8 and words[0][0].isupper() and all(w.isalpha() for w in words)
                and (len(words) == 2 or all(w[0].isupper() for w in words)))
    if t == 'THỨ TRƯỞNG' and len(lines)-n <= 6:
        rest = [v.strip() for _, v in lines[n+1:] if v.strip()]
        return bool(len(rest) == 2 and _VN_SIGNED.fullmatch(rest[0]) and rest[1][0].isupper())
    return False


def _execution(lines, n, t):
    if len(lines)-n <= 25 and _MUNICIPAL_ORDERS.fullmatch(t):
        return True
    if len(lines)-n <= 16 and t == 'Sala das Sessões':
        place = next((v.strip() for _, v in lines[n+1:n+4] if v.strip()), '')
        if place.startswith('Câmara Municipal de ') and _PLACE.fullmatch(place):
            return True
    if (len(lines)-n <= 16 and len(t) <= 600 and
            t.startswith('Dado en la Residencia Oficial del Poder Ejecutivo Federal,') and
            ' días del mes de ' in t and ' mil ' in t and 'Rúbrica.' in t):
        return True
    if t == 'Ausgefertigt!':
        return any(YEAR.search(v) for _, v in lines[n+1:n+3])
    lang = execution_line(t, _LANGS)
    # A published distribution list can be a single line longer than the
    # table’s input limit. Only inspect its anchored Vietnamese opening.
    if len(t) > 400:
        lang = execution_line(t[:400], ("vi",))
    if lang:
        # The table identifies candidates. Some of these also introduce ordinary
        # prose, so require local dateline or punctuation evidence in those cases.
        line = t.lstrip(' #*>\t')
        physical_length = len(line)
        line = " ".join(line.split())
        prefix = line.casefold()
        if lang == 'vi':
            return len(lines)-n <= 60
        if lang == 'de' and line.startswith('Ausgefertigt:'):
            return any(YEAR.search(v) for _, v in lines[n:n+6])
        if lang == 'en':
            if prefix.startswith('given under '):
                return any(YEAR.search(v) for _, v in lines[n:n+9])
            if prefix.startswith('in witness '):
                return True
        if lang == 'es':
            # The generic bare imperatives and bare 'Dado en' are ambiguous.
            # Retain a specific table match, not just the shorter fallback.
            if any(m and len(m[0].split()) >= 3
                   for m in (rx.match(line) for rx in _ES_OPEN)):
                return True
        if lang == 'fr' and (' exemplaires' in prefix or prefix.startswith('en foi ')):
            return True
        if (physical_length <= 198 and ',' in line and YEAR.search(line) and
                ((lang == 'en' and prefix.startswith('done ')) or
                 (lang == 'es' and prefix.startswith(('firmado ', 'hecho ', 'dado ', 'dada '))) or
                 (lang == 'fr' and prefix.startswith(('fait ', 'signé '))) or
                 (lang == 'pt' and prefix.startswith(('palácio ', 'palacio '))))):
            return True
    if t in ('CHỦ TỊCH', 'THỦ TƯỚNG', 'BỘ TRƯỞNG') and 2 <= len(lines)-n <= 8:
        nxt = next((v.strip() for _, v in lines[n+1:] if v.strip()), '')
        return bool(nxt and not nxt[0].islower())
    if len(t) > 198:
        return False
    if lang == 'id' and t.lstrip(' #*>\t')[0].isupper():
        block = [v.strip().lower() for _, v in lines[n+1:n+16] if v.strip()]
        return bool(block and re.match(r'pada\s+tanggal', block[0]) and
                    (any(YEAR.search(v) for v in block[:2]) or
                     any(v.startswith('diundangkan di ') for v in block)))
    if n < len(lines) - 16:
        # Signature distance is measured to the next appendix, not through it.
        if not (t[0].isupper() and ',' in t and YEAR.search(t) and
                any(ANNEX_CAP.fullmatch(v.strip()) for _, v in lines[n+1:n+16])):
            return False
    if t.startswith(('Gabinete', 'GABINETE')) and not YEAR.search(t):
        block = ' '.join(v.strip() for _, v in lines[n:n+4] if v.strip())
        return bool(re.match(r'(?i:Gabinete (?:do|da) Prefeit)', block) and YEAR.search(block))
    if t[0].isupper() and ',' in t and YEAR.search(t):
        if not re.search(r'\d{4}[,;]', t):
            t = t.replace('–', '-').replace('—', '-')
            return GERMAN.fullmatch(t) or place_date_line(t, ('de','nl','hu','pt','es','it','fr'))
    return False


NUMBERED_SCHEDULE = re.compile(r'Schedule \d{1,4}(?:[—–][A-Z].{0,150})?')
SCHEDULE_REFERENCE = re.compile(r'\[(?:Clause |s\. ?)\d[0-9.()a-z]{0,32}\]')


def _attached(lines, n, t):
    # A heading backed by its own statutory reference, not a wrapped citation.
    if re.fullmatch('—{3,20}', t):
        n += 1
        if n < len(lines) and not lines[n][1].strip():
            n += 1
        if n >= len(lines):
            return False
        t = lines[n][1].strip()
    return (n + 1 < len(lines) and NUMBERED_SCHEDULE.fullmatch(t)
            and SCHEDULE_REFERENCE.fullmatch(lines[n + 1][1].strip()))


PATTERNS = (NUMBERED_SCHEDULE, SCHEDULE_REFERENCE, DIV_LINE, *formulas(*_LANGS), BARE_ART, GERMAN, TRANS, ORDINAL, REMAINDER, FR_DATE, PT_SIGN, INSTR_HEAD, PL_HEAD, DISP_LINE, ANNEX_PL, ANNEX_CAP, SCHEDULE, YEAR, PAGE_LINE)


def _word_start(t, w):
    return t.startswith(w) and (len(t) == len(w) or not t[len(w)].isalpha())


def _fold(s):
    return "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(ch))


def _break(t, raw, blank, state, sentence):
    """The kind of break a stripped line t opens, or None. raw: the line as printed; blank: a blank line is
    before it; state: None in the provision, else the kind of the piece now open."""
    if INSTR_HEAD.match(t):
        return "instr", {}
    if raw.startswith(" " * 20) and re.fullmatch(r"Załącznik [Nn]r\.? +[0-9]+", t):
        return "annex", {}
    if re.fullmatch(r"[^,\d/]{2,60}/[A-Z]{2}, +\d{1,2} de [a-zç]+ de \d{4}\.?", t) and (blank or sentence):
        return "trailing", {}
    if state == "annex" and (blank or raw[:1].isspace()) and len(t) <= 200 and ANNEX_PL_CAP.match(t):
        return "annex", {}                # the next attachment's caption block, not the end of this one (FX2)
    if state in ("annex", "instr"):
        return None
    if state is None and raw.startswith(" " * 20) and re.fullmatch(
            r"(?:Wicep|P)rzewodnicząc[ya](?: Rady (?:Gminy|Miejskiej|Miasta|Powiatu))?", t):
        return "trailing", {}
    if PL_HEAD.match(t):
        return "head", {}
    if state in (None, "disp") and (blank or raw[:1].isspace() or sentence):
        m = DISP_LINE.match(t)
        if m:
            return "disp", {"path": ["disp_%s:%s" % (_fold(m[1]), _fold(m[2]))], "label": t[:m.end(2)]}
    if not blank and not raw[:1].isspace():
        return None
    if blank and raw.startswith(" " * 12) and SCHEDULE.fullmatch(t):
        return "annex", {}
    if len(t) <= 200 and (ANNEX_PL.match(t) or ANNEX_CAP.match(t)):
        return "annex", {}
    if state != "trailing" and not t.endswith((";", ",", ":")) and len(t) <= 300 and any(_word_start(t, w) for w in CLOSE_WORDS) \
            and (YEAR.search(t) or (t.upper() == t and len(t) <= 80)):
        return "trailing", {}
    return None


def _title_follows(lines, n):
    """A number-only chapter line opens a heading only when its title follows: the next non-blank line
    starts with an upper-case letter and does not end as a sentence or list item does."""
    for _, ln in lines[n + 1:]:
        u = ln.strip(" \t\u3000\u00a0").lstrip("#* ").rstrip()
        if u:
            u = re.sub(r"^[:\-\u2013\u2014]\s*(?=\w)", "", u)   # ': Ustalenia dotyczące ...' (FX2)
            return u[:1].isupper() and not u.endswith((".", ",", ";", ":"))
    return False


def _trim(A, s, e):
    while s < e and A[s:s + 1] in (b" ", b"\n", b"\t"):
        s += 1
    while e > s and A[e - 1:e] in (b" ", b"\n", b"\t"):
        e -= 1
    return (s, e) if s < e else None


def _parallel_start(lines, end):
    """Two increasing lists, one aligned well to the right and already ahead of the left."""
    head = re.match(r'^#* *§ *([0-9]+)', lines[0][1])
    if not head:
        return None
    left, right = [], []
    adjacent = None
    for pos, raw in lines[1:]:
        if pos >= end:
            break
        # Two further section starts aligned in the right column of ongoing text.
        section = re.search(r'(?<! ) {12,}(§ *([0-9]{1,5})\. +\S)', raw)
        if section and section.start(1) >= 32 and raw[:section.start(1)].strip() and len(head[1]) <= 5:
            col = section.start(1)
            delta = int(section[2]) - int(head[1])
            if delta == 1:
                adjacent = col, pos + len(raw[:col].encode())
            elif delta == 2 and adjacent and abs(col - adjacent[0]) <= 4:
                return adjacent[1]
        m = re.match(r' {0,8}([0-9]{1,3})\) +', raw)
        if m:
            left.append(int(m[1]))
        m = re.search(r'(?<! ) {12,}([0-9]{1,3})\) +', raw)
        if m and m.start(1) >= 32:
            right.append((int(m[1]), m.start(1), pos + len(raw[:m.start(1)].encode())))
    if len(left) >= 2 and len(right) >= 2:
        a, b = right[:2]
        if (left[1] == left[0] + 1 and min(a[0], b[0]) > max(left)
                and b[0] == a[0] + 1 and abs(a[1] - b[1]) <= 4):
            return a[2]
    return None


_CHAIR = re.compile(r'(?:Wicep|P)rzewodnicząc[ya] Rady(?: (?:Gminy|Miejskiej|Miasta|Powiatu))?')
_MAYOR = re.compile('Prefeit[oa] Municipal', re.I)
_PLACE = re.compile(r'[^\d\n]{2,110}\b\d{1,2}º? de [a-zç]+ de \d{4}.*', re.I)
_PUBLICATION = re.compile(r'(?:(?:Publique|Registre|Cumpra)-se[.,;! ]*)+', re.I)
_APPENDIX_RULE = re.compile(r'LAMPIRAN(?:\s+[IVXLCDM\d]+)?\s*:?\s*PERATURAN\b')


# Polish signer blocks after the last sentence (FX2): the office on one or two lines, in any spelling of the council
# ('Przewodniczący Rady Gminy Brzeziny', 'Przewodnicząca Rady Miejskiej w Złotym Stoku:', 'Przewodniczący' over
# 'Rady Miejskiej w Pleszewie', 'PRZEWODNICZĄCY RADY'), then the name, with '(-)' / '/-/' and degrees ('mgr inż.').
_PL_UP = "A-ZĄĆĘŁŃÓŚŹŻ"
_PL_PLACE = r"(?: (?:[%s][\w.\-]*|w|we|i|nad|n\.))" % _PL_UP
_PL_OFFICE = re.compile(r"(?:(?:Wicep|P)rzewodnicząc[ya]|(?:WICEP|P)RZEWODNICZĄC[YA])"
                        r"(?: (?:Rady|RADY|Sejmiku|SEJMIKU)%s{0,7})?\s*:?" % _PL_PLACE)
_PL_OFFICE_REST = re.compile(r"(?:Rady|RADY|Sejmiku|SEJMIKU)%s{0,7}\s*:?|[%s][\w.\-]*%s{0,5}\s*:?"
                             % (_PL_PLACE, _PL_UP, _PL_PLACE))
_PL_NAME = re.compile(r"(?:\(\s*-\s*\)|/-/|\(\s*—\s*\))?\s*(?:(?:mgr|dr|hab\.|inż\.|prof\.|lek\.|med\.)\s*)*"
                      r"[%s][\w'’]+\.?(?:(?:\s+|\s*-\s*)[%s][\w'’]+){1,4}" % (_PL_UP, _PL_UP))
_PL_AFTER = ("Załącznik", "ZAŁĄCZNIK", "Za³¹cznik", "UCHWAŁA", "Uchwała Nr", "Uzasadnienie", "UZASADNIENIE",
             "Wicep", "Przewodnicz", "PRZEWODNICZ", "WICEP")
_PL_COUNCIL = ("Rady", "RADY", "Sejmiku", "SEJMIKU", "Miasta", "MIASTA", "Gminy", "GMINY", "Miejskiej", "MIEJSKIEJ",
               "Powiatu", "POWIATU")
_PL_RULE = re.compile(r"[-\u2013\u2014_]{3,}")


def _pl_signer(lines, n, t, sentence):
    """Line n opens a Polish signer block that closes the provision: after a finished sentence, the office (one line,
    or 'Przewodniczący' / 'Przewodniczący Rady' with the rest of the office on up to two lines), then one name line;
    after the name only blank lines, another signer, an attachment or instrument head, or a justification head."""
    if not sentence or len(t) > 90 or not _PL_OFFICE.fullmatch(t):
        return False
    rest = [(k, v.strip()) for k, (_, v) in enumerate(lines[n + 1:], n + 1) if v.strip()]
    i = 0
    while i < 2 and i < len(rest) and len(rest[i][1]) <= 70 and not t.endswith(":") \
            and _PL_OFFICE_REST.fullmatch(rest[i][1]) and (rest[i][1].startswith(_PL_COUNCIL)
                                                          or not _PL_NAME.fullmatch(rest[i][1])):
        i += 1
    if i >= len(rest) or not _PL_NAME.fullmatch(rest[i][1]) or len(rest[i][1]) > 80:
        return False
    after = rest[i + 1:]
    return not after or after[0][1].startswith(_PL_AFTER) or bool(_PL_RULE.match(after[0][1]))


def _mayoral(lines):
    """Locate the detached name above an office, including an adjacent dated place."""
    prior = []
    for n, (_, raw) in enumerate(lines):
        t = raw.strip()
        if not t:
            continue
        if len(prior) >= 2 and _MAYOR.fullmatch(t):
            at, name = prior[-1]
            k, prev = prior[-2]
            if (name.isupper() and 3 <= len(name) <= 98 and re.fullmatch(r"[\w .’'-]+", name)
                    and not name.startswith('ART.') and not re.search(r'\d', name)):
                if _PLACE.fullmatch(prev) or _PUBLICATION.fullmatch(prev):
                    at = k
                if at:
                    yield at
        prior = prior[-1:] + [(n, t)]


def _chair(lines, n, raw, t):
    if not _CHAIR.fullmatch(t):
        return False
    if raw.startswith(' '*20):
        return True
    block = []
    for _, v in lines[n+1:n+10]:
        if v.strip().startswith(('Załącznik', 'UCHWAŁA NR')):
            break
        block.append(v)
    else:
        if n+10 < len(lines):
            return False
    tail = '\n'.join(block).strip()
    return (2 <= len(tail.split()) <= 7 and (tail[0].isupper() or tail.startswith(('mgr ', 'dr '))) and
            not re.search(r'\d', tail) and re.fullmatch(r'[\s\w.\-]+', tail))


def _appendix(lines, n, t):
    if not t.startswith('LAMPIRAN'):
        return False
    if _APPENDIX_RULE.match(t):
        return True
    if _APPENDIX_ID.fullmatch(t):
        return next((v.strip().startswith('PERATURAN ') for _, v in lines[n+1:n+5] if v.strip()), False)
    return False


_ADOPTED = re.compile(
    r'Adopted this\s+(?:0?[1-9]|[12]\d|3[01])(?:(?:st|nd|rd|th)?[._]?)'
    r'(\s+day of\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)'
    r'\s*_?\s*[,\.]?\s*(?:19|20) *\d *\d\s*[.•]?)?')


def _adoption(lines, n, t, sentence):
    if len(lines)-n > 24 or not (m := _ADOPTED.fullmatch(t)):
        return False
    tail = [x.strip() for _, x in lines[n+1:] if x.strip()]
    if not tail:
        return sentence and bool(m[1])
    if any(re.match(r'(?i)(?:#|\(|\d+\.|(?:schedule|section|article|annex|appendix|exhibit)\b)', x) for x in tail):
        return False
    if m[1] and sentence and all(x in ('Mayor', 'City Auditor', 'City Clerk') for x in tail):
        return True
    return any(re.match(r'ATTEST\s*[:;•]', x.strip(), re.I) for _, x in lines[n+1:n+(14 if m[1] else 11)])


# An Irish schedule or annex head on a line of its own (FX2): 'Schedule 1', 'SCHEDULE', 'SECOND SCHEDULE', 'Annex 2'.
IE_SCHED_HEAD = re.compile(r"(?:(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH) )?"
                           r"(?:SCHEDULE|Schedule|ANNEX|Annex|APPENDIX|Appendix)(?: (?:\d{1,3}[A-Z]?|[A-Z]|[IVX]{1,5}))?\.?")


IE_DATED = re.compile(r"(?:GIVEN|Given|Dated|DATED|Made|Signed) this \d{1,2}(?:st|nd|rd|th)? day of [A-Z][a-z]+,? ?\d{4}\.?")
IE_FOOTNOTE = re.compile(r"\d{1,3}\s+\S")      # '1 OJ No. L 125, 14.5.2011, p.17.' below the signer
IE_NOTE = re.compile(r"EXPLANATORY (?:NOTE|MEMORANDUM)\.?|Explanatory (?:Note|Memorandum)\.?")


def ie_schedule_close(A: bytes, r):
    """The closing printed after an Irish instrument's last schedule (FX1c): from the seal or dating formula
    ('GIVEN under my Official Seal,' with a year within nine lines; 'Dated this 5th day of May, 1994.';
    'GIVEN this 30th day of November, 1993') on a line of its own after a blank line, outside quotation, past
    the schedule's head, to the end, the 'EXPLANATORY NOTE' after it a note of its own (or, with no formula, an
    'EXPLANATORY NOTE' line within the last 40 lines alone).  Quote marks are not counted: inch marks and OCR quotes
    unbalance them, and the formula must stand within 30 lines (footnote lines aside) of the note or the end.  Forms in a schedule
    print the formula with blanks ('Dated this ...... day of ......'), which never match.
    Returns ((start, cut), extras) or None."""
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    raw = text.split("\n")
    lines, pos = [], s0
    for v in raw:
        lines.append((pos, v))
        pos += len(v.encode("utf-8")) + 1
    start = None
    for n in range(2, len(lines)):
        t = lines[n][1].strip()
        if not t or lines[n-1][1].strip() or not lines[n-1][0] > s0:
            continue
        rest = [v.strip() for _, v in lines[n:] if v.strip()]
        if not (IE_DATED.fullmatch(t) or t.lower().startswith("given under ") and any(YEAR.search(v) for v in rest[:9])):
            continue
        k = next((j for j, v in enumerate(rest) if IE_NOTE.fullmatch(v)), len(rest))
        if sum(1 for v in rest[:k] if not IE_FOOTNOTE.match(v)) > 30:
            continue
        start = n
        break
    if start is None:                         # no formula: the note alone, near the end
        note = next((p for j, (p, v) in enumerate(lines) if j >= 2 and IE_NOTE.fullmatch(v.strip())
                     and not lines[j-1][1].strip() and sum(1 for _, w in lines[j:] if w.strip()) <= 40), None)
        if note is None or not (body := _trim(A, s0, note)):
            return None
        return body, [("note", *_trim(A, note, e0), None)]
    cut = lines[start][0]
    note = next((p for p, v in lines[start+1:] if IE_NOTE.fullmatch(v.strip())), None)
    body = _trim(A, s0, cut)
    if not body:
        return None
    extras = []
    if note is None:
        extras.append(("trailing", *_trim(A, cut, e0), None))
    else:
        if t := _trim(A, cut, note):
            extras.append(("trailing", *t, None))
        extras.append(("note", *_trim(A, note, e0), None))
    return body, extras


def close_provision(A: bytes, r, *, ordinance=False, vn_end=False, ie_last=False):
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return r, []
    lines, pos = [], s0
    for ln in text.split("\n"):
        lines.append((pos, ln))
        pos += len(ln.encode("utf-8")) + 1
    cuts, state, depth, blank = [], None, 0, False
    cap = None                                # (line, number) of the last attachment cut at a Polish caption block
    trans = body = sentence = False
    shared, reason = _shared(A, r, lines)
    cert = None
    # Only recover an unterminated amendment at a detached, corroborated
    # boundary; a matching closing quote in the tail rules out recovery.
    municipal = set(_mayoral(lines)) if 'municipal' in text.lower() else set()
    open_final = '“Art.' in text and 'entra em vigor' in text
    for n, (p, raw) in enumerate(lines):
        t = raw.strip(" \t\u3000\u00a0").lstrip("#* ").rstrip()
        if depth <= 0 and state is None and EXEC in raw and not any(q in raw for q in OPEN_Q):
            at = p + len(raw[:raw.index(EXEC)+2].encode())
            cuts.append(("trailing", at, {}))
            state = "trailing"
        recover = (depth == 1 and body and state is None and sentence and
                   ((n == shared and t.endswith(' BÖLÜM') and '“(' in text)
                    or (blank and open_final and YEAR.search(t) and place_date_line(t, ('pt',))))
                   and not any(q in A[p:e0].decode() for q in SHUT_Q))
        appendix = _appendix(lines, n, t)
        if n and t and (depth <= 0 or recover or (appendix and any(
                v.strip().startswith('NOMOR ') for _, v in lines[n+1:n+5]))):
            b = _break(t, raw, blank, state, sentence)
            if (ie_last and not b and blank and state in (None, 'annex') and body and IE_SCHED_HEAD.fullmatch(t)
                    and A[s0:p].count(b'"') % 2 == 0):
                b = 'annex', {}               # Irish schedules after the last provision (FX2)
            if state == 'trailing' and t.upper().rstrip('.') == 'EXPLANATORY NOTE':
                b = 'note', {}
            if state is None and (n in municipal or _chair(lines, n, raw, t) or _pl_signer(lines, n, t, sentence)):
                b = 'trailing', {}
            if appendix or (state == 'trailing' and t.startswith('LAMPIRAN') and _APPENDIX_ID.fullmatch(t)):
                b = 'annex', {}
            if state is None and not b and t[0].isupper():
                if t.startswith(("Dada en la Sala de Sesiones ", "Dado en la Sala de Sesiones ")) or FR_DATE.fullmatch(t):
                    b = "trailing", {}
                elif blank and len(t) <= 200 and "," in t and YEAR.search(t):
                    # The shared place/date grammar permits arbitrary text after a comma;
                    # restrict that tail here to a printed independence or civic anniversary.
                    x = t.replace(", Patrimônio Cultural Mundial,", ",")
                    if (not re.search(r"\d{4},", x) or re.search(r"\b(?:anos|Independência|República)\b", x)) \
                            and place_date_line(x, ("pt", "es", "fr")):
                        b = "trailing", {}
            # Portuguese series II: detached signature immediately before a publication id.
            if (state is None and blank and PT_SIGN.fullmatch(t)
                    and re.fullmatch(r"\s*\d{9}\s*", "\n".join(x for _, x in lines[n + 1:]))):
                b = "trailing", {}
            if b and b[0] == "head" and not _title_follows(lines, n):
                b = None
            if not b and body:
                if ordinance and state is None and t.startswith('Adopted this ') and _adoption(lines, n, t, sentence):
                    b = 'trailing', {}
                elif state is None and t.startswith(('Schedule ', '—')) and _attached(lines, n, t):
                    b = 'annex', {}
                elif state is None and n == shared and reason == 'heading':
                    if _schedule(lines, n, t):
                        b = 'annex', {}
                    else:
                        pair = _certificate(A, r, lines, n)
                        if _display(lines, n, t, pair):
                            b = 'head', {}
                            cert = pair
                elif cert and n == cert[0]:
                    b = 'trailing', {}
                elif cert and n == cert[1] and not t.startswith('ESTADO DE '):
                    b = 'head', {}
                elif state in (None, 'disp') and reason == 'trailing' and n == shared and (
                        t.startswith(('Die verfassungsmäßigen Rechte', 'Das vorstehende Gesetz wird hiermit ausgefertigt',
                                      'Given under my hand')) or
                        (t.startswith(('Dado en el recinto oficial de cabildo', 'Dada en el recinto oficial de cabildo',
                                       'Done at ', 'Palácio dos Bandeirantes')) and
                         any(YEAR.search(v) for _, v in lines[n:n+3]))):
                    b = 'trailing', {}
                elif state is None and sentence and len(lines)-n <= 20 and re.fullmatch(
                        r'(?:Dated|Made) this \d{1,2}(?:st|nd|rd|th)? day of [A-Z][a-z]+,? \d{4}\.?', t):
                    b = 'trailing', {}
                elif ie_last and state == 'annex' and blank and len(lines)-n <= 40 and (
                        IE_DATED.fullmatch(t) or t.lower().startswith('given under ')
                        and any(YEAR.search(v) for _, v in lines[n:n+9])):
                    b = 'trailing', {}            # the formula after the Irish schedules (FX1c)
                elif (state in (None, 'disp') or ie_last and state == 'annex') and (
                        _execution(lines, n, t) or vn_end and sentence and _vn_execution(lines, n, t)):
                    b = 'trailing', {}
                elif state is None and t == 'Editorial Note:' and blank:
                    b = 'note', {}
                elif state in (None, 'trailing') and REMAINDER.match(t):
                    b = 'annex', {}
                elif (state is None or trans) and TRANS.fullmatch(t):
                    trans = True
                    b = 'head', {}
                elif trans and state in ('head','disp') and (m := ORDINAL.match(t)):
                    b = 'disp', {'path':['disp_transitoria:' + _fold(m[1])], 'label':t[:m.end(1)]}
            if b and b[0] == "annex" and cap and (m_ := ANNEX_PL_BARE.fullmatch(t)) and m_[1].lower() == cap[1] \
                    and sum(1 for _, v in lines[cap[0] + 1:n] if v.strip()) <= 4:
                b = None                      # 'Załącznik Nr 2' under its caption 'Załącznik Nr 2 do Uchwały ...' (FX2)
            if b:
                at = p
                if b[0] == "annex":
                    m_ = ANNEX_PL_CAP.match(t)
                    cap = (n, m_[1].lower()) if m_ else None
                if b[0] == "instr":           # page numbers and the running head printed before the head
                    k = n
                    while k - 1 >= 1 and (not lines[k - 1][1].strip() or
                                          PAGE_LINE.match(lines[k - 1][1].strip())):
                        k -= 1
                    at = lines[k][0]
                    if cuts and at < cuts[-1][1]:
                        at = cuts[-1][1] if cuts[-1][1] < p else p
                cuts.append((b[0], at, b[1]))
                state = b[0]
        if t:
            sentence = t.endswith(('.', '。', '!', '.”', '.»'))
            if not body and not BARE_ART.fullmatch(t):
                body = True
            depth += sum(t.count(q) for q in OPEN_Q) - sum(t.count(q) for q in SHUT_Q)
        blank = not t
    mixed = _parallel_start(lines, cuts[0][1] if cuts else e0)
    if mixed is not None:
        cuts.insert(0, ('mixed', mixed, {}))
    if not cuts:
        return r, []
    own = _trim(A, s0, cuts[0][1])
    if own is None:
        return r, []
    pieces = []
    for i, (kind, at, info) in enumerate(cuts):
        q = _trim(A, at, cuts[i + 1][1] if i + 1 < len(cuts) else e0)
        if q and kind == "instr":
            from .display import interleave
            cut = interleave(A, *q)
            if cut:
                prior = _trim(A, q[0], cut)
                if prior:
                    pieces.append((kind, *prior, info))
                kind, q = "mixed", _trim(A, cut, q[1])
        if q:
            pieces.append((kind, q[0], q[1], info))
    return own, pieces
