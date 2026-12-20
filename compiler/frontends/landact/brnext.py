"""Brazil: the act's next article printed as a plain line inside the article before it (FX1, 18 Dec 2026).

Brazilian corpora mark most articles with '## Art. N' headings, yet print some only as a plain line, which the
splitter leaves inside the article before: 'Art. 10 - ...' after 'Art. 9º' (the ordinal sign stops at 9),
'Art. 34 Não sendo ...' in nineteenth-century decrees, the number glued to the first word ('Art.12Todas',
'Art. 26ºO'), or the ordinal sign read as '(' ('Art. 2( Este Decreto ...').

successors(lines, chunks) -> chunks
    Inside an article chunk 'art:N' (standard keys only), the lines that open with an article designator and
    continue its count one by one (N+1, N+2 ..., or the next letter suffix) open articles, when
      - the line starts a sentence: the line before ends a sentence or is a heading line;
      - the text before it in the article holds no amending instruction (quoted new wording stays) and no
        quotation left open;
      - the run links to the next article of the act (its number continues theirs), or the article is the
        act's last one;
      - no article of that number exists already in the same context.
    Markdown heading lines count as the same reading ('## Art. 3' over 'Art. 3º ...' is one opening).
"""
from __future__ import annotations

import re

_STD = {"path", "label_raw", "context", "a", "b"}
_ART = re.compile(r"^[ \t]*(?:#{1,6}[ \t]*)?(?:\*\*[ \t]*)?(Art(?:igo|\.)?[ \t]?([1-9][0-9]{0,3})"
                  r"(?:-([A-Z])(?=\.|[ \t]*[-–—][ \t]|[ \t]*$))?)"         # 'Art. 193-A.': a letter suffix
                  r"(?:\.?[ \t]?[º°](?![a-z])|o(?=[ \t.\-–])|\((?=[ \t.A-ZÀ-Ý\-–]))?"
                  r"(?:[ \t]*[-–—.:][ \t]*|[ \t]+|(?=[A-ZÀ-Ý])|$)")
_START = re.compile(r"[A-ZÀ-Ý(\"“]")
_PATH = re.compile(r"art:([1-9][0-9]{0,3})([a-z]?)$")
_END = ".;:!?)”\"»"
_HEAD = re.compile(r"^(?:CAP[ÍI]TULO|Cap[íi]tulo|SE[ÇC][ÃA]O|Se[çc][ãa]o|SUBSE[ÇC][ÃA]O|Subse[çc][ãa]o|T[ÍI]TULO|"
                   r"T[íi]tulo|LIVRO|Livro|PARTE|Parte)\b")
# an amending instruction: the text after it is new wording of another act
_AMEND = re.compile(r"(?i)passa(?:m)?\s+a\s+(?:vigorar|viger|ter|constar)|seguintes?\s+reda|acrescid|acrescentad|"
                    r"nova\s+reda|seguintes\s+altera|fica(?:m)?\s+(?:alterad|modificad|inserid|includ)|a\s+vigorar|"
                    r"reda[cç][aã]o\s*:|alteraç[õo]es\s*:|seguinte\s+teor|redação\s+dada|seguinte\s+forma|"
                    r"renumerad|transformad[oa]s?\s+em")


def _mark(line, nxt_line):
    m = _ART.match(line)
    if not m:
        return None
    rest = line[m.end():]
    if rest.strip():
        if not _START.match(rest.lstrip()):
            return None
    elif not (line.lstrip().startswith("#") or _START.match(nxt_line.lstrip() or "x")):
        return None
    return int(m[2]), (m[3] or "").lower(), m[1].strip()


def _follows(cur, n, s):
    if n == cur[0]:
        return bool(s) and ord(s) == (ord(cur[1]) + 1 if cur[1] else ord("a"))
    return n == cur[0] + 1 and not s


def _sentence_end(t):
    t = t.strip().lstrip("#").strip().strip("*").strip()
    if not t:
        return True
    if t[-1] in _END or _HEAD.match(t):
        return True
    letters = [ch for ch in t if ch.isalpha()]
    return len(t) <= 120 and len(letters) >= 3 and all(ch.isupper() for ch in letters)


def _open_quote(text):
    return text.count("“") > text.count("”") or text.count('"') % 2 == 1


