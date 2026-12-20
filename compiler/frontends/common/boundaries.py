"""Conservative repair of contiguous *own* text, never a parent envelope.

split_points returns relative UTF-8 byte starts, excluding the host at 0.
partition returns half-open extents: use the original bytes without stripping,
assign separators to the preceding extent. For a provision-file family, last
means last substantive provision of this stream, not last line of an excerpt.
The caller is responsible for excluding structured quotes, forms and contents.
No node keys here: emit as usual through the family adapter before keying.
"""
from __future__ import annotations

import re
from datetime import date
from typing import NamedTuple

from compiler.tests.shared import absorb
from . import furniture


class Point(NamedTuple):
    offset: int
    kind: str


def partition(text: str, points, host: str = "provision") -> tuple[tuple[int, int, str], ...]:
    """Turn relative starts into disjoint ranges, checking every boundary."""
    raw = text.encode()
    prev, kind = 0, host
    out = []
    for off, nxt in points:
        if not prev < off < len(raw) or raw[off] & 192 == 128:
            raise ValueError("unordered or invalid UTF-8 boundary")
        out.append((prev, off, kind))
        prev, kind = off, nxt
    if raw:
        out.append((prev, len(raw), kind))
    return tuple(out)


_PAIRS = dict(absorb._QUOTE_PAIRS + (
    ('»', '«'), ('›', '‹'), ('‚', '‘'), ('｢', '｣'), ('〝', '〞'),
    ("‘", "’"), ("‹", "›"), ("\"", "\""), (chr(39), chr(39))))
_QUOTES = re.compile("[" + re.escape("".join(_PAIRS.keys()) + "".join(_PAIRS.values())) + "]")


def _quotes(stack, line):
    for m in _QUOTES.finditer(line):
        c = m[0]
        i = m.start()
        if c in (chr(39), "’") and i and line[i-1].isalnum() and line[i+1:i+2].isalnum():
            continue
        if stack and c == stack[-1]:
            stack.pop()
        elif c in _PAIRS:
            if c == chr(39) and i and line[i-1].isalnum():
                continue
            stack.append(_PAIRS[c])


def _languages(lang, country):
    if country.split(":")[-1].upper() == "BE":
        return {"fr", "de", "nl"}
    return {lang.lower().split("-")[0]} if lang and lang != "und" else set()


def _accept(languages, tag):
    return not languages or bool(languages.intersection(tag.split("/")))


# Evidence requirements on a signature hit, NOT alternative start markers.
_TEMPLATE = re.compile(r"_{2}|\.{3}|…|\[\s*\]|\b(?:day of|le)\s*[.,]?$", re.I)
_DATE = re.compile(r"\b\d{1,4}(?:er|st|th|nd|rd|º|°)?\b|\bd[ií]as?\b|\bdia[s]?\b", re.I)


def _signature(line, marker, following):
    if _TEMPLATE.search(line) or len(line) > 750:
        return False
    m = marker.casefold().translate(_ACCENTS)
    tail = line[len(marker):].strip()
    if m.startswith(('aprovad', 'promulgad', 'assinad', 'visto e', 'san jose,')):
        lang = 'es' if m.startswith('san jose,') else 'pt'
        if m.startswith('visto e'):
            if not tail.startswith('de Ministros de '):
                return False
            tail = tail[len('de Ministros de '):]
        return (not following[:1].islower() and bool(re.fullmatch(
            r'(?:0?[1-9]|[12]\d|3[01])(?:\.?º)? de (?:' + furniture._MONTHS[lang] +
            r') de \d{4}\.?', tail, re.I)))
    if m.startswith(('geschehen', 'unterzeichnet')):
        return (not following[:1].islower() and bool(re.fullmatch(
            r'(?:[A-ZÀ-Þ][\w-]*(?:,? (?:den|am))? )?(?:0?[1-9]|[12]\d|3[01])\. (?:' +
            furniture._MONTHS['de'] + r') \d{4}\.?', tail)))
    if m == 'голова верховної ради україни':
        return not tail and following[:1].isupper()
    if m.startswith('ordiniamo'):
        return 'munito del sigillo dello Stato' in tail and 'sia inserito' in tail
    if m == 'given under my seal':
        return bool(re.search(r'\bthis \d{1,2}(?:st|nd|rd|th) day of \w+ \d{4}\.?$', tail, re.I))
    if m.startswith(("minister ", "ausgefertigt", "given under")):
        return (m.startswith("given under") and
                bool(re.search(r"(?i)\b(?:hand|seal)\b", line)))
    if m.startswith(("zaradek", "starosta", "mistostarosta")):
        return not line[len(marker):].strip(" .:,")
    if m.startswith("budapest"):
        return furniture.place_date_line(line, ["hu"])
    if m in {"le president de la republique,", "le president de la republique",
             "le premier ministre,", "le premier ministre", "il presidente della repubblica",
             "minister", "communiqué"}:
        return False
    if m.startswith(("comun", "publiquese", "regi", "cump")):
        return bool(re.search(r"(?i)\b(?:ejecutivo|promulgación|registro oficial)\b", line))
    if m.startswith(('dado', 'dada')):
        if (not following[:1].islower() and re.fullmatch(
                r'la Presidencia de la República, San José, a las [\w ]{2,70} horas? del [\w ]{2,36} de (?:'
                + furniture._MONTHS['es'] + r') del dos mil(?: [\w ]{2,35})?\.', tail)):
            return True
        # Iberian execution formulas can give the day entirely in words.
        place = line[len(marker):].strip()
        if not place[:1].isalpha() or not (place[:1].isupper() or
                re.match(r'(?:el|la|o|a) [A-ZÀ-Þ]', place) or
                place.casefold().startswith('la sala de sesiones')):
            return False
        year = re.search(r'\b\d{4}\b', line)
        if year and (line[year.end():].lstrip(' .,:;–-')[:1].islower() or following[:1].islower()):
            return False
    if m.startswith(('fait a', 'donne a', 'gegeven te', 'gedaan te', 'dated at')):
        place = line[len(marker):].lstrip(" '’")
        if m in ("fait a", "donne a") and place.startswith("u "):
            place = place[2:]
        if not place[:1].isupper() and not re.match(r'(?:la |au |l[’\x27])[A-ZÀ-Þ]', place):
            return False
    if m.startswith('dated this') and not line[len(marker):].lstrip()[:1].isdigit():
        return False
    if m.startswith(('fait', 'donne', 'berlin', 'bonn', 'gegeven', 'gedaan', 'geschehen',
                     'unterzeichnet', 'gegeben', 'dated', 'made', 'palacio', 'brasil', 'wien', 'bern')):
        # A dateline is not a date in a continuing sentence. An uppercase
        # office or signature may follow, as may a second calendar date.
        year = re.search(r'\b\d{4}\b', line)
        if not year:
            if not m.startswith(('fait', 'donne')):
                return False
            date = line + (' ' + following if following else '')
            return bool(re.search(r', le \d{1,2}(?:er)? (?:' + furniture._MONTHS['fr'] +
                                  r')(?: \d{4})?\.?$', date, re.I))
        if following[:1].islower():
            return False
        rest = line[year.end():].lstrip(' .,:;–-')
        if rest[:1].islower():
            # Two calendars on the same execution line. The source sometimes
            # repeats a letter. Require the second date, not just any number.
            second = re.match(r'corr[r]?espondant au \d{1,2}(?:er)? (?:' + furniture._MONTHS['fr'] +
                              r') \d{4}\b', rest, re.I)
            if not second or rest[second.end():].lstrip(' .,:;–-')[:1].islower():
                return False
    if m.startswith(("fait", "donne", "palacio", "brasil", "berlin", "bonn", "wien", "bern",
                     "geschehen", "unterzeichnet", "gegeben", "gegeven", "gedaan", "dado", "dada", "dated", "made", "budapest")):
        return bool(_DATE.search(line) and not re.search(r"(?i)\b(?:demande|application|request|intervals?|under section)\b", line))
    if m.startswith("in witness"):
        return bool(re.search(r"(?i)\b(?:whereof)\b", line))
    return True


# Run the same detector on normalised headings; never modify the source.
_ACCENTS = str.maketrans({"Á": "A", "á": "a", "à": "a", "é": "e", "É": "E", "í": "i", "Í": "I"})


_FOLDED = [(tag, re.compile(rx.pattern.translate(_ACCENTS)))
           for tag, rx in absorb._COMPILED['signature']
           if tag in ('fr', 'pt', 'cs/sk/hu') and rx.pattern.translate(_ACCENTS) != rx.pattern]


def _match(start):
    hit = absorb.match_line(start)
    if not hit and start:
        for tag, rx in _FOLDED:
            m = rx.match(start)
            if m:
                return 'signature', tag, m[0].strip()
        for key in furniture.trailing_for('cs'):
            if start.startswith(key):
                return 'signature', 'cs', key
    # EU Section A ... C. 'Section 1' is also a provision (id/ms).
    if start.lower().startswith('section ') and re.fullmatch(r'\w+ (?:[A-Z]|\d+)', start):
        for tag, rx in absorb._COMPILED['division']:
            if rx.fullmatch(start[:-1] + '1'):
                return 'division', tag, start
    return hit


def _caption(s):
    return bool(s and len(s) <= 135 and not s[0].islower()
                and not s.endswith(('.', ';', ',')) and '. ' not in s)


def _parallel_table(lines, i, marker):
    """Release a second table only within a matched appropriation pair."""
    _, first, left = lines[i]
    if (left < 10 or first != marker or not first.endswith(' 1') or not first.isupper()
            or len(lines) < i+8 or lines[i+1][1] != '(Section 2)' or not lines[i+2][1].isupper()):
        return None
    amount = re.compile(r'\b\d{1,3}(?:,\d{3})+(?:\.\d\d)?$')
    column = re.compile(r'(?:^|\s{2,})\d{1,3}(?:,\d{3})+(?:\.\d\d)?(?=\s{2,}|$)')
    stack = []
    second = None
    figures = False
    for j in range(i+1, len(lines)):
        off, title, indent = lines[j]
        if absorb._INSERT.search(title):
            return None
        _quotes(stack, title)
        hit = absorb.match_line(title)
        if hit:
            if (second or stack or hit != ('annex', 'en', first[:-1]+'2') or title != hit[2]
                    or j < i+4 or len(lines) < j+4 or indent < 10 or abs(indent-left) > 4
                    or not amount.search(lines[j-1][1]) or lines[j+1][1] != '(Section 3)'
                    or not lines[j+2][1].isupper()):
                return None
            second = Point(off, 'annex')
        elif second and column.search(title):
            figures = True
    return second if figures else None


def _division(start, marker, after, n):
    # Only trailing division titles. Never move following articles into one.
    suffix = start[len(marker):].lstrip(' .:–—-')
    return (n == 0 and (not suffix or _caption(suffix)) or
            n == 1 and not suffix and _caption(after))


def _annex(start, marker, after):
    suffix = start[len(marker):].strip()
    if (' ' not in marker and re.match(r'\d+\.\d+\.', after)
            or re.match(r'(?i)publicad[ao]\s+n[ao]\b', after)):
        return False
    if not suffix or not suffix.strip('.:;'):
        return bool(after and not after[0].islower() or
                    not after and ' ' in marker and not suffix)
    return (_caption(suffix) and
            (suffix.isupper() or suffix.startswith(('-', '—', '–', ':', '. '))))


def _annex_word(word):
    return any(rx.fullmatch(word) or word.endswith(('s', 'S')) and rx.fullmatch(word[:-1])
               for _, rx in absorb._COMPILED['annex'])


def _publication(s):
    """Signed BE records often flatten caption and text to one line."""
    m = re.match(r'(\w+)(/\w+)?[.:]?\s+(.+)', s)
    if not m or not _annex_word(m[1]) or m[2] and not _annex_word(m[2][1:]):
        return False
    rest = m[3].lstrip(': ')
    if rest.startswith(('à l’arrêté ', "à l'arrêté ", 'à la convention collective ',
                        'à la décision ')):
        return True
    rest = re.sub(r'^(?:[IVX]+|\d+)[.:]?\s+', '', rest)
    rest = rest.lstrip('-–—*« ')
    if rest.startswith('FÖDERALER ÖFFENTLICHER DIENST '):
        return False
    return rest[:1].isupper() and len(rest) > 2 and not rest.startswith('II ')


