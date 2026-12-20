"""Secondary boundaries in Belgian publication runs. Positions are source bytes."""
from bisect import bisect_right
import re

from . import labels as L


# A byline requires a published initial, not just a reference to an office.
_OFFICE = re.compile(
    r"(?:Les membres du Collège|L[ea] (?:Vice-Premi(?:er|ère) )?"
    r"(?:Ministre|Gouverneur|Président|Fonctionnaire dirigeant))\b"
    r"[^.\n;:]{0,170}(?:,| :| Mme)\s+(?:Le Fonctionnaire dirigeant, )?(?:Mme )?"
    r"[A-ZÉ](?:h)?\.(?:-[A-Z]\.)? [A-ZÉÀ]")
_SIGN = re.compile(
    r"Gesehen, um dem königlichen Erlass vom .{1,48} beigefügt zu werden|"
    r"Gegeben zu [^,\n]{1,90}, den \d.{1,28}\d{4}\.?\s+[A-Z]{3,} Von Königs wegen|"
    r"Donné à [^,\n]{1,90}, le \d.{1,28}\d{4}\.?\s+[A-Z]{3,} Par le Roi|"
    r"Par le Roi :\s+Le Ministre")
_BYLINE = re.compile(r'(?<!\S)(?:Les membres du Collège|Le |La )')
_TRAILER = re.compile(r'(?<!\S)(?:_{4,} Notes?\b|CHECK-LIST (?=1\. ))')
_OPINION = re.compile(r"AVIS N[°º] \d[.\d]*/\d+ DE LA SECTION DE LEGISLATION DU CONSEIL D['’]ETAT")
_SECTION = re.compile(r'Sous-section \d+\. - .{1,125}?(?= \d{1,3}(?: bis)?\. [A-ZÉÀ])')
_RULE = re.compile(r'(?<!\S)R[EÈ]GLE INTERPR[EÉ]TATIVE \d+(?= QUESTION\b)')
_JUDICIAL = re.compile(r'(?:[AB]\.\d+(?:\.\d+)*\.|II\. La procédure|III\. En droit)(?=\s)')
_ROMAN = re.compile(r'[IVX]+\.(?:\d+\.)? (?=[A-ZÉÀ])')
_NUMERIC = re.compile(r'\d{1,2}\. [A-ZÉÀ][^;:!?]{1,86}$')
_POINT = re.compile(r'Point \d+\.(?: *\d+\.)+$')
_PROSE = re.compile(r" (?=(?:[A-Z]\.|\d+\.|[LD]['’]|(?:Par|Ce(?:tte|t|s)?|Une?|Les?|La|Dans|Il|Elle|Si|Pour|En|A[yv]ant|De|Het|Dit) ))")
_MARKS = re.compile(rb'@@@###(?:(?P<art>Article 1er|Art\. \d+)\.|(?P<head>CHAPITRE [IVX]+(?:er)?\.)|(?P<end>\{/text\}))')


def _tagged(data, a, b, lg):
    """Only promote a complete consecutive run of publisher-marked articles."""
    marks = list(_MARKS.finditer(data, a, b))
    nums = [int(m['art'].split()[1].removesuffix(b'er')) for m in marks if m['art']]
    if len(nums) < 2 or nums != list(range(1, len(nums)+1)) or marks[0].start() != a:
        return []
    result = []
    for j, m in enumerate(marks):
        start = m.start()
        end = marks[j+1].start() if j+1 < len(marks) else b
        if m['head']:
            # The next marker can also introduce an ordinary paragraph.
            after = data.find(b'@@@###', m.end(), end)
            if after >= 0:
                result.extend([(start, after, 'heading', None), (after, end, 'note', None)])
            else:
                result.append((start, end, 'heading', None))
        elif m['art']:
            raw = m['art'].decode()
            result.append((start, end, 'provision', dict(key=raw.split()[1].removesuffix('er'),
                           label_raw=raw, block_lang=lg, lang=lg)))
        else:
            result.append((start, end, 'note', None))
    return [(u, u+len(data[u:v].rstrip()), k, r) for u, v, k, r in result]