def successors(lines, chunks):
    taken = {(tuple(c.get("context") or []), c["path"][0]) for c in chunks if c.get("path")}
    arts = []
    for c in chunks:
        p = c.get("path") or []
        m = _PATH.match(p[0]) if len(p) == 1 else None
        arts.append((int(m[1]), m[2]) if m else None)
    out = []
    for k, c in enumerate(chunks):
        cur = arts[k]
        if cur is None or not set(c) <= _STD:
            out.append(c)
            continue
        nxt = next((x for x in arts[k + 1:] if x is not None), None)
        pieces, run = [], cur
        prev = lines[c["a"]] if c["a"] < len(lines) else ""
        for i in range(c["a"] + 1, min(c["b"], len(lines))):
            t = lines[i]
            if not t.strip():
                continue
            nl = next((lines[j] for j in range(i + 1, min(c["b"], len(lines))) if lines[j].strip()), "")
            mk = _mark(t, nl)
            if (mk and _follows(run, mk[0], mk[1]) and (nxt is None or (mk[0], mk[1]) < nxt)
                    and _sentence_end(prev)):
                body = "\n".join(lines[c["a"]:i])
                if _AMEND.search(body) or _open_quote(body):
                    break
                if (tuple(c.get("context") or []), "art:%d%s" % (mk[0], mk[1])) in taken:
                    break
                pieces.append((i, mk))
                run = (mk[0], mk[1])
            prev = t
        if pieces and nxt is not None and not _follows(run, nxt[0], nxt[1]):
            pieces = []
        if not pieces:
            out.append(c)
            continue
        out.append(dict(c, b=pieces[0][0]))
        for n, (i, mk) in enumerate(pieces):
            path = "art:%d%s" % (mk[0], mk[1])
            taken.add((tuple(c.get("context") or []), path))
            out.append(dict(path=[path], label_raw=mk[2], context=list(c.get("context") or []), a=i,
                            b=pieces[n + 1][0] if n + 1 < len(pieces) else c["b"]))
    return out



# ---- closing lines at the end of the act's last article (FX1) ------------------------------------------------
_MONTHS = r"(?:janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|ag[oô]sto|setembro|outubro|novembro|dezembro)"
_DATE = (r"(?:em\s+|aos\s+|de\s+)?\d{1,2}\s*(?:º|°|o)?\s*(?:dias?\s+do\s+m[êe]s\s+)?(?:de\s+)?" + _MONTHS +
         r"(?:\s+(?:de|do|" + _MONTHS + r")){0,3}\s*(?:de\s+)?(?:[12]\d{3}|[12]\.\d{3})")
_UF = r"(?:\s*[-–—/]\s*[A-Z]{2}|\s*\([A-Z]{2}\)|,\s*[A-Z]{2}(?=\s*,))?"
_PLACE_DATE = re.compile(r"(?i)^[A-ZÀ-Ý][A-Za-zÀ-ÿ'’´`.\s/-]{1,80}?" + _UF.replace("(?i)", "") + r"\s*,\s*" + _DATE +
                         r"\s*(?:[.;,]\s*(?:\d{1,3}\s*\.?\s*[º°].*|[A-ZÀ-Ý].{0,140})?)?\s*$")
_OFFICE = re.compile(r"^(?:Gabinete|GABINETE|Pal[áa]cio|PAL[ÁA]CIO|Pa[çc]o|PA[ÇC]O|Sala das Sess|SALA DAS SESS|"
                     r"Centro Administrativo|CENTRO ADMINISTRATIVO|Prefeitura Municipal|PREFEITURA MUNICIPAL|"
                     r"C[âa]mara Municipal|C[ÂA]MARA MUNICIPAL|Assembl[ée]ia Legislativa|ASSEMBL[ÉE]IA LEGISLATIVA|"
                     r"Plen[áa]rio|PLEN[ÁA]RIO)\b")
_FORMULA = re.compile(r"(?i)^(?:registre-se|publique-se|cumpra-se|d[êe]-se ci[êe]ncia|comunique-se)\b")
_TITLE = re.compile(r"(?i)^[-–\s*]*(?:prefeit[oa]|vice-prefeit[oa]|presidente|presidenta|governador[a]?|"
                    r"secret[áa]ri[oa]|vereador[a]?|chefe\s+de\s+gabinete|procurador[a]?|diretor[a]?|ministr[oa]|"
                    r"1[º°]\s+secret|primeir[oa]\s+secret)\b")