def _subscriber_end(prev, prior):
    # Only as context for a confirmed BE annex; never a boundary on its own.
    if prev.endswith('.)') or (prev.endswith(':') and 'Les signataires :' in prev):
        return True
    return bool(re.search(r'\b[A-Z]\. [A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ -]{1,60}$', prev)
                and (',' in prev or re.search(r'\bBruxelles,? le \d', prior)))


def _inline(line):
    # Only after punctuation, anchored to a whitespace-delimited token.
    for m in re.finditer(r'[.!?]\s+(?=\w)', line):
        if _REF.search(line, 0, m.start()+1):
            continue
        tail = line[m.end():]
        # Flattened first ordinal in a signed checklist, not an ordinary
        # reference or a form label. Still require the detector's annex noun.
        head = tail.partition(' ')[0]
        ordinal = (tail.startswith(head+' 1re : Liste de contrôle ')
                   and head[:1].isupper() and _annex_word(head))
        if ordinal or _publication(tail):
            q = []
            _quotes(q, line[:m.end()])
            if not q:
                return len(line[:m.end()].encode())
    return 0


_REF = re.compile(r'(?:\b(?:e\.g|i\.e|cf|sec|art|v|no|abs|lit|nr|vgl|s|p)\.)$', re.I)


def _article(hit, start, following):
    if not hit or hit[0] != 'provision' or len(hit[2]) > 50:
        return None
    marker = hit[2]
    if hit[1] == 'ko' and not start[len(marker):].startswith('('):
        return None  # joint omission notices and cross-references
    if re.search(r'\d\.\d', marker):
        return None
    rest = start[len(marker):].lstrip('º°.–—-: ')
    if not rest:
        rest = following
    if re.match(r'(?:Of the|Of this|Du présent)\b', rest):
        return None
    if not rest or rest[:1].islower() or rest[:1].isdigit():
        return None
    # Extract the numeral, not an initial C/I/V in the name of the label.
    m = re.search(r'\d{1,8}(?!\d)', marker)
    if not m or m.start() and marker[m.start()-1].isdigit():
        return None
    return marker[:m.start()].strip(), int(m[0])  # bounded decimal token, including Thai digits


def _margin(line, country):
    # Narrow publisher wrappers around PAGE_NO. Never take a reference to a
    # page in running text, or a title with no large tabular margin.
    if country == 'US':
        m = re.fullmatch(r'V[ec]r\. *(?:\d{4}-\d{1,2}|\d\d-\d\d-\d\d) (\w+ (\d+) of (\d+))', line)
        return bool(m and furniture.PAGE_NO.fullmatch(m[1]) and 0 < int(m[2]) <= int(m[3]))
    if country == 'IN':
        cols = re.split(r' {8,}', line)
        if len(cols) == 3 and cols[1].endswith(' Act') and cols[1][:1].isupper():
            left, _, right = cols
            ref = r'\d{4} *: *[A-Z][a-z]{1,5} [IVXLCDM]+'
            return bool((re.fullmatch(ref+r'\]', left) and right.isdecimal() and furniture.PAGE_NO.fullmatch(right))
                        or (re.fullmatch(r'\['+ref, right) and left.isdecimal() and furniture.PAGE_NO.fullmatch(left)))
    return False


def _pages(lines, pages, country):
    strings = [t for _, t, _ in lines]
    out = set()
    if pages[-1] >= 2:
        # Require a repeated margin on at least three explicit page starts.
        repeated = furniture.running_furniture(strings, pages, edge=1)
        out.update(i for i in repeated if i and pages[i] != pages[i-1]
                   and (strings[i].isupper() or furniture.PAGE_NO.match(strings[i])))
    for i, t in enumerate(strings):
        if i and country in ('IN', 'US') and _margin(t, country):
            out.add(i)
        if (i and t[0].isalpha() and len(t) < 45 and furniture.PAGE_NO.fullmatch(t)
                and len(re.findall(r'\d+', t)) == 2):
            out.add(i)
    return out


def _order(line):
    # Narrow OCR correction for a possible first item only. Still require
    # two continuous detector matches and an operative notification below.
    return re.sub('^Article ler :', 'Article 1er :', line)


def _first_order(n, line, after):
    return (n == ('Article', 1) and ':' in line and ':' in after
            and _article(absorb.match_line(after), after, '') == ('Article', 2)
            and re.search(r'\b(?:notifi\w*|transmis\w*|adress\w*)\b', after))


def _br_date(line):
    # Only on a matched signature in the final operative paragraph.
    m = re.match(r'Bras[íi]lia, (\d{1,2}) de ', line)
    return (m and 1 <= int(m[1]) <= 31 and line.endswith('.')
            and not re.search('[;,]', line[m.end():])
            and furniture.place_date_line(line, ['pt']))


def _panel(lines, i, prev):
    # Keep the verb with its subject, even if the publisher wraps a word.
    if prev not in ('ISTO POSTO', 'POSTO'):
        return False
    subject = ''.join(t for _, t, _ in lines[i+1:i+4]).replace(' ', '')
    return (subject.startswith('osMinistrosda') and
            'TurmadoTribunalSuperiordoTrabalho' in subject[:85])


def _br_command(line):
    return re.sub(r'(?i)\b(intimem?) +-se\b', r'\1-se', line.replace('\u200e', ''))


def _br_signature(line, after, n):
    after = _br_command(after)
    if n > 1 or (n and line.casefold() != 'publique-se.'):
        return False
    return bool((not n and line.casefold() == 'publique-se.') or
                re.fullmatch(r'(?i)Publique-se(?:\.| e)?\s*intimem?-se\.?', line)
                or (line.casefold() == 'publique-se.' and
                    re.fullmatch(r'(?i)intimem?-se\.?', after)))


def _inline_title(line):
    for m in re.finditer(r'\.\s+((\w+) Introduction)\s+(?=\d{1,3}\. [A-Z])', line):
        hit = absorb.match_line(m[2].upper())
        if hit and hit[:2] == ('judgment', 'en'):
            q = []
            _quotes(q, line[:m.start()])
            if not q:
                return (Point(len(line[:m.start(1)].encode()), 'heading'),
                        Point(len(line[:m.end()].encode()), 'paragraph'))
    return ()


def _judgment_title(start, marker):
    return (len(start) < 90 and not start[len(marker):].strip(' :')
            and not start.endswith(('.', ',', ';')))


def _block_start(lines, i, marker, country, floor):
    # With a confirmed office or dateline, look back to the first line of
    # that same closing block. Never revisit a quote or an earlier split.
    if (country == 'PT' and marker.startswith('Promulgad') and i > floor+1
            and (i+1 == len(lines) or lines[i+1][1] == 'Publique-se.')
            and lines[i-2][1].endswith('.') and lines[i-1][1].endswith('.')):
        groups = lines[i-1][1][:-1].split(' - ')
        head = groups[0]
        hit = absorb.match_line(head)
        if hit and hit[:2] == ('signature', 'pt') and hit[2].startswith('Visto e'):
            if (head[len(hit[2]):] == ' de Ministros.' or _signature(head, hit[2], '')):
                groups = groups[1:]
        if 2 <= len(groups) <= 6 and all(
                2 <= len(g.split()) <= 8 and g[:1].isupper()
                and sum(w.istitle() for w in g.split()) >= 2
                and all(w.istitle() or w in ('de', 'da', 'do', 'dos', 'das', 'e')
                        for w in g.split()) for g in groups):
            return lines[i-1][0]
    if (country == 'PT' and marker.startswith('Assinad') and i > floor+1
            and lines[i-2][1].endswith('.') and i+1 < len(lines)):
        # Only with the corresponding office immediately following the date.
        org = re.fullmatch(r'Ministério (d[aeo]s? [^.,]{3,64})\.', lines[i-1][1])
        if org and lines[i+1][1].startswith(('O Ministro '+org[1]+', ', 'A Ministra '+org[1]+', ')):
            return lines[i-1][0]
    if country == 'CZ' and marker in furniture.trailing_for('cs') and i > floor+1:
        name = lines[i-1][1].split()
        if 3 <= len(name) <= 8:
            for j in (-1, -2):
                hit = absorb.match_line(' '.join(name[j:]))
                if (hit and hit[:2] == ('signature', 'cs/sk/hu') and hit[2].startswith('v.')
                        and len(name[:j]) >= 2 and all(w[0].isupper() for w in name[:j])
                        and lines[i-2][1].endswith('.')):
                    return lines[i-1][0]
    if country == 'DE' and marker.endswith(', den'):
        for j in range(max(floor+1, i-5), i):
            if lines[j][1].startswith(furniture.trailing_for('de')):
                block = ' '.join(t for _, t, _ in lines[j:i])
                # A terminal stop scanned as a comma only with both complete
                # execution sentences and the following dated place line.
                if (lines[j-1][1].endswith(',') and block == (
                        'Die verfassungsmäßigen Rechte des Bundesrates sind gewahrt. '
                        'Das vorstehende Gesetz wird hiermit verkündet.')):
                    return lines[j][0]
                if (lines[j-1][1].endswith('.') and len(block) <= 280
                        and block.endswith(('verkündet.', 'ausgefertigt.'))):
                    return lines[j][0]
    return lines[i][0]


def _municipal_pair(lines):
    # Two consecutive annex labels repeating a long bylaw title and each
    # ending in a section anchor, not an inline reference to either annex.
    pair = []
    for i, (_, t, _) in enumerate(lines):
        m = re.fullmatch(r'(\w+ ([12])) (zur Satzung .{16,}) \(zu § \d+\)', t)
        if m:
            hit = absorb.match_line(m[1])
            if hit and hit[:2] == ('annex', 'de/nl') and hit[2] == m[1]:
                pair.append((i, m[2], m[3]))
    if (len(pair) == 2 and pair[0][1] == '1' and pair[1][1] == '2'
            and pair[0][2] == pair[1][2] and pair[0][0]
            and lines[pair[0][0]-1][1].endswith('.')):
        return {r[0]: 'annex' for r in pair}
    return {}


def _signed_dateline(line):
    # A terminal subscription with a full day and an inline signatory.
    date, sep, by = line.partition(' - ')
    return (sep and re.fullmatch(r'Rio de Janeiro, (?:[1-9]|[12]\d|3[01]) de [A-Z]\w+ de 18\d\d\.', date)
            and furniture.place_date_line(date, ['pt']) and 3 <= len(by.split()) <= 9
            and by.endswith('.') and by[0].isupper()
            and all(w in ('de', 'da', 'do', 'e', 'das', 'dos') or w.isalpha() and w.istitle()
                    for w in by[:-1].split()))


def _outer_parts(rows, hits):
    # Resolve the outer display **only** around a verified title series.
    # Titles restart at I; intervening parts may have only numbered items.
    parts = [j for j, r in enumerate(rows) if r.text.startswith('PARTE ')]
    if not (3 <= len(parts) <= 10 and parts[0] and parts[0]+2 == hits[0]):
        return []
    roman = ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X')
    for i, j in enumerate(parts):
        end = parts[i+1] if i+1 < len(parts) else len(rows)
        if (rows[j].text != 'PARTE '+roman[i] or j+2 >= end or rows[j].quoted
                or not rows[j+1].text[:1].isupper() or rows[j+1].quoted
                or rows[j+2].hit and rows[j+2].text != 'TITULO I'):
            return []
    return parts


def _municipal_date(t, lines, i):
    # A municipal dateline echoed verbatim by its separate publication line.
    name, sep, rest = t.partition(', aos ')
    if not sep or not name.isupper() or ' DO MUNICÍPIO DE ' not in name:
        return False
    date = rest.partition(',')[0]
    return (furniture.place_date_line(name+', '+date, ['pt']) and
            any(x.startswith('Publicada na ') and x.endswith(', em '+date+'.')
                for _, x, _ in lines[i+1:i+14]))


def _execution(t):
    # Require two distinct shared signer marks around the subscription.
    issuer, *signers = furniture.signer_marks('ar')
    if issuer in t:
        for m in re.finditer(r'\.\s+', t):
            tail = t[m.end():]
            for token in signers:
                date, sep, sub = tail.partition(' '+token+':')
                if (sep and issuer in sub and ' في ' in date and len(date.split(' في ')[0].split()) <= 2
                        and furniture.place_date_line(date, ['ar'])):
                    q = []
                    _quotes(q, t[:m.end()])
                    if not q:
                        return len(t[:m.end()].encode())
    return 0