def _caption(line, court, circular, series, numbered):
    if court and (m := _JUDICIAL.match(line)):
        return m.end()
    if m := _SECTION.match(line) or _OPINION.match(line):
        return m.end()
    if circular and (_POINT.fullmatch(line) or numbered and _NUMERIC.fullmatch(line)):
        return len(line)
    if (circular or series) and (m := _ROMAN.match(line)):
        if prose := _PROSE.search(line, m.end()+1, 155):
            return prose.start()
        if len(line) < 95:
            return len(line)
    return 0


def _signed(line):
    if _SIGN.match(line):
        return 0
    for m in _BYLINE.finditer(line):
        if _OFFICE.match(line, m.start()):
            return m.start()
    return None


_INSET = re.compile(r'(?:CHAPITRE|Section|Sous-section|PARTIE) ')
_ITEM = re.compile(r' (?=(?:\d{1,3}|\d \d)\. ?[A-ZÀ-Ý])')
_WRAPPED = re.compile(r'\n(?:\n)?[a-zà-ÿ][^.;:|\n]{1,150}(?= Article \d+, §)')
_COMMENT = re.compile(r" (?=(?:L['’]article |En exécution de l['’]article |Les articles |Article )\d)")


def _insets(line, annex):
    """Divisions printed inside schedules or explanatory reports.

    Only break after a completed sentence or list; shortened references
    and labels immediately introducing an article's caption stay intact.
    An adjacent lower division can itself delimit the upper title.
    """
    if not _INSET.search(line) or '|' in line or '\t' in line:
        return
    divisions = [m for m in L.DIV_TITLE.finditer(line) if _INSET.match(m[0])]
    prev = -1
    for i, match in enumerate(divisions):
        a = match.start()
        if a != prev:
            if a == 0:
                if not (annex and match[0].startswith('PARTIE ')):
                    continue
            elif not line[:a].endswith(('. ', '; ')) or re.fullmatch(
                    r'Art(?:icle)?\.? \d+\w*\. ', line[:a]):
                continue
            if L._open_quote(line[:a]):
                continue
        z = divisions[i+1].start() if i+1 < len(divisions) else len(line)
        if body := (_ITEM if annex else _COMMENT).search(line, match.end(), z):
            z = body.start()
        title = line[match.end():z].strip()
        if not title or len(title) > 230 or re.search(r'[»;<>]|\. [A-ZÀ-Ý]', title):
            continue
        yield a, z
        prev = z