_SIGNED_TAIL = re.compile(r"\d{4}\s*[.;,]\s*[A-ZÀ-Ý][A-ZÀ-Ý'’´.\s-]{3,60}\s+(?:Prefeit|Presidente|Governador|Secret[áa]ri)")
_NAME = re.compile(r"^[A-ZÀ-Ý][A-ZÀ-Ý'’´.\s-]{3,60}$")


def _signer(t):
    t = t.strip().strip("*").strip()
    if not t or len(t) > 90:
        return False
    if _TITLE.match(t) and not t.endswith((",", ";")) and len(t.split()) <= 10:
        return True
    return bool(_NAME.match(t)) and 2 <= len(t.split()) <= 7


_FINAL = re.compile(r"(?i)entra(?:r[áa])?\s+em\s+vigor|revogad[oa]s?\b|revogam-se|revoga-se|publique-se|cumpra-se")
_SIGNED_DOC = re.compile(r"(?i)^(?:documento\s+assinado\s+(?:digital|eletr)|[A-ZÀ-Ý][A-Za-zÀ-ÿ'’´ ./-]{1,60},\s*"
                         r"datad[oa]\s+e\s+assinad[oa])")
_LINK = {"de", "da", "do", "dos", "das", "e", "d'", "d’"}


def _name_like(t):
    """'Mauro Vargas Candemil', 'RAMON WOLLINGER': a person's name on its own line."""
    t = t.strip().strip("*").strip()
    ws = t.split()
    if not 2 <= len(ws) <= 7 or len(t) > 60 or t[-1:] in ".;:,!?" or re.search(r"[\d§()/]", t) or _ART.match(t):
        return False
    return all(w[:1].isupper() or w.lower() in _LINK for w in ws) and sum(w[:1].isupper() for w in ws) >= 2


# 'Santa Helena 05 de agosto de 2024.', 'Massaranduba (SC) em 01 de dezembro de 2026.': a short place without its comma
_PLACE_BARE = re.compile(r"^(?P<p>[A-ZÀ-Ý][A-Za-zÀ-ÿ'’´`.\s/-]{1,50}?)" + _UF + r"\s+(?i:" + _DATE + r")\s*[.;]?\s*$")
_NOT_PLACE = re.compile(r"(?i)\b(?:lei|decreto|vigor|entra|prazo|partir|data|dia|at[ée]|desde|vig[êe]ncia|efeitos|"
                        r"publica|retroag|revoga|resolu|portaria|artigo|art|contar|aplica|produz)\b")


def _place_date(t):
    if len(t) > 220 or _ART.match(t):
        return False
    if _PLACE_DATE.match(t) and len(t.split(",")[0].split()) <= 12:
        return True
    m = _PLACE_BARE.match(t)
    return bool(m) and len(m["p"].split()) <= 5 and not _NOT_PLACE.search(m["p"])


def closing_start(A, r):
    """Byte offset where the closing matter opens inside the last article: the place and date line
    ('Porto Belo - SC, aos 28 dias do mês de abril de 2016.', 'Assembléia Legislativa do Estado de
    Pernambuco, em 11 de outubro de 1979.'), the office line before it ('Gabinete do Prefeito Municipal de' /
    'Campo Alegre/SC, 19 de Dezembro de 2014.'; 'Centro Administrativo Municipal de Concórdia.' over the
    signer), the publication formula before them ('Registre-se, publique-se e cumpra-se.'), or a signer block
    alone (name in capitals, office). The line follows a finished sentence, outside any quotation, and a
    signer or a date corroborates it."""
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    rows, pos = [], s0
    for ln in text.split("\n"):
        if ln.strip():
            rows.append((pos, ln.strip(" \t ").lstrip("#* ").rstrip()))
        pos += len(ln.encode("utf-8")) + 1
    if len(rows) < 2:
        return None
    seen = rows[0][1]
    for k in range(1, len(rows)):
        p, t = rows[k]
        prev = rows[k - 1][1]
        nxt = [x[1] for x in rows[k + 1:k + 4]]
        opened = _open_quote(seen)
        final = bool(_FINAL.search(seen))         # the act's final clause (entry into force, repeal) is printed
        seen += "\n" + t
        if opened or not t:
            continue
        rest = len(rows) - k - 1
        corroborated = (rest == 0 or any(_signer(x) or _name_like(x) for x in nxt)
                        or bool(_SIGNED_TAIL.search(t.split(",", 1)[-1])))   # '..., 4 de abril de 2024. NAME Prefeito'
        if _place_date(t) and corroborated and (prev[-1:] in _END or final):
            return p
        if prev[-1:] not in _END:
            continue
        if final and _SIGNED_DOC.match(t):
            return p                              # 'Documento assinado digitalmente ...', 'Canoinhas/SC, datado e assinado ...'
        if final and _name_like(t) and nxt and _TITLE.match(nxt[0]):
            return p                              # 'Mauro Vargas Candemil' / 'Prefeito Municipal' after the final clause
        if _OFFICE.match(t) and len(t) <= 160 and (re.search(_DATE, t, re.I) or any(
                re.search(_DATE, x, re.I) for x in nxt[:2]) or (nxt and _signer(nxt[0])) or rest == 0):
            return p
        if _FORMULA.match(t) and len(t) <= 120 and any(_place_date(x) or _OFFICE.match(x) for x in nxt[:2]):
            return p
        if _signer(t) and rest <= 6 and all(_signer(x[1]) for x in rows[k:]) and any(
                _TITLE.match(x[1]) for x in rows[k:]):
            return p
    return None