def _regional_annexes(lines):
    """CZ: require matching citations, two sequential annex and page numbers."""
    out = {}
    prev = None
    for i in range(2, len(lines)-1):
        page, title, caption = (lines[j][1] for j in (i-1, i, i+1))
        if not page.isdecimal() or not furniture.PAGE_NO.fullmatch(page):
            continue
        m = re.fullmatch(r'(\w+) číslo (\d{1,3}) (nařízení [\w -]{1,65} kraje \d{1,4}/\d{4})', title)
        if not m or not _caption(caption):
            continue
        hit = absorb.match_line(f'{m[1]} č. {m[2]}')
        if not hit or hit[0] != 'annex':
            continue
        n = int(m[2])
        if prev and prev[1:] == (int(page)-1, n-1, m[3]) and (n == 2 or prev[0] in out):
            for j in (prev[0], i):
                out[j-1] = 'furniture'
                out[j] = 'annex'
        prev = (i, int(page), n, m[3])
    return out


def _branch(line):
    m = absorb._PARA['paren'].match('('+line)
    return int(m[1]) if m else None


# Match the detector's CJK labels on a layout-normalised view. Validate the
# *whole* remaining line here: neither attached particles nor case endings
# are captions. Never use the normalised text for offsets or emitted labels.
_EAST = {'JP': 'ja', 'CN': 'zh', 'TW': 'zh', 'KR': 'ko'}
_NUM = absorb._K
_EAST_EDIT = re.compile(r'次の(?:よう|とおり)に(?:改め|加え)|(?:修改|改)为[：:]|다음과 같이 (?:개정|신설|변경)')


def _supplement_date(s):
    m = re.fullmatch(r'\[([0-9]{4})([-.]) *([0-9]{1,2})\2 *([0-9]{1,2})\.?\]', s)
    if not m:
        return False
    try:
        date(int(m[1]), int(m[3]), int(m[4]))
    except ValueError:
        return False
    return True