def subdivide(pieces, data, lines, offsets, qd, zn, lg, court):
    """Split only at standalone captions; retain the original article key once.

    Unnumbered acts can have several text runs. Within an article its
    continuation after a separate heading is documentary material, not a
    second provision with the same address.
    """
    circular = bool(re.search(r'\b(?:Circulaire|Omzendbrief)\b', lines[0], re.I))
    series = not court and any(x.startswith('I. ') for x in lines) and any(x.startswith('II. ') for x in lines)
    numbered = circular and any(x.startswith('1. ') for x in lines) and any(x.startswith('2. ') for x in lines)
    contents = False
    for a, b, kind, row in pieces:
        first = bisect_right(offsets, a)-1
        if not qd[first] and data.startswith(b'@@@###', a) and (marked := _tagged(data, a, b, lg)):
            yield from marked
            continue
        if contents and (row or re.match(rb'TITRE \w+\. - ', data[a:a+40])):
            contents = False
        if kind == 'heading' and contents:
            yield a, b, 'note', None
            continue
        if kind == 'signature':
            yield a, b, kind, row
            continue
        plain = bool(row and row['key'] == 'text')
        # Each cut describes its right-hand side. A caption ends before
        # attached prose, including numbered items in long annex lines.
        cuts = {}
        # A trailing division may already have been lifted by the main
        # splitter, along with an article-by-article comment on that line.
        if kind == 'heading' and zn[first].startswith('rpt:') and not qd[first]:
            head = data[a:min(b, a+700)].decode(errors='ignore')
            if _INSET.match(head) and (div := L.DIV_TITLE.match(head)):
                if body := _COMMENT.search(head, div.end(), 250):
                    title = head[div.end():body.start()]
                    if title and not re.search(r'[.;:|<>»]', title) and not L._open_quote(title):
                        cuts[a+len(head[:body.start()].encode())] = 'body'
        signed = False
        for j in range(first, bisect_right(offsets, b-1)):
            start = offsets[j]
            line = lines[j]
            if not line or qd[j]:
                continue
            partial = start < a
            if partial:
                if not zn[j].startswith(('ann:', 'rpt:')) or L._open_quote(data[start:a].decode()):
                    continue
                start = a
                line = data[a:min(b, offsets[j]+len(line.encode()))].decode()
            if start + len(line.encode()) > b:
                line = data[start:b].decode()
            if line.startswith('Table des matières ') and '. . .' in line:
                contents = True
            if contents:
                continue
            if not signed and kind != 'heading' and zn[j].startswith(('ann:', 'rpt:')):
                for left, right in _insets(line, zn[j].startswith('ann:')):
                    if not left and start == a and row:
                        continue
                    stop = start + len(line[:right].encode())
                    if right == len(line) and stop < b and zn[j].startswith('rpt:'):
                        wrap = _WRAPPED.match(data[stop:min(b, stop+380)].decode(errors='ignore'))
                        if wrap:
                            stop += len(wrap[0].encode())
                    cuts[start + len(line[:left].encode())] = 'heading'
                    cuts[stop] = 'body'
            if partial or signed or not plain and row and start == a:
                continue
            # Attestations may wrap over initials or include a blank before
            # the royal formula. Never extend a byline across a new paragraph
            # (e.g. when the next enactment follows an opinion).
            pos = None
            if kind != 'heading' and b-start < 3500:
                tail_text = data[start:b].decode()
                pos = _signed(tail_text[:len(line)+130])
            if pos is not None and pos < len(line):
                sign = start + len(line[:pos].encode())
                tail = _TRAILER.search(line, pos)
                attestation = tail_text[pos:tail.start() if tail else None]
                if signed_prefix := _SIGN.match(attestation):
                    attestation = attestation[signed_prefix.end():]
                if '\n\n' in attestation or len(attestation) > 900:
                    continue
                cuts[sign] = 'signature'
                signed = True
                if tail:
                    t = start + len(line[:tail.start()].encode())
                    if tail[0].startswith('CHECK'):
                        cuts[t] = 'heading'
                        cuts[t+10] = 'annex'
                    else:
                        cuts[t] = 'note'
                continue
            if (cap := _caption(line, court, circular, series, numbered)):
                stop = start + len(line[:cap].encode())
                cuts[start] = 'heading'
                cuts[stop] = 'body'
            if 'QUESTION' in line:
                for m in _RULE.finditer(line):
                    cuts[start + len(line[:m.start()].encode())] = 'heading'
                    cuts[start + len(line[:m.end()].encode())] = 'body'
        if not cuts:
            yield a, b, kind, row
            continue
        cursor, role, emitted = a, kind, 0
        for end, following in sorted(cuts.items()) + [(b, None)]:
            while cursor < end and data[cursor] in b' \r\n\t':
                cursor += 1
            if cursor < end:
                stop = cursor + len(data[cursor:end].rstrip())
                entry = None
                if role == 'provision':
                    entry = row
                    if emitted:
                        entry = dict(row, scope=list(row.get('scope') or []) + ['sec:_' + str(emitted+1)])
                    emitted += 1
                yield cursor, stop, role, entry
            cursor = end
            role = following if following != 'body' else (
                kind if plain or kind in ('annex', 'note') else 'note')