# ---- the letterhead printed again on every page (FX1) --------------------------------------------------------
_OFFICE_HEAD = re.compile(r"^(?:GOVERNO|Governo|ESTADO|Estado|MUNIC[ÍI]PIO|Munic[íi]pio|PREFEITURA|Prefeitura|C[ÂA]MARA|"
                          r"C[âa]mara|GABINETE|Gabinete|SECRETARIA|Secretaria|PODER|Poder|ASSEMBL[ÉE]IA|Assembl[ée]ia)\b")
_PAGE_MARK = re.compile(r"(?i)^(?:fls?\.?\s*#+|fl\.\s*#+|p[áa]gina\s*#+(?:\s*de\s*#+)?|#+\s*de\s*#+)$")
_BODY_START = re.compile(rb"(?m)^#{1,6}[ \t]*Art|^Art(?:igo|\.)?[ \t]?\d")


def _head_key(t):
    return re.sub(r"\s+", " ", re.sub(r"\d", "#", t.strip())).strip()


def _head_line(t):
    k = _head_key(t)
    if not 3 <= len(k) <= 90 or k[-1:] in ".;:,":
        return False
    if _PAGE_MARK.match(k):
        return True
    letters = [ch for ch in k if ch.isalpha()]
    return (len(letters) >= 6 and bool(_OFFICE_HEAD.match(k)) and not _ART.match(k)
            and (all(ch.isupper() for ch in letters) or len(k.split()) <= 6))


@__import__("functools").lru_cache(maxsize=4)
def _letterhead(data):
    """Keys of the lines that print the document's letterhead or page mark again: a short office line
    ('GOVERNO DO ESTADO DO ESPÍRITO SANTO', 'Gabinete do Governador', 'ESTADO DE SANTA CATARINA') standing
    in the head of the document before its first article and again lower down, or a page mark ('FL.02',
    'fls. 3') printed at least twice."""
    text = data.decode("utf-8", "replace")
    m = _BODY_START.search(data)
    head_end = len(data[:m.start()].decode("utf-8", "replace")) if m else 0
    first, count = {}, {}
    pos = 0
    for ln in text.split("\n"):
        if _head_line(ln):
            k = _head_key(ln)
            first.setdefault(k, pos)
            count[k] = count.get(k, 0) + 1
        pos += len(ln) + 1
    return frozenset(k for k, n in count.items()
                     if n >= 2 and (first[k] < head_end or _PAGE_MARK.match(k)))


def letterhead_spans(data, a, b):
    """(start, end) byte spans of the letterhead lines inside [a, b)."""
    keys = _letterhead(data)
    if not keys:
        return
    pos = a
    for ln in data[a:b].split(b"\n"):
        t = ln.decode("utf-8", "replace")
        if t.strip() and _head_key(t) in keys:
            s = pos + (len(ln) - len(ln.lstrip()))
            e = pos + len(ln.rstrip())
            if s < e:
                yield s, e
        pos += len(ln) + 1