def _ko_history(line):
    """Split off a validated editorial date list, not a date in a rule."""
    before, sep, note = line.rpartition('<')
    if not sep or not note.endswith('>') or len(note) > 120:
        return line, ''
    tag, _, dates = note[:-1].replace(', ', ',').rpartition(' ')
    if tag not in ('', '개정', '삭제', '장 신설'):
        return line, ''
    for stamp in dates.split(','):
        m = re.fullmatch(r'(\d{2}|\d{4})\.(\d{1,2})\.(\d{1,2})\.?', stamp)
        if not m:
            return line, ''
        try:
            date(2000+int(m[1]) if len(m[1]) == 2 else int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            return line, ''
    return before.rstrip(), tag or 'date'


def _ko_end(line):
    body, history = _ko_history(line)
    if history == '개정':
        return body.endswith('.')
    if history == 'date':
        hit = absorb.match_line(body)
        return hit and hit[:2] == ('provision', 'ko') and body[len(hit[2]):].strip() == '삭제'
    return False


def _ko_division(line):
    body, history = _ko_history(line)
    hit = absorb.match_line(body)
    if not hit or hit[:2] != ('division', 'ko'):
        return None
    if body == hit[2] and history == '삭제':
        return hit[2]
    if history in ('', '개정', '장 신설') and _east_title(body, '', 'KR', False) == 'heading':
        return hit[2]
    return None


def _ko_tail(lines, i):
    """Terminal Korean heading(s), or dated supplements with a commencement clause."""
    off, line, _ = lines[i]
    if len(lines) <= i+2:
        marker = _ko_division(line)
        if marker:
            if len(lines) == i+1:
                return (Point(off, 'heading'),)
            second = _ko_division(lines[i+1][1])
            n = re.search(r'\d+', marker)
            if (second and n and len(n[0]) < 6 and _ko_history(line)[1] == '삭제'
                    and second == marker[:n.start()]+str(int(n[0])+1)+marker[n.end():]):
                return (Point(off, 'heading'), Point(lines[i+1][0], 'heading'))
    if len(lines) > i+1:
        after = lines[i+1][1]
        if ('[' in line and line.endswith(']') and _supplement_date(line[line.index('['):])
                and _east_title(line, after, 'KR', False) == 'annex'
                and re.fullmatch(r'(?:① \(시행일\) )?이 조례는 공포한 날부터 시행한다\.', after)):
            return (Point(off, 'annex'),)
    return ()


def _east_title(line, after, code, series):
    lang = _EAST[code]
    if len(line) > 140 or _QUOTES.search(line):
        return None
    view = line.replace('（', '(').replace('）', ')')
    if lang == 'ja':
        view = re.sub(r'^付(?=\s*則)', '附', view)
        view = re.sub(r'^(.)(?:\s+)(則)', r'\1\2', view)
    if lang == 'ko':
        view = re.sub(r'^(.)(?:\s+)(칙)', r'\1\2', view)
    # Only the detector can license a division. Permit a missing space
    # before a short all-kanji caption, never a particle or a sentence.
    if lang == 'ja' and not after:
        compact = re.fullmatch(r'(.' + _NUM + r'.)([一-龥]{2,18})', view)
        if compact and compact[2] not in {'参照', '関係', '以下', '以上', '準用', '適用', '改正', '削除'}:
            view = ' '.join(compact.groups())
    hit = absorb.match_line(view)
    if hit and hit[0] == 'division' and lang in hit[1].split('/'):
        title = view[len(hit[2]):].strip()
        if (not after and re.fullmatch(r'[一-龥ぁ-んァ-ヶ가-힣々・\s]{1,40}', title)
                and not re.search(r'^(?:[のをがは]|から|に[よ基]|的|에 |에따라)|(?:따라|한다|规定执行)$', title)):
            return 'heading'
        return None
    if after.startswith(('の', 'を', 'により', 'に定め', '所列', '所载', '规定', '에 ', '에따라', '을 ', '를 ', '의 ')):
        return None
    framed = lang == 'ko' and view.startswith('[')
    if framed:
        view, end, caption = view[1:].partition(']')
        if not end or (caption and not re.fullmatch(r'\s+[가-힣0-9ㆍ·()\s]{1,60}', caption)):
            return None
        if re.search(r'^(?:에|을|를|으로|의)\s|(?:따라|한다|따른)$', caption.strip()):
            return None
    # Extract just a potential two-character heading stem. Its existence,
    # language and class must all be certified by the shared detector.
    stem, tail = view[:2], view[2:].strip()
    tag = absorb.match_line(stem)
    if not tag or tag[0] != 'annex' or lang not in tag[1].split('/') or tag[2] != stem:
        return None
    if lang == 'ko':
        if not framed and stem.endswith('칙') and _supplement_date(tail):
            return 'annex'
        if (framed or series and stem.endswith('지')) and re.fullmatch(r'(?:제\s*)?\d{1,3}\s*호\s*서식', tail):
            return 'annex'
        if not framed and (re.fullmatch(r'(?:\d{1,3}|서식)?', tail)
                or re.fullmatch(r'〈(?:개정 )?\d{4}[.ㆍ] ?\d{1,2}[.ㆍ] ?\d{1,2}\.?(?: (?:조례|규칙) 제\d+호)?〉', tail)):
            return 'annex'
    elif lang == 'zh':
        if not tail or re.fullmatch(_NUM, tail):
            return 'annex'
    else:
        if re.fullmatch(r'(?:第?' + _NUM + r'(?:[―－-]' + _NUM + r')?)?'
                        r'(?:\(第[第0-9０-９一二三四五六七八九十百千〇条項号の、及び・からまで\s]{2,45}関係\))?', tail):
            return 'annex'
        if re.fullmatch(r'\((?:昭和|平成|令和|大正)[元0-9０-９一二三四五六七八九十百〇年月日]{2,18}'
                        r'(?:[一-龥]{1,10}第' + _NUM + r'号抄?)?\)', tail):
            return 'annex'
    return None


def split_points(text: str, lang: str = "", country: str = "", last: bool = False,
                 *, host: str = "provision") -> tuple[Point, ...]:
    """Screen with the detector's marker table, then veto unsafe repairs.

    Pass one whole leaf (not a substring inside a quotation). lang may be empty
    for multilingual collections. Only a terminal host can release a signature.
    A trailing division title is emitted as heading, not as a container.
    For host='judgment', operative articles use 'provision'. After furniture or
    court headings, an explicit host ('paragraph' for courts) resumes the text.
    Use host='judgment_note' only for a separate judicial note, never a rule.
    """
    code = (country or '').split(':')[-1].upper()
    region = code.split('-')[0]
    east = region in _EAST and host in ('provision', 'paragraph')
    east_series = False
    be = code == 'BE'
    signed = host == 'signature'
    if host == 'judgment' and (country or '').upper() == 'QA' and ' Introduction ' in text and len(text.splitlines()) == 1:
        return _inline_title(text)
    if not text or (not (be and signed) and not (last and code == 'LB')
                    and '\n' not in text and '\r' not in text and '\f' not in text):
        return ()
    languages = _languages(lang or '', country or '')
    if host == 'provision' and code == 'HU' and _accept(languages, 'hu') and text.lstrip().startswith('## '):
        points = _numbered_caption(text)
        if points:
            return points
    if last and host == 'provision' and code == 'RU' and _accept(languages, 'ru') and re.match(
            r'(?:## )?\d+\. (?:Контроль за |Настоящее решение )', text.lstrip()):
        rows = list(_rows(text, code))
        signature = _authority(rows, len(rows))
        if signature:
            return (Point(signature.start, 'signature'),)
    if last and host == 'provision' and code in ('RU', 'IN', 'MS', 'GB'):
        blocks = _display_blocks(text, code, languages, attachments=True)
        if blocks:
            return tuple(Point(x, k) for x, _, k in blocks[1:])
    lines = []
    pages = []
    off = page = 0
    for physical in text.splitlines(keepends=True):
        line = physical.strip()
        if line:
            lines.append((off, line, len(physical.encode()) - len(physical.lstrip().encode())))
            pages.append(page)
        page += physical.endswith('\f')
        off += len(physical.encode())
    if not lines:
        return ()
    note = host == 'judgment_note'
    court = host == 'judgment' or note
    floor = 0
    hu_cite = None
    branch = None
    listing = False
    country = code
    regional = (_regional_annexes(lines) if last and host == 'provision' and country == 'CZ'
                and ' číslo ' in text and ' kraje ' in text else {})
    if last and host == 'provision' and country == 'DE' and 'zur Satzung ' in text:
        regional = _municipal_pair(lines)
    furniture_lines = _pages(lines, pages, country)
    stack, points = [], []
    prev = ''
    body = prior_annex = resume = False
    seq = None
    enact = False
    for i, (off, line, indent) in enumerate(lines):
        start = absorb._PREFIX.sub('', line, count=1)
        if resume:
            points.append(Point(off, 'note' if note else 'paragraph' if court else host))
            resume = False
        intro = note and country == 'FR' and line.endswith((
            'branches suivantes :', 'demandes suivantes dans leur dispositif :'))
        form = country == 'US' and line in ('Check ONE of the following three boxes:', 'complete the following:')
        if east and not stack and _EAST_EDIT.search(line):
            break
        if be and not stack and re.search(r"\bcomme suit\s*:\s*$", line, re.I):
            break  # replacement schedules remain in the amending article
        if not stack and not intro and not form and absorb._INSERT.search(line):
            break  # no reliable end to an unquoted amendment block
        safe = not stack and not line.startswith(('>', '|'))
        if not safe or _QUOTES.search(line) or points and points[-1].offset >= lines[floor][0]:
            floor = i
        if i in regional and body and safe:
            points.append(Point(off, regional[i]))
            prior_annex = True
            continue
        if note and country == 'FR' and safe:
            num = _branch(line)
            pair = (num == 1 and prev.endswith(';') and line.startswith('1) ALORS QUE ')
                    and line.endswith(';') and i+1 < len(lines)
                    and lines[i+1][1].startswith('2) ALORS QUE '))
            if (num and ((num == 1 and listing) or pair or
                         (branch and num == branch+1 and prev.endswith(';') and
                          re.match(r'\d+\) ALORS\b', line)))):
                points.append(Point(off, 'note'))
            if num:
                branch = num
            listing = intro
        complete = prev.endswith(('.', '!', '?', '。', '！', '？'))
        after = lines[i+1][1] if i+1 < len(lines) else ''
        if (east and region == 'KR' and safe and body and not east_series
                and _accept(languages, 'ko') and _ko_end(prev)):
            tail = _ko_tail(lines, i)
            if tail:
                points.extend(tail)
                if tail[-1].kind == 'heading':
                    break
                east_series = prior_annex = True
                prev = line
                continue
        if (east and safe and body and (complete or east_series)
                and _accept(languages, _EAST[region])):
            title = _east_title(start, after, region, east_series)
            if title and not (east_series and title != 'annex'):
                points.append(Point(off, title))
                east_series = True
                prior_annex = True
                prev = line
                continue
        if (i in furniture_lines and safe and not signed
                and (not prior_annex or host == 'annex' and _margin(line, country))):
            points.append(Point(off, 'furniture'))
            resume = True
            continue
        if last and safe and not signed and host == 'provision':
            if country == 'LB' and _accept(languages, 'ar'):
                within = _execution(line)
                if within:
                    points.append(Point(off+indent+within, 'signature'))
                    break
            if (country == 'BR' and _accept(languages, 'pt') and body and complete
                    and (_municipal_date(line, lines, i) or
                         i == len(lines)-1 and _signed_dateline(line))):
                points.append(Point(off, 'signature'))
                break
        if be and safe and not court:
            if (body and (signed or host == 'provision' and
                          (complete or _subscriber_end(prev, lines[i-2][1] if i > 1 else '')))
                    and not absorb._WRAP_END.search(prev) and _publication(start)):
                points.append(Point(off, 'annex'))
                break
            if signed:
                within = _inline(line)
                if within:
                    points.append(Point(off+indent+within, 'annex'))
                    break
        if court:
            start = _order(start)
            if country == 'BR':
                start = _br_command(start)
        hit = _match(start)
        if east and hit and hit[0] in ('annex', 'division') and hit[1] in ('zh/ja', 'ko'):
            hit = None  # stricter whole-line test above
        if (hit and hit[0] == 'division' and host == 'provision' and safe and body
                and _accept(languages, hit[1]) and not _QUOTES.search(start)
                and not absorb._WRAP_END.search(prev)):
            marker = hit[2]
            if (region == 'VN' and hit[1] == 'vi' and complete and start == marker
                    and len(lines) == i+3 and all(
                        s.isupper() and len(s) >= 6 and _caption(s) and not _QUOTES.search(s)
                        and not _match(s) for _, s, _ in lines[i+1:])):
                points.append(Point(off, 'heading'))
                break
            if (region == 'RO' and hit[1] == 'ro' and start.startswith(marker + '. ')
                    and _caption(start[len(marker)+2:])):
                # An initial chapter following a multi-line instrument title,
                # or a terminal one separated only by a printed filename.
                mast = (marker.endswith(' I') and i >= 3 and all(
                    s.isupper() and not _QUOTES.search(s) for _, s, _ in lines[i-3:i]))
                filename = (i >= 2 and lines[i-2][1].endswith('.')
                            and re.fullmatch(r'[A-Z]{2,6} \d{1,5}\.doc', prev))
                if not after and (mast or filename):
                    points.append(Point(off, 'heading'))
                    break
                if (complete and len(lines) == i+2 and after.startswith('1. Serviciul ')
                        and _caption(after[3:]) and not _QUOTES.search(after)):
                    points.extend((Point(off, 'heading'), Point(lines[i+1][0], 'heading')))
                    break
        if (hit and hit[:2] == ('annex', 'hu') and hit[2] == start
                and country == 'HU' and last and host == 'provision' and _accept(languages, 'hu')
                and safe and body and re.fullmatch(
                    r'az? \d+/\d{4}\. \([IVX]+\. \d{1,2}\.\) (?:Korm\. rendelethez|OGY határozathoz)', after)):
            # After an office line or a terminal sentence, require a complete
            # immediately following act citation. Subsequent tables must agree.
            office = i >= 2 and lines[i-2][1].endswith(' s. k.,') and prev.endswith(('miniszter', 'miniszterelnök'))
            if (not prior_annex and (complete or office)) or hu_cite == after:
                hu_cite = after
                points.append(Point(off, 'annex'))
                prior_annex = True
                prev = line
                continue
        if court and not hit and start.istitle() and len(start) < 60:
            alt = absorb.match_line(start.upper())
            if alt and alt[0] == 'judgment':
                hit = alt
        if (court and country == 'FR' and safe and body and hit and hit[:2] == ('judgment', 'fr')
                and _accept(languages, 'fr')):
            # Cassation notes sometimes print the first sentence on the
            # caption line. Keep the space with the title and resume the note.
            if (note and complete and hit[2].endswith(' :') and start.startswith('Sur les ')
                    and line == start and start[len(hit[2]):].startswith(' En application de ')
                    and not _QUOTES.search(hit[2])):
                points.append(Point(off, 'heading'))
                points.append(Point(off+indent+len(hit[2].encode())+1, 'note'))
                hit = None
            elif (not note and not after and start == hit[2] and start.endswith(',')
                  and start.startswith('Sur la demande de ') and not _QUOTES.search(start)
                  and re.search(r'\d €,$', prev)):
                points.append(Point(off, 'heading'))
                break
            elif start == 'AUX MOTIFS QUE':
                hit = None  # often introduces an embedded quotation
        if host == 'judgment' and country == 'BR' and safe and body and _accept(languages, 'pt'):
            if hit and hit[0] == 'judgment' and start.upper() == 'ACORDAM':
                if start == 'ACORDAM' and _panel(lines, i, prev):
                    points.append(Point(off, 'paragraph'))
                # Other panels can be quoted inside a vote without delimiters.
                hit = None
            if complete and re.match(r'^[IVX]{1,5} [–-] ', start):
                title = start.split(' ', 2)[2]
                alt = absorb.match_line(title)
                if (alt and alt[0] == 'judgment' and title == alt[2] == 'DISPOSITIVO'
                        and after.startswith('Ante o exposto,')):
                    hit, start = alt, title
            if (last and complete and not after and hit and hit[0] == 'signature'
                    and _br_date(start)):
                points.append(Point(off, 'signature'))
                break
        if not i and host == 'provision' and not (be and start.startswith('§')):
            seq = _article(hit, start, after)
        if (hit and body and safe and not absorb._WRAP_END.search(prev)
                and (complete or (enact and hit[0] in ('annex', 'division'))
                     or (signed and hit[0] == 'annex')
                     or (court and prev.endswith(';')))):
            cls, tag, marker = hit
            ok = _accept(languages, tag)
            if (cls == 'provision' and not note and not signed and not prior_annex and ok
                    and (court or host == 'provision') and not _REF.search(prev)):
                n = _article(hit, start, after)
                if n and ((seq and n == (seq[0], seq[1]+1))
                          or (court and not seq and _first_order(n, start, after))):
                    points.append(Point(off, 'provision'))
                    seq = n
            if court and ok and cls == 'judgment' and _judgment_title(start, marker):
                points.append(Point(off, 'heading'))
                resume = True
            if court and country == 'BR' and cls == 'signature' and last and _br_signature(start, after, len(lines)-i-1):
                points.append(Point(off, 'signature'))
                break
            if not court and (ok or (cls == 'division' and 'en' in languages
                                     and marker.lower().startswith('section '))):
                if cls == 'annex' and not prior_annex and _annex(start, marker, after):
                    points.append(Point(off, cls))
                    if tag == 'en' and host == 'provision':
                        second = _parallel_table(lines, i, marker)
                        if second:
                            points.append(second)
                    break
                if (cls == 'division' and country == 'EU' and tag == 'en'
                        and len(lines) == i+4 and start == marker and _caption(after)):
                    # Two division levels with separate captions. Require a
                    # complete terminal pair rather than guessing from case.
                    other, title = lines[i+2][1], lines[i+3][1]
                    second = _match(other)
                    if (second and second[0] == 'division' and second[2] == other
                            and other.lower().startswith('section ') and _caption(title)
                            and not _QUOTES.search(after)):
                        points.extend((Point(off, 'heading'), Point(lines[i+2][0], 'heading')))
                        break
                # KY running heads carry the following section number and short title.
                if (country == 'KY' and marker.lower().startswith('section ')
                        and after.endswith((' Law', ' Act'))):
                    break
                if cls == 'division' and _division(start, marker, after, len(lines)-i-1):
                    points.append(Point(off, 'heading'))
                    break
                if (cls == 'signature' and last and not signed and host == 'provision'
                        and (tag != 'lv/lt/ee' or not after[:1].islower()) and _signature(start, marker, after)):
                    points.append(Point(_block_start(lines, i, marker, country, floor), cls))
                    signed = True
        enact = (safe and country in ('AR', 'AR-B') and hit and hit[0] == 'enacting'
                 and hit[2] == start and start.endswith(':'))
        prior_annex |= bool(hit and hit[0] == 'annex')
        # A doubled ink mark in a form contact field is not a quotation.
        if country == 'US' and 'Email:' in line and '@' in line:
            line = line.replace("''", '')
        _quotes(stack, line)
        label = hit and hit[0] == 'provision' and not start[len(hit[2]):].strip('.:–—-º° ')
        body |= not label and any(c.isalpha() for c in line)
        prev = line
    # A structural marker on a resume line supersedes the resume itself.
    return tuple({p.offset: p for p in points}.values())


def is_page_carry(text: str, next_label: str, country: str) -> bool:
    """An entire provisional node echoes the next article at the page turn.

    Unlike split_points this requires a literal lookahead (first printed line),
    and the adapter should assign the entire span to a single furniture node.
    """
    if ((country or '').split(':')[-1].split('-')[0].upper() != 'ID'
            or not next_label or not text or len(text) > 500):
        return False
    lines = [' '.join(t.split()) for t in text.splitlines() if t.strip()]
    if not lines:
        return False
    label = ' '.join(next_label.strip().split())
    hit = absorb.match_line(label)
    if not hit or hit[:2] != ('provision', 'id/ms') or hit[2] != label:
        return False
    m = re.fullmatch(r'(.+?)(?:\s*…|(?:\s*\.){3})', lines[0])
    if not m or m[1] != label:
        return False
    tail = lines[1:]
    return (not tail or tail[:-1] in ([], ['PRESIDEN', 'REPUBLIK INDONESIA'])
            and tail[-1].startswith('-') and tail[-1].endswith('-')
            and bool(furniture.PAGE_NO.fullmatch(tail[-1])))


# A flat host can contain a whole act, or a division title followed by its
# first rule. Recognition is exclusively absorb.match_line. These are vetoes
# and constraints on its output, not an alternative set of positive markers.
_FLAT_TOC = re.compile(
    r'(?i)^(?:table (?:of contents|des matières)|contents|index|índice|indice|'
    r'sommaire|sommario|sumário|içindekiler|references|referencias|références|tavola|articolo unico)\b|'
    r'(?:\.{3,}|…{2,}|·{3,})\s*\d+\s*$')
_FLAT_EDIT = re.compile(
    r'(?i)\b(?:replac(?:e|ed)|substitut(?:e|ed)|insert(?:ed)?|amended to read|'
    r'fica(?:m)? (?:alterad|aditad)|reda[cç][cã]|redac[cç]|sustit[uú]y|reform[ae]|'
    r'passa a (?:ter|vigorar)|remplac|rédigé|modifi[ée]|sostituit|così formulat|'
    r'modificat[oi]|seguenti modific|değiştiril|eklenmiştir|aşağıdaki şekilde)')
_FLAT_REF = re.compile(r'(?i)\b(?:see(?: also)?|cf\.?|voir|v[ée]ase|conforme|cfr\.?|'
                       r'bkz\.?|según|nos termos|pursuant to|listed in|as provided|su|sus|below|above)\s*[:;]?$')
_FLAT_LANG = frozenset(('en', 'es', 'fr', 'it', 'pt', 'tr'))
_FLAT_NUMBER = re.compile(r'[0-9]{1,8}(?!\d)')


def _flat_label(hit, line):
    # Preserve the *printed* ordinal, even where a shared match ends at
    # its dot. Do not pass text after the marker to a family's address key.
    marker = hit[2]
    return marker + re.match(r'[º°]?', line[len(marker):])[0]


def unlabelled_marker(block: str) -> str:
    """Printed structural marker at the head of a recovered block, else ''.

    A single left-bound caption may precede the marker (Turkish typography).
    Does not convert the marker to a provision address; that is adapter work.
    """
    lines = (s.strip() for s in block.splitlines() if s.strip())
    for _ in range(2):
        line = next(lines, '').lstrip('# ').strip()
        hit = absorb.match_line(line) or _tab_hit(line)
        if hit and line.startswith(hit[2]):
            return _flat_label(hit, line)
    return ''


def _flat_lang(hit, languages):
    _, tag, marker = hit
    tags = {x.split('-')[0] for x in tag.split('/')}
    # A common abbreviation can match an earlier language in the same table.
    if marker.startswith(('Art.', 'ART.')):
        tags.update(('es', 'fr', 'en', 'it', 'pt'))
    if marker == 'DECRETA:':
        tags.add('pt')
    return bool(_FLAT_LANG & tags and (not languages or languages & tags))


def _flat_stream(text, languages):
    lines, hits, stack = [], [], []
    off = 0
    for physical in text.splitlines(keepends=True):
        start = off
        off += len(physical.encode())
        line = physical.strip()
        if not line:
            continue
        if (line.startswith(('>', '|', '```')) or _FLAT_TOC.search(line.lstrip('# '))
                or _FLAT_EDIT.search(line) or absorb._INSERT.search(line)):
            return [], []
        clean = line.lstrip('# ').strip()
        hit = absorb.match_line(clean)
        if hit and _flat_lang(hit, languages):
            if stack or not clean.startswith(hit[2]) or hit[0] == 'judgment':
                return [], []
            hits.append((len(lines), hit))
        _quotes(stack, line)
        lines.append((start, clean))
    return lines, hits


def _flat_start(lines, i, floor, turkish):
    # A Turkish section frequently has its own caption, then the first
    # provision has another. Keep the latter on the same side as its label.
    if i > floor and turkish and _caption(lines[i-1][1]):
        return i-1
    return i


def _flat_article(line, hit, after, group):
    marker = _flat_label(hit, line)
    n = _FLAT_NUMBER.search(marker)
    if not n or (n.start() and marker[n.start()-1].isdigit()):
        return None
    tail = line[len(marker):].lstrip(' .:–—─-')
    rest = tail or after
    if (not rest or rest[0].islower() or not any(c.isalpha() for c in rest)
            or re.match(r'\d', tail) or re.match(r'(?i)(?:of (?:the|this)|du présent|de la|del |da lei)\b', rest)):
        return None
    if not group and tail:
        return None
    if tail and not after and (len(rest.split()) < 3 or not rest.endswith(('.', '!', ';', ')'))):
        return None  # not a stand-alone entry in a list of titles
    return marker[:n.start()].strip().casefold(), int(n[0])


def _flat_captions(lines, i, end):
    for j in range(i+1, end):
        s = lines[j][1]
        if _caption(s.rstrip('.')):
            continue
        if not (j > i+1 and j == end-1 and _caption(lines[j-1][1])
                and re.fullmatch(r'(?:y|de|del) [\w -]{4,95}', s)
                and not _REF.search(s) and not absorb._WRAP_END.search(s)):
            return False
    return True


def _flat_title(block):
    return (0 < len(block) <= 8 and block[0][1].replace('º', '').isupper()
            and all(len(s) <= 512 and (s.replace('º', '').isupper() or s.isdecimal())
                    for _, s in block))


def _flat_prefix(lines, i, kind):
    prefix = lines[:i]
    if kind == 'enacting_words':
        return 'preamble'
    if (_flat_title(prefix)
            or i and re.fullmatch(r'Article LEGIARTI\d+', lines[0][1])
            and (i == 1 or i == 2 and lines[1][1] == 'ANNEXES')
            or i == 1 and re.fullmatch(r'\(\d+ ILCS [^()]+\)(?: \(from Ch\. [^()]+\))?', lines[0][1])):
        return 'heading'
    # The annex alone does not prove a preamble. Keep prior own text.
    return 'provision' if kind == 'annex' else 'preamble'


class _Row(NamedTuple):
    start: int
    raw: str
    text: str
    hit: tuple[str, str, str] | None
    quoted: bool


def _tab_hit(line):
    # A tabular label has its own cell, not necessarily its own line.
    cells = re.split(r'\t+| {2,}', line, 1)
    if len(cells) == 2 and cells[1][:1].isupper():
        hit = absorb.match_line(cells[0])
        if hit and hit[:2] == ('provision', 'ro') and hit[2] == cells[0]:
            return hit


def _rows(text, cc):
    register = cc == 'US' and text.lstrip().startswith('[Federal Register Volume')
    stack, off = [], 0
    for physical in text.splitlines(keepends=True):
        start = off
        off += len(physical.encode())
        raw = physical.strip()
        if not raw:
            continue
        line = raw.lstrip('# ').strip()
        hit = absorb.match_line(line)
        if not hit and cc == 'BR' and line == 'SECCÃO I':
            corrected = absorb.match_line(line.replace('CC', 'CÇ'))
            if corrected and corrected[:2] == ('division', 'es/pt'):
                hit = (*corrected[:2], line)
        if not hit and cc == 'IN' and line.startswith('THE '):
            hit = absorb.match_line(line[4:])
            if hit and hit[0] == 'annex' and line == 'THE '+hit[2]:
                hit = (hit[0], hit[1], line)
            else:
                hit = None
        if not hit and cc == 'RO':
            hit = _tab_hit(line)
        if not hit and cc == 'BG' and ' към ' in line:
            hit = absorb.match_line(line.partition(' към ')[0])
        yield _Row(start, raw, line, hit if hit and line.startswith(hit[2]) else None, bool(stack))
        # Paired grave/accent conventions in plain register issues.
        # Czech names can use either closing glyph within
        # the same line. Only mask complete pairs in the local convention.
        if cc == 'CZ':
            raw = re.sub('„[^„“”]*[“”]', '', raw)
        if (cc == 'DE' and text.startswith('<!-- Seite 1 -->') and 'Bundesgesetzblatt' in text[:400]
                and line.startswith('B u n ') and len(line) < 40
                and line.count('"') == 1 and line.endswith(' tt')):
            # OCR medial double quote in the spaced journal logo.
            raw = re.sub('(?<=[a-z])"(?=[a-z])', '', raw)
        _quotes(stack, raw.replace('``', '“').replace("''", '”') if register else raw)


def _blocks(text, rows, head, cuts):
    points = []
    for i, kind in cuts:
        if rows[i].quoted or not rows[i].text:
            return ()
        if not i:
            head = kind
        else:
            points.append(Point(rows[i].start, kind))
    return partition(text, points, head) if points else ()


def _sequence(rows, hits, tag):
    seq = None
    cuts = []
    for p, i in enumerate(hits):
        row = rows[i]
        kind, language, label = row.hit
        if language != tag or row.quoted:
            return []
        end = hits[p+1] if p+1 < len(hits) else len(rows)
        if kind == 'division':
            if (end == len(rows) or end-i > 4 or tag == 'tr'
                    or any(s.text != '+' and not _caption(s.text.rstrip('.')) for s in rows[i+1:end])):
                return []
        elif kind == 'provision':
            n = _FLAT_NUMBER.search(label)
            if not n or seq is not None and int(n[0]) != seq+1:
                return []
            seq = int(n[0])
            tail = row.text[len(label):].strip(' .-:–—')
            if (tail and tail[0].islower() and not (tag == 'tr' and tail.startswith('a) ')) or not tail and end == i+1
                    or end == i+1 and len(tail) < 28 or end > i+1 and rows[i+1].text == '+' and len(tail) < 28):
                return []
            if tag == 'tr' and i and _caption(rows[i-1].text) and not rows[i-1].hit:
                i -= 1
        else:
            return []
        cuts.append((i, kind))
    return cuts if seq is not None else []


_LOCAL = {'TR': 'tr', 'HU': 'hu', 'TH': 'th', 'KG': 'ru', 'RS': 'sr', 'BG': 'bg',
          'CR': 'es', 'VN': 'vi', 'RO': 'ro'}


def _caption_blocks(text, cc, languages):
    tag = _LOCAL.get(cc)
    if not tag or languages and tag not in languages:
        return ()
    rows = list(_rows(text, cc))
    hits = [i for i, row in enumerate(rows) if row.hit]
    if not hits or any(s.raw.startswith(('>', '|', '```')) or _FLAT_TOC.search(s.text) for s in rows):
        return ()
    i = hits[0]
    first = rows[0].text
    row = rows[i]
    kind, language, label = row.hit
    end = rows[i+1:]
    tail = row.text[len(label):].lstrip()
    if cc == 'BG':
        # A second article 1 **after** signature and annex heading(s).
        # Release only the attachments; main-act numbering is adapter work.
        annexes = [j for j in hits if rows[j].hit[0] == 'annex']
        ones = [j for j in hits if rows[j].hit == ('provision', 'slavic-cyr', 'Чл. 1.')]
        if (first == 'ПРАВИЛНИК' and annexes and len(ones) == 2
                and ones[0] < annexes[0] <= annexes[-1] < ones[1]
                and any(r.text.startswith('Председател на Народното събрание:')
                        for r in rows[max(0, annexes[0]-2):annexes[0]])):
            cuts = [(j, 'annex') for j in annexes]
            for k in range(max(1, annexes[0]-3), annexes[0]-1):
                if (rows[k-1].text.startswith('§ ') and rows[k-1].text.endswith('.') and
                        re.match(r'Правилникът е приет от \d+-(?:ото|то) Народно събрание', rows[k].text)
                        and rows[k+1].text.startswith('Председател на Народното събрание:')):
                    cuts.insert(0, (k, 'signature'))
            return _blocks(text, rows, 'provision', cuts)
        return ()
    if any(_FLAT_REF.search(r.text) or _FLAT_EDIT.search(r.text) and not (cc == 'CR' and r.text.isupper())
           or absorb._INSERT.search(r.text) or _QUOTES.search(r.text) for r in rows[:i] if r.text != '+'):
        return ()
    if len(hits) == 1 and kind == 'provision' and i:
        caption = rows[i-1].text
        if cc == 'TR' and language == tag and _caption(caption) and not caption.endswith(':'):
            if (i <= 4 and (i == 1 or _flat_title([r[:2] for r in rows[:i-1]]) or
                             i == 2 and first.endswith(('Yönetmeliği', 'Tebliği')))
                    and label.endswith(('–', '-', '—')) and (len(tail) >= 35 or
                    tail.endswith((':', ';')) and end and end[0].text.startswith(('a) ', '(Değişik:RG-', '(Mülga:RG-')))
                    and (tail.startswith('(1)') or tail.startswith('Bu '))):
                return _blocks(text, rows, 'heading', [(i if i == 1 else i-1, kind)])
        if (cc == 'RS' and i <= 2 and _caption(caption) and row.raw.startswith('# ')
                and language == 'slavic-cyr' and not tail and end and end[0].text[:1].isupper()):
            return _blocks(text, rows, 'heading', [(i, kind)])
        if (cc == 'HU' and i == 1 and rows[0].raw.startswith('## ') and language == tag
                and _caption(first) and re.match(r'\(1\)(?:\[\^\d+\])? [A-ZÁÉŐÖÜÚ]', tail)):
            return _blocks(text, rows, 'heading', [(i, kind)])
        if (cc == 'TH' and language == tag and i <= 2 and len(tail) >= 28
                and all(r.raw.startswith('##') for r in rows[:i])):
            return _blocks(text, rows, 'heading', [(i, kind)])
        if (cc == 'CR' and i == 3 and re.fullmatch(r'\d{4}, No\. \d+', caption)
                and first.isupper() and rows[1].text.isupper() and label.endswith(' 1.')
                and tail.startswith('- ') and end and end[0].text[:1].isupper()):
            return _blocks(text, rows, 'heading', [(i, kind)])
    if (cc == 'KG' and hits == [0, 1] and kind == 'division' and language == 'slavic'
            and rows[1].raw.startswith('# ') and rows[1].hit[:2] == ('provision', 'slavic-cyr')
            and len(end) > 1 and end[1].text.startswith('1. ')):
        return _blocks(text, rows, 'division', [(1, 'provision')])
    if len(hits) > 1 and (
            cc == 'TR' and first.endswith(' SAYILI GENELGE') and i >= 2
            or cc in ('RO', 'VN') and (not i and kind == 'division' or
                                      i == 1 and rows[0].raw == '# Text' or
                                      kind == 'division' and rows[i-1].text == '+' and 'MONITORUL OFICIAL' in text[:1024])):
        if not any((_FLAT_EDIT.search(r.text) or absorb._INSERT.search(r.text))
                   and 'aşağıdaki şekillerde' not in r.text or re.search(
                       r'(?i)\b(se modifică|se introduc|sửa đổi|bổ sung)\b.*[:;]$', r.text) for r in rows):
            return _blocks(text, rows, 'preamble' if i > 1 and cc == 'RO' else 'heading',
                           _sequence(rows, hits, tag))
    return ()


_DISPLAY = {'BR': 'pt', 'EC': 'es', 'RU': 'ru', 'IN': 'en', 'MS': 'en', 'GB': 'en',
            'PH': 'en', 'CA': 'en'}


def _fresh(rows, base, text, cc):
    # The supplied prefix has been independently identified as a separate
    # member. Re-run the quote veto on the new member, including its title.
    off = rows[base].start
    return rows[:base] + [r._replace(start=r.start+off) for r in _rows(text.encode()[off:].decode(), cc)]


def _numbered_caption(text):
    rows = list(_rows(text, 'HU'))
    if len(rows) < 2:
        return ()
    chapter = re.match(r'## (\d{1,4})\. [A-ZÁÉÍÖŐÚÜŰÓ]', rows[0].raw)
    row = rows[1]
    if (not chapter or row.quoted or not row.hit or row.hit[:2] != ('provision', 'hu') or
            rows[0].text.endswith((':', ';', ',')) or _FLAT_EDIT.search(rows[0].text)
            or _FLAT_TOC.search(rows[0].text) or _QUOTES.search(rows[0].text)):
        return ()
    num = row.hit[2].partition('.')[0]
    rest = row.text[len(row.hit[2]):]
    if (len(num) <= 5 and num.isdecimal() and int(num) > int(chapter[1]) and
            re.match(r' (?:\(1\)(?:\[\^\d+\])? )?[A-ZÁÉÍÖŐÚÜŰÓ]', rest) and len(rest) > 28):
        return (Point(row.start, 'provision'),)
    return ()


def _authority(rows, end):
    # Align the end back from initials + surname and a two/three-line
    # office display, only in the final numbered control/effect provision.
    if end < 3 or not re.search(r'(?:^|\s)[А-ЯЁ]\.[А-ЯЁ]\. *[А-ЯЁ][а-яё-]+$', rows[end-1].text):
        return None
    pos = end-2
    if rows[pos].text == 'муниципального округа':
        pos -= 1
        if not rows[pos].text.startswith('Глава '):
            return None
    elif not (rows[pos].text == 'Руководитель' and rows[end-1].text.startswith('Исполнительного комитета ')
              or rows[pos].text == 'Председатель Собрания депутатов' and rows[end-1].text.startswith('поселка ')):
        return None
    if (pos and rows[pos-1].text.endswith('.') and not any(r.quoted for r in rows[pos-1:end]) and
            any(not r.quoted and re.match(r'\d+\. (?:Контроль за |Настоящее решение )', r.text)
                for r in rows[max(0, pos-6):pos])):
        return rows[pos]
    return None


def _subcaptions(rows, hits):
    # Nested layout of an already verified ordinance. Number restarts in
    # each section; one or two display lines and possibly a folio before
    # the first article. Never select standalone paragraph references.
    nested = []
    for start, end in zip(hits, hits[1:]+[len(rows)]):
        nums = iter(('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'))
        for j in range(start+1, end-2):
            if not rows[j].text.startswith('Parágrafo '):
                continue
            if rows[j].text != 'Parágrafo '+next(nums, '') or not rows[j+1].text.isupper():
                return []
            pos = j+2 + int(rows[j+2].text.isupper())
            if pos < end and re.fullmatch(r'Página \d+ de \d+', rows[pos].text):
                pos += 1
            if (pos >= end or not re.match(r'Art\. Innumerado \(\d+\)\.- ', rows[pos].text)
                    or any(r.quoted for r in rows[j:pos+1])):
                return []
            nested.append(j)
    return nested


def _byelaws(rows, end):
    if not (end > 12 and rows[end-2].text.isdecimal() and rows[end-1].text.endswith('DISTRICT COUNCIL')):
        return []
    titles = []
    for j in range(1, end-3):
        if rows[j].text.isupper() and re.match(fr'{len(titles)+1}\.?\s{{2,}}', rows[j+1].text):
            if not titles and 'In these Bye-Laws:-' not in rows[j+1].text:
                continue
            titles.append(j)
    if len(titles) < 3 or not any(r.text == rows[end-1].text for r in rows[:titles[0]]):
        return []
    return [(j, 'provision') for j in titles]+[(end-2, 'furniture')]


def _sparse(text, cc, rows, hits):
    # Plain numbered paragraphs between divisions, no article tokens.
    if cc not in ('BR', 'EC', 'IN') or len(hits) < 3:
        return ()
    i = hits[0]
    first = rows[0].text
    if cc == 'EC':
        # Some recitals themselves quote statutes and have missing end
        # quotes. Require the original multiline title repeated verbatim.
        n = next((j for j in range(1, i) if rows[j].text == first), 0)
        if not (first.startswith('ORDENANZA ') and 1 < i-n < n and
                rows[n-1].text == 'expide la siguiente:' and
                all(rows[j].text == rows[j+n].text for j in range(i-n))):
            return ()
        rows = _fresh(rows, n, text, cc)
    elif cc == 'BR' and not (i and first.startswith('DECRETO N. ')) or cc == 'IN' and i:
        return ()
    labels = []
    for pos, j in enumerate(hits):
        kind, tag, marker = rows[j].hit
        k = hits[pos+1] if pos+1 < len(hits) else len(rows)
        if (kind != 'division' or marker != rows[j].text or not marker.isupper() or ' ' not in marker
                or _DISPLAY[cc] not in tag.split('/') or k <= j+1 or
                (cc != 'BR' and (k-j < 8 or not rows[j+1].text.isupper()))
                or j and (_FLAT_EDIT.search(rows[j-1].text) or _FLAT_REF.search(rows[j-1].text))):
            return ()
        labels.append(marker.rsplit(' ', 1))
    if ([n for word, n in labels if word == labels[0][0]][:3] != ['I', 'II', 'III'] or
            len(rows)-i < len(labels)*7):
        return ()
    if cc == 'EC':
        hits = sorted(hits+_subcaptions(rows, hits))
    if cc == 'BR' and labels[0][0] == 'TITULO':
        hits = sorted(hits+_outer_parts(rows, hits))
    return _blocks(text, rows, 'preamble', [(j, 'division') for j in hits])


def _attachments(text, cc, rows, hits):
    i = hits[0]
    if not i or i+2 >= len(rows) or rows[i].hit[0] != 'annex':
        return ()
    prev, after, third = rows[i-1].text, rows[i+1].text, rows[i+2].text
    if (_FLAT_EDIT.search(prev) or _FLAT_REF.search(prev) or absorb._INSERT.search(prev)
            or prev.endswith((':', ','))):
        return ()
    cuts = [(i, 'annex')]
    if cc == 'RU':
        # Printed cover + number are ONE start. Require the submission
        # phrase, not a bare title in running text.
        if (rows[i].text != rows[i].hit[2] or not any(
                re.match(r'\d+\.\s*(?:Контроль за |Настоящее решение )', r.text)
                for r in rows[max(0, i-12):i])):
            return ()
        if after.startswith('к постановлению'):
            seq = 0
            for j in hits[1:]:
                kind, _, label = rows[j].hit
                if rows[j].quoted:
                    break
                if kind == 'annex' and j+1 < len(rows) and rows[j+1].text.startswith('к муниципальной программе'):
                    cuts.append((j, 'annex'))
                elif (kind == 'division' and rows[j].raw.startswith('## ') and label.endswith(f' {seq+1}')
                      and rows[j].text.startswith(label+'. ') and j+1 < len(rows)):
                    seq += 1
                    cuts.append((j, 'division'))
                else:
                    break
        elif after == 'УТВЕРЖДЁН' and third.startswith('постановлением Администрации'):
            if rows[i].quoted:
                # An enumerated repeal list with unbalanced *nested*
                # citation marks, followed by three separate operative
                # paragraphs, authority, signature and approval block.
                p = i-6
                if not (p > 2 and not rows[p-3].quoted and
                        all(r.text.startswith('- от ') and r.text.endswith(('»;', '».'))
                            for r in rows[p-3:p]) and rows[p].text.startswith('3.Опубликовать ') and
                        rows[p+1].text.startswith('4. Настоящее постановление вступает ') and
                        rows[p+2].text.startswith('5. Контроль за ') and rows[p+3].text.startswith('Глава ')):
                    return ()
                rows = _fresh(rows, p, text, cc)
            for n, j in enumerate(hits[1:], 1):
                if (rows[j].hit[0] != 'annex' or not rows[j].text.replace('\xa0', ' ').endswith(f' {n}') or j+1 == len(rows)
                        or rows[j+1].text != 'к административному'):
                    break
                cuts.append((j, 'annex'))
        elif not (rows[i+1].hit and rows[i+1].hit[0] == 'annex' and third.startswith('к решению ')):
            return ()
    elif not (cc == 'IN' and rows[i].hit[1] == 'en' and after.startswith('[See section ') and after.endswith(']')
              or cc == 'GB' and after == 'THE FOLLOWING ARE DESIGNATED PLACES:-' and third.isupper()
              or cc == 'MS' and re.fullmatch(r'\(Section \d+\)', after) and third == 'FORMS'):
        return ()
    if cc == 'RU':
        signature = _authority(rows, i)
        if signature:
            cuts.insert(0, (rows.index(signature), 'signature'))
    if cc == 'GB':
        body = _byelaws(rows, i)
        if body:
            return _blocks(text, rows, 'preamble', body+cuts)
    return _blocks(text, rows, 'provision', cuts)


def _display_blocks(text, cc, languages, *, attachments=False):
    if cc not in _DISPLAY or languages and _DISPLAY[cc] not in languages:
        return ()
    rows = list(_rows(text, cc))
    if not rows or any(r.raw.startswith(('>', '|', '```')) or _FLAT_TOC.search(r.text) for r in rows):
        return ()
    hits = [i for i, r in enumerate(rows) if r.hit]
    if not hits:
        return ()
    i = hits[0]
    if cc in ('IN', 'GB', 'MS', 'RU') and rows[i].hit[0] == 'annex':
        return _attachments(text, cc, rows, hits)
    if attachments:
        return ()
    if rows[i].hit[0] == 'division':
        return _sparse(text, cc, rows, hits)
    if not i or rows[i].hit[0] != 'enacting' or _FLAT_REF.search(rows[i-1].text):
        return ()
    cuts = [(i, 'enacting_words')]
    if (cc == 'PH' and len(hits) == 1 and rows[0].text.startswith('MALACAÑAN PALACE')
            and rows[i-1].text.startswith('WHEREAS,') and 'President of the Philippines, by virtue of '
            'the powers vested in me by law, do hereby ' in rows[i].text):
        pass
    elif (cc == 'BR' and i+4 < len(rows) and rows[i].text == 'DECRETA:' and
          [r.raw for r in rows[i+1:i+4]] == ['## Art.', '1', 'Art.'] and rows[i+4].text.startswith('1º ')):
        cuts.append((i+1, 'provision'))
    elif (cc == 'CA' and i+3 < len(rows) and rows[i+1].text.endswith('ENACTS AS FOLLOWS:') and
          rows[i+2].raw == '## Section 1' and rows[i+3].text.startswith('1. THAT ')):
        cuts.append((i+2, 'provision'))
    else:
        return ()
    return _blocks(text, rows, 'preamble', cuts)


_JOURNAL = {'CN': 'zh', 'JP': 'ja', 'US': 'en', 'DE': 'de', 'FR': 'fr'}


def _register(text, rows, hits):
    first = rows[0].raw
    i = hits[0]
    if not i:
        return ()
    if (first == '..Number' and rows[i-1].text.startswith('The Mayor and Common Council of the City')
            and len(hits) > 1 and all(rows[j].hit[:2] == ('division', 'en')
            and re.match(rf'Part {n}[.:]\s+Section [0-9]', rows[j].text) for n, j in enumerate(hits, 1))):
        # The municipality numbers its operative sections as Parts.
        return _blocks(text, rows, 'preamble', [(j, 'provision') for j in hits])
    if (first.startswith('## ') and i in (2, 3) and rows[1].text.startswith('By the authority vested')
            and rows[i-1].text.endswith('hereby order:') and rows[i].text.startswith('Section 1 . ')):
        return _blocks(text, rows, 'preamble', [(i, 'provision')])
    if (i == len(rows)-1 and i >= 2 and first.startswith('1. The authority citation for part ')
            and rows[1].text.startswith('Authority: ') and rows[i].text.startswith('Subpart ')
            and '--' in rows[i].text):
        return _blocks(text, rows, 'provision', [(i, 'division')])
    cuts = []
    for j in hits:
        line = rows[j].text
        if (rows[j].hit[:2] != ('division', 'en') or not re.match(r'PART \d+(?:--|—)', line)
                or not line.isupper() or j+1 >= len(rows)):
            continue
        after = rows[j+1].text
        if (j+2 < len(rows) and after.isupper() and not rows[j+1].hit
                and not after.startswith('PART ')):
            after = rows[j+2].text
        if (after.startswith(('1. The authority citation for ', 'Accordingly, ', 'Final Regulations '))
                or re.match(r'\d+\. Subpart [A-Z] of part \d+ is amended ', after)):
            if not (first.startswith('[Federal Register Volume') or first.isupper()
                    or after.startswith('5. Subpart ') and line.endswith('[AMENDED]')):
                return ()
            cuts.append((j, 'division'))
    return _blocks(text, rows, 'preamble', cuts)


def _bulletin(text, rows, hits):
    if not rows[0].raw.startswith(('<!-- Seite 1 -->', 'Bundesgesetzblatt', 'Text: OCR ', '## regelungstext')):
        return ()
    i = hits[0]
    early = ' '.join(r.text for r in rows[:11])
    if 'Bundesgesetzblatt' not in early:
        return ()
    if (len(hits) == 2 and hits[1] == len(rows)-2 and i+4 == hits[1] and rows[i].hit[0] == 'signature'
            and rows[i].text.startswith('Bonn, den ') and rows[i+2].text == 'Im Auftrag'
            and rows[hits[1]].hit[0] == 'annex' and rows[hits[1]].text == rows[hits[1]].hit[2]):
        return _blocks(text, rows, 'provision', [(i, 'signature'), (hits[1], 'annex')])
    # Teil I/II is the series identifier, not a part of the instrument.
    if (i > 6 or rows[i].hit[:2] != ('division', 'de') or rows[i].text not in ('Teil I', 'Teil II')
            or 'ausgegeben' not in early.lower() or not re.search(r'Nr\.\s*\d+', early)):
        return ()
    for j in range(i+1, min(12, len(rows)-1)):
        if (re.fullmatch('Ta[gy](?:Inha[1l]tSei[lt]e)?', ''.join(rows[j].text.split()))
                or re.fullmatch(r'Nr\. \d+', rows[j-1].text) and rows[j+1].text.startswith('Vom ')):
            return _blocks(text, rows, 'furniture', [(j, 'heading')])
    return ()


def _journal_blocks(text, cc, languages):
    if cc not in _JOURNAL or languages and _JOURNAL[cc] not in languages:
        return ()
    rows = list(_rows(text, cc))
    hits = [i for i, r in enumerate(rows) if r.hit]
    if not hits or _FLAT_TOC.search(rows[0].text):
        return ()
    first = rows[0].raw
    if cc == 'DE':
        return _bulletin(text, rows, hits)
    if cc == 'US':
        return _register(text, rows, hits)
    cuts = []
    if cc == 'FR':
        if first == '## Article':
            # Repeated wrapper titles and tables inside the attachment
            # are not independent attachments.
            for i in hits:
                if (i+2 < len(rows) and rows[i].raw == '## Annexe' and rows[i+1].raw == '### Article'
                        and ''.join(rows[i+2].text.split()).startswith('ANNEXE')):
                    cuts.append((i, 'annex'))
            return _blocks(text, rows, 'provision', cuts)
        i = hits[0]
        if (re.fullmatch('# Article LEGIARTI[0-9]+', first) and i+1 < len(rows)
                and (i == 1 or i == 2 and rows[1].text == 'ANNEXES')
                and rows[i].hit[:2] == ('annex', 'fr') and rows[i].hit[2] == rows[i].text):
            return _blocks(text, rows, 'heading', [(1, 'annex')])
    elif cc == 'CN' and first.endswith('人民政府令') and len(first) < 25:
        pairs = 0
        for i in hits:
            kind, tag, marker = rows[i].hit
            if tag != 'zh/ja' or i+1 == len(rows):
                continue
            if kind == 'division' and rows[i+1].raw.startswith('## '):
                cuts.append((i, kind))
            elif (kind == 'provision' and rows[i].raw == '## '+marker and rows[i+1].hit == rows[i].hit
                  and rows[i+1].text[len(marker):][:1].isspace()):
                cuts.append((i, kind))
                pairs += 1
        if pairs >= 2:
            return _blocks(text, rows, 'preamble', cuts)
    elif cc == 'JP' and ''.join(first.split()) == '条例':
        for i in hits:
            if (i and rows[i].hit[:2] == ('provision', 'zh/ja') and len(rows[i].text) > 12
                    and re.fullmatch('（[^（）]{2,40}）', rows[i-1].text)):
                cuts.append((i-1, 'provision'))
        if len(cuts) > 1 and cuts[0][0] and ''.join(rows[cuts[0][0]-1].text.split()) == '附則':
            return _blocks(text, rows, 'provision', cuts)
    return ()


_CONTEXT = {'MX': 'es', 'US': 'en', 'TH': 'th', 'KR': 'ko', 'CR': 'es',
            'YE': 'ar', 'DE': 'de', 'ID': 'id', 'IM': 'en'}


def _context_blocks(text, cc, languages):
    if cc not in _CONTEXT or languages and _CONTEXT[cc] not in languages:
        return ()
    rows = list(_rows(text, cc))
    hits = [j for j, r in enumerate(rows) if r.hit]
    if (not hits or len(rows) < 2 or any(r.raw.startswith(('>', '|', '```'))
                                         or _FLAT_TOC.search(r.text) for r in rows)):
        return ()
    i = hits[0]
    kind, lang, label = rows[i].hit
    v = [r.text for r in rows]
    n = len(v)
    if cc == 'MX' and hits == [1] and lang == 'es/pt' and re.fullmatch(
            r'\((?:REFORMADO|ADICIONADO), P\.O\. \d{1,2} DE [A-Z]+ DE \d{4}\)', v[0]):
        # Compound numbers: the detector may end its label at the hyphen.
        if (kind == 'provision' and re.match(r'(?:Art\.|Art[ií]culo) \d+(?:-\d+)?\.-? [A-ZÁÉÍÓÚÑ]', v[i])
                or kind == 'division' and v[i] == label and n >= 4 and v[2].isupper() and v[3] == v[0]):
            return _blocks(text, rows, 'note', [(1, kind)])
    if cc == 'US' and hits == [1] and lang == 'en-us' and n >= 3:
        path = re.fullmatch(r'\(\d+ ILCS \d+/(\d+)\)(?: \(from Ch\. [^)]+\))?', v[0])
        if (path and label == v[1] == 'Sec. '+path[1]+'.' and
                (v[2][:1].isupper() or v[2] == '(Repealed).' or v[2].startswith('(a) The '))):
            return _blocks(text, rows, 'heading', [(1, 'provision')])
    if cc == 'TH' and kind == 'provision' and lang == 'th':
        if (hits == list(range(1, n-1)) and v[0].startswith('*พระราชกฤษฎีกา') and
                v[0].endswith('[^1]') and v[-1].startswith('[^1]: ราชกิจจานุเบกษา เล่ม ') and
                all(rows[j].hit[:2] == (kind, lang) and len(v[j]) >= 30 for j in hits)):
            return _blocks(text, rows, 'heading', [(j, kind) for j in hits]+[(n-1, 'note')])
        if hits == [1] and v[0] == 'บทเฉพาะกาล' and len(v[1]) >= 35:
            return _blocks(text, rows, 'heading', [(1, kind)])
    if (cc == 'KR' and lang == 'ko' and hits == [0, 2] and n >= 4 and v[0] == label+'(시행일)'
            and v[1].startswith('이 조례는 ') and v[1].endswith('시행한다.')
            and rows[2].hit[:2] == (kind, lang) and v[2].endswith('(다른 조례의 개정)')
            and re.match(r'<\d+> ', v[3])):
        return _blocks(text, rows, kind, [(2, kind)])
    if (cc == 'CR' and hits == [1] and v[0] == 'Transitorios:' and kind == 'provision'
            and label.endswith(' 1°') and v[1][len(label):].startswith('-La ')):
        return _blocks(text, rows, 'heading', [(1, kind)])
    if (cc == 'YE' and hits == [i] and kind == 'division' and lang == 'ar' and v[i] == label
            and 1 <= i and 2 <= n-i <= 3 and re.match(r'مادة\s*\(\d+\)\s*:', v[0])
            and v[i-1].endswith('.') and v[i+1].startswith(('في ', 'إختصاصات '))):
        return _blocks(text, rows, 'provision', [(i, kind)])
    if (cc == 'DE' and hits == [n-1] and kind == 'division' and lang == 'de' and n >= 5
            and re.fullmatch(r'Vom \d+\. \w+ \d{4}', v[0]) and v[1] == 'Auf Grund'
            and v[-2].startswith('verordnet das Ministerium ') and v[-2].endswith(':')
            and label.endswith(' 1') and v[-1][len(label):].strip()[:1].isupper()):
        return _blocks(text, rows, 'preamble', [(i, kind)])
    if (cc == 'ID' and kind == 'annex' and rows[0].raw == '# Lampiran' and len(hits) >= 3
            and hits[1] == 1 and all(rows[j].hit[0] == kind and v[j].startswith('LAMPIRAN PERATURAN DAERAH ')
                                     and j+2 < n and v[j+1] == 'TENTANG' and v[j+2].isupper() for j in hits[1:])):
        return _blocks(text, rows, kind, [(j, kind) for j in hits[2:]])
    if (cc == 'IM' and hits == [i] and 1 < i < n-7 and kind == 'provision' and v[i] == label
            and label == 'Article '+v[0].split(' ')[0] and v[-3:-1] == [v[i+1], v[i+2]+' Explanatory Note']):
        # Same title, same instrument number, successive page markers.
        page = re.fullmatch(r'Page (\d+) (SD No\.\d{4}/\d+) c', v[i+3])
        if page and v[-1] == f'c {page[2]} Page {int(page[1])+1}':
            return _blocks(text, rows, kind, [(i, 'furniture'), (i+4, kind), (n-3, 'furniture')])
    return ()


_ORDER_LANG = {'CZ':'cs', 'AR':'es', 'NG':'en', 'ES':'es',
               'BR':'pt', 'PT':'pt', 'TL':'pt', 'CA':'en', 'TZ':'en', 'FM':'en',
               'KN':'en', 'ZA':'en', 'CG':'fr', 'CR':'es', 'PA':'es', 'DO':'es'}


def _instrument_blocks(text, cc, v, rows, hits):
    """Require the instrument, subscription or parallel numbered chapters."""
    if cc == 'BR':
        if (hits[0] or len(hits) < 3 or rows[0].hit[:2] != ('provision', 'es/pt')
                or ' entra em vigor' not in v[0] or hits[1] < 3
                or not v[1].startswith('ASSEMBLEIA LEGISLATIVA')
                or not re.fullmatch(r'\(D\.O\. de \d\d-\d\d-\d{4}\)', v[hits[1]-1])):
            return ()
        cuts = [(1, 'signature')]
        hits = hits[1:]
    else:
        if not (cc == 'PT' and v[0].startswith(('Portaria n.º ', 'Resolução do Conselho de Ministros n.º '))
                or cc == 'TL' and v[0].startswith('RESOLUÇÃO DO GOVERNO N.º ')):
            return ()
        if (cc == 'PT' and len(hits) > 1 and hits[0] and all(
                rows[i].hit == ('division', 'es/pt', v[i]) and i+2 < len(v)
                and v[i+1][:1].isupper() and re.match(r'\d+\.º [A-ZÁÉÍÓÚ]', v[i+2])
                for i in hits)):
            return _blocks(text, rows, 'preamble', [(i, 'division') for i in hits])
        signatures = [j for j in hits if rows[j].hit[:2] == ('signature', 'pt')]
        hits = [j for j in hits if j not in signatures]
        if not hits or not hits[0] or signatures and signatures[-1] >= hits[0]:
            return ()
        cuts = []
        if signatures:
            start = signatures[0]
            if not (start and not rows[start].quoted and v[start].startswith(('Assinada ', 'Aprovada '))):
                return ()
            if hits[0]-start <= 7 and any(line.startswith(('O Secretário de Estado', 'O Primeiro Ministro,'))
                                          for line in v[start+1:hits[0]]):
                cuts.append((start, 'signature'))
            elif len(hits) < 2 or not v[start+1].startswith('Pelo Ministro '):
                return ()
        elif v[hits[0]-1].startswith(('Pelo Ministro ', 'Presidência do Conselho de Ministros,')):
            cuts.append((hits[0]-1, 'signature'))
        else:
            return ()
    if all(rows[i].hit == ('annex', 'es/pt', v[i]) and i+1 < len(v)
           and not rows[i+1].hit and (v[i+1][:1].isupper() or v[i+1].startswith('('))
           for i in hits):
        return _blocks(text, rows, 'provision' if cc == 'BR' else 'preamble',
                       cuts+[(i, 'annex') for i in hits])
    return ()


def _order_blocks(text, cc, languages):
    if cc not in _ORDER_LANG or languages and _ORDER_LANG[cc] not in languages:
        return ()
    rows = list(_rows(text, cc))
    hits = [i for i, r in enumerate(rows) if r.hit]
    if (not hits or len(rows) < 2 or any(r.raw.startswith(('>', '```') if cc == 'CZ' else ('>', '|', '```'))
                                         or _FLAT_TOC.search(r.text) for r in rows)):
        return ()
    v = [r.text for r in rows]
    i, j = hits[0], hits[-1]
    n = len(v)
    kind, lang, label = rows[i].hit
    # Match the publisher's display title, not an inline citation or
    # the duplicate ordinal at the start of the body below it.
    if cc == 'CZ' and v[0].isdecimal() and v[1] == 'SDĚLENÍ' and len(hits) >= 2 and all(
            rows[k].hit == ('annex', 'pl/cs/sk/slavic', v[k]) and rows[k].raw == '## '+v[k]
            and k+1 < n and v[k+1].startswith('**') for k in hits):
        return _blocks(text, rows, 'preamble', [(k, 'annex') for k in hits])
    if (i and i+1 < n and kind == 'provision' and rows[i].raw.startswith('## ')):
        if (cc == 'BR' and hits == [i, i+1] and v[0].startswith('Art. 1⁰ ')
                and v[i-1].endswith('” (NR)') and v[i] == label
                and rows[j].hit[:2] == ('provision', 'es/pt') and v[j].startswith(label+'º ')
                and ' entra em vigor' in v[j]):
            return _blocks(text, rows, 'provision', [(i, 'provision')])
        if i == j and (
                cc == 'ES' and v[0].startswith('En el Diario Oficial ') and v[i-1] == 'ACUERDO:'
                and lang == 'es/pt' and ' Modificación ' in v[i] and v[i+1].startswith('Se modifica ')
                or cc == 'NG' and v[0].startswith('BSD/DIR/') and 'LETTER TO ALL BANKS' in v[:i]
                and v[i] == label and 'Yours faithfully,' in v[i+1:]
                or cc == 'AR' and v[0].startswith('HONORABLE CONCEJO DELIBERANTE') and i >= 2
                and v[i-2].endswith('SANCIONA CON FUERZA DE:') and v[i-1] == 'ORDENANZA'
                and v[i] == label and v[i+1].startswith(') OTORGASE ')):
            return _blocks(text, rows, 'preamble', [(i, 'provision')])
    if cc in ('PT', 'TL', 'BR'):
        return _instrument_blocks(text, cc, v, rows, hits)
    if cc == 'CG' and hits == [0, n-1] and rows[0].raw.startswith('# ') and (
            v[1] == 'PARTIE OFFICIELLE' and 'promulgue la loi dont la teneur' in v[j-1]
            and rows[j].hit[:2] == ('provision', 'en/fr') and v[j].startswith(v[0]+' : ')):
        return _blocks(text, rows, 'preamble', [(j, 'provision')])
    if not i:
        return ()
    if cc == 'CA' and len(hits) >= 2 and any(t.startswith('Registration') for t in v[:i]) and all(
            rows[k].raw.startswith('## ') and rows[k].hit[:2] == ('division', 'en')
            and k+1 < n and (v[k+1].startswith('Marginal note:') or re.fullmatch(r'\d+ \[Repeals\]', v[k+1]))
            for k in hits):
        return _blocks(text, rows, 'preamble', [(k, 'division') for k in hits])
    if (cc == 'TZ' and len(hits) == 2 and kind == 'judgment' and rows[j].hit == ('annex', 'en', v[j])
            and any(t.startswith('GOVERNMENT NOTICE') for t in v[:i]) and all(
                k+2 < n and v[k+2].startswith('(Made under ')
                and re.fullmatch('_{3,}', v[k-1]) and v[k-1] == v[k+1] for k in hits)):
        return _blocks(text, rows, 'preamble', [(j, 'annex')])
    if (cc == 'PA' and i == n-1 and i >= 4 and (kind, lang) == ('provision', 'es/pt')
            and v[0].startswith('Artículo ') and v[i-3].startswith('HECHO en ')
            and v[i-2].startswith('POR EL GOBIERNO ') and v[i-1].startswith('Vicepresidente ')
            and v[i][len(label):].strip() == 'Esta Ley comenzará a regir desde su promulgación.'):
        return _blocks(text, rows, 'provision', [(i, 'provision')])
    if kind != 'enacting':
        return ()
    cuts = [(i, 'enacting_words')]
    if lang == 'es' and i+1 < n and v[i] == label and all(
            rows[k].hit[:2] == ('signature', 'es') for k in hits[1:]):
        if (cc == 'CR' and v[0].startswith('N° ') and v[i-1] == 'EL PRESIDENTE DE LA REPÚBLICA'
                and v[i+1].startswith('Aceptar y ratificar ') and len(hits) == 2 and j == i+2 == n-1
                or cc == 'DO' and v[0].startswith('Res. núm. ') and v[i-1].startswith('Vista: ')
                and v[i+1].startswith('Único: Aprobar ') and len(hits) >= 2
                and v[hits[1]].startswith('Dada en la Sala de Sesiones')):
            cuts.extend([(i+1, 'provision'), (hits[1], 'signature')])
            if (cc == 'DO' and n-2 > j and furniture.PAGE_NO.fullmatch(v[-2])
                    and re.match(r'Ley\. núm\. \d+-\d+ que ', v[-1])):
                cuts.extend([(n-2, 'furniture'), (n-1, 'heading')])
        elif (cc == 'CR' and v[0].startswith('SERVICIO NACIONAL ') and 'EL DIRECTOR GENERAL' in v[:i]
              and n-i >= 3 and all(v[k].startswith(f'{k-i}º—') for k in range(i+1, n))):
            cuts.extend((k, 'provision') for k in range(i+1, n))
        else:
            return ()
    elif lang == 'en' and i == j:
        if (cc == 'FM' and 'CONGRESS OF THE FEDERATED STATES' in v[0]
                and v[i].endswith('MICRONESIA:') and i+1 < n and v[i+1].startswith('1 Section 1. ')):
            cuts.append((i+1, 'provision'))
        elif (cc == 'KN' and v[i-1].startswith('[Published ') and v[-1].endswith('as follows:')
              and n-i <= 3 and 'National Assembly' in ' '.join(v[i:])):
            pass
        elif cc == 'ZA' and ('GAZETTE' in v[0] or v[0] == 'GENERAL EXPLANATORY NOTE:'):
            k = next((p+1 for p in range(i, min(n-1, i+3)) if 'as follows:' in v[p]), None)
            if not k or not v[k].startswith(('1. ', 'Amendment of section ')):
                return ()
            cuts.append((k, 'provision' if v[k].startswith('1.') else 'heading'))
        else:
            return ()
    else:
        return ()
    return _blocks(text, rows, 'preamble', cuts)


def resplit_unlabelled(text: str, lang: str = '', country: str = '') -> tuple[tuple[int, int, str], ...]:
    """Relative UTF-8 own spans of a flat, unlabelled host, or () to abstain.

    Caller must exclude nested envelopes, attachments, quotes, forms, contents
    and fragments. No keys, inferred numbering, or edits to the source text.
    """
    if not text or not ('\n' in text or '\r' in text):
        return ()
    languages = _languages(lang or '', country or '')
    cc = (country or '').split(':')[-1].upper()
    first = text.lstrip().split('\n', 1)[0].strip()
    if _FLAT_REF.search(first):
        return ()
    if _FLAT_EDIT.search(first) and first.endswith(':'):
        if cc == 'BR' and first.startswith('Art. 1⁰ '):
            return _order_blocks(text, cc, languages)
        return ()
    cuts = (_caption_blocks(text, cc, languages) or _display_blocks(text, cc, languages)
            or _journal_blocks(text, cc, languages)
            or _context_blocks(text, cc, languages) or _order_blocks(text, cc, languages))
    if cuts:
        return cuts
    lines, hits = _flat_stream(text, languages)
    if not hits:
        return ()
    seq = None
    starts = []
    prev_kind = ''
    for pos, (i, hit) in enumerate(hits):
        cls, tag, marker = hit
        line = lines[i][1]
        prev = lines[i-1][1] if i else ''
        end = hits[pos+1][0] if pos+1 < len(hits) else len(lines)
        after = lines[i+1][1] if i+1 < end else ''
        if not line or _FLAT_REF.search(prev) or _REF.search(prev):
            return ()
        if absorb._WRAP_END.search(prev) and not (prev.isupper() or prev_kind == 'division'):
            return ()
        if len(hits) == 1 and (not after or line != _flat_label(hit, line)):
            return ()
        start = i
        if cls == 'provision':
            pair = _flat_article(line, hit, after, len(hits) > 1)
            if (not pair or seq and pair != (seq[0], seq[1]+1)
                    or not seq and not pos and i and pair[1] != 1 and tag != 'tr'):
                return ()
            if (not after and prev_kind == 'provision' and i == hits[pos-1][0]+1
                    and len(line) < 46 and len(prev) < 46):
                return ()
            if not after and not line[len(_flat_label(hit, line)):].strip(' .:–—─-'):
                return ()
            if after and not any(s.endswith(('.', ')', ';', ':')) for _, s in lines[i:end]):
                return ()
            floor = hits[pos-1][0]+(2 if prev_kind == 'division' else 1) if pos else 0
            start = _flat_start(lines, i, floor, tag == 'tr')
            seq = pair
        elif cls == 'division':
            if (line != marker or end-i > 5 or pos+1 == len(hits)
                    or hits[pos+1][1][0] not in ('division','provision')
                    or not _flat_captions(lines, i, end)):
                return ()
        elif cls == 'enacting':
            if pos or not line.endswith(':') or (len(hits) == 1 and not after):
                return ()
            cls = 'enacting_words'
        elif cls == 'annex':
            if (line != marker or not after or not _annex(line, marker, after)
                    or pos+1 != len(hits)):
                return ()
        elif cls == 'signature':
            if not seq or pos+1 != len(hits) or not _signature(line, marker, after):
                return ()
        else:
            return ()
        starts.append(Point(lines[start][0], cls))
        if cls == 'enacting_words' and _flat_title(lines[i+1:end]):
            starts.append(Point(lines[i+1][0], 'heading'))
        prev_kind = cls
    if not seq and (len(hits) > 1 or prev_kind != 'annex'):
        return ()
    host = _flat_prefix(lines, hits[0][0], starts[0].kind)
    if starts[0].offset == lines[0][0]:
        host = starts.pop(0).kind
    return partition(text, starts, host) if starts else ()
