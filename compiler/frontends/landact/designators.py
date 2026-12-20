"""Resolve article displays before allocating parents and identities."""
import re

from ..common.latin_ordinals import SUFFIX
from . import formulas, shims

# In a bare display a terminal '-A' is a branch. Do not infer one from a
# sentence such as 'Art. 2 - A norma ...' or 'Art. 2º - O prazo ...'.
_ECHO = re.compile(r'\s*Art\.?\s?(\d+)(?:\.?[º°]|o\b)(?:-([A-Z]{1,2})\b)?(?=[.\s–]|$)')
_ES = re.compile(r'\s*(?:#{1,6}\s*)?(?:\*\*)?(Art[ií]culo\s+(\d+)\s*(' + SUFFIX + r')\.?)(?=\.|:|\s|$)', re.I)


def classify_as(line, classify_line):
    """An ordinal absent from the scanner vocabulary can be mistaken for the
    first word of an overlong title. Give it an ordinary stop *in the scan
    only* when the first sentence starts here, never on e.g. a wrapped
    'Artículo 2 Quáter de la Ley ...' reference. Preserve the stem for
    complete(), which reads the actual line.
    """
    if 'art' in line[:18].lower() and (m := _ES.match(line)) and m[1].endswith('.'):
        tail = line[m.end():].lstrip()
        reading = classify_line(line)
        if reading and reading[:2] == ('art', m[2]) and (not tail or tail[0].isupper()):
            return line[:m.end(2)] + '.' + line[m.end():]
    return line


# Broken lines in treaty text and judicial reasons. A marked display
# is never a continuation. Never search backwards
# across a paragraph to find a preposition.
_TREATY = re.compile(r'Article [IVXLCDM]+/?[.,](?=\s|$)')
_ES_REF = re.compile(r'art[ií]culo [0-9]+[.:](?=\s|$)')
_REG = re.compile(r'Regulation (?:No )?[0-9]+/[0-9]+\b')
_ROMAN = re.compile(r'ARTICLE ([IVXLCDM]+)(/[I1]{1,3}|\.[IVXLCDM]+)')


def wrapped(line, previous, country):
    t = line.strip()
    if country == 'caricom' and _TREATY.match(t):
        return bool(re.search(r'\b(?:mentioned|referred to|specified|provided for) in$', previous))
    if country == 'upu' and _ES_REF.match(t):
        return bool(re.search(r'\b(?:en el|del|al|visto el)$', previous))
    if country == 'icj' and re.match(r'Article \d+(?=[.,\s]|$)', t):
        return bool(re.search(r'\b(?:paragraph \d+|provisions) of$', previous))
    if country == 'cjeu' and (m := _REG.match(t)):
        # A running page title can intervene; a continuing conjunction or
        # verb on the same line also establishes a reference.
        return bool(re.search(r'\bof(?: Implementing)?$', previous)
                    or re.match(r' (?:and|is|in|must|that|should) ', t[m.end():]))
    return False


_PRINTED = re.compile(r'## (Section \d+(?:-\d+)?\.|Art\. ?\d+ ?:|Artikel \d+|SECTION \d+-\d+)')


def _printed_echo(lines, out, c):
    prev = out[-1]
    if (not c.get('label_raw') or c['path'] != prev['path'] or c['context'] != prev['context']
            or c['label_raw'] != prev.get('label_raw') or c['a'] <= prev['a']):
        return False
    m = _PRINTED.fullmatch(lines[prev['a']].strip())
    if not m or any(t.strip() for t in lines[prev['a'] + 1:c['a']]):
        return False
    first = lines[c['a']].strip()
    if not first.startswith(m[1]):
        return False
    rest = first[len(m[1]):]
    if rest and not rest[0].isspace():
        return False
    if m[1].startswith('SECTION '):
        # An old section cited *in the title*, then a complete enacting
        # formula. Neither the index marker nor the citation opens a section.
        if (len(out) != 2 or out[0]['path'] != ['pre'] or c['context'] or
                not re.match(r' OF (?:SAID|THE) CODE\b', rest)):
            return False
        tail = [t.strip() for t in lines[c['a'] + 1:c['b']] if t.strip()]
        if len(tail) != 1 or not formulas.ORDAINED.fullmatch(tail[0]):
            return False
        out.pop()
    out[-1]['b'] = c['b']
    return True


_BR_DISPLAY = re.compile(r'## (Art\. ?\d+|Artigo \d+)')
_CZ_DISPLAY = re.compile(r'## (Čl\. \d+)')
_BR_SEP = re.compile(r'(?:[º°])?(?:[.\-–](?=\s|$)|\s+–\s|$)')


def _echo(lines, prev, cur, country):
    """Confirm two display starts by their *source* lexemes. A generic
    scanner label alone can hide a decimal, a suffix or an amendment.
    """
    if (cur['path'] != prev['path'] or cur['context'] != prev['context']
            or cur['a'] <= prev['a'] or not cur.get('label_raw')):
        return False
    display = _BR_DISPLAY if country == 'br' else _CZ_DISPLAY
    first = lines[prev['a']].strip()
    m = display.fullmatch(first)
    if not m or prev.get('label_raw') != m[1]:
        return False
    text = lines[cur['a']].strip()
    middle = [x.strip() for x in lines[prev['a']+1:cur['a']] if x.strip()]
    if country == 'cz':
        return not middle and text == m[1] == cur['label_raw']
    if text == first and middle == [m[1] + 'º']:
        # Repeated pair (display + bare ordinal), then the operative text.
        text = next((x.strip() for x in lines[cur['a']+1:cur['b']] if x.strip()), '')
        return text.startswith(middle[0] + ' ') and cur['label_raw'] == m[1]
    return (not middle and text.startswith(m[1]) and cur['label_raw'] in (m[1], m[1] + '.')
            and _BR_SEP.match(text, len(m[1])) is not None)


# Only a compact ordinal on the first body line of a matching BR display.
# Require both the ordinal glyph and the branch stop (not “1ºA norma”).
_COMPACT = re.compile(r'\s*Art\.?\s?(\d+)\.?[º°]([A-Z])(?=\.(?:\s|$))')


def _printed_branch(lines, c, num):
    # The display can be truncated to the base number, while the first
    # nonempty line in the same chunk prints the full address with suffix.
    for i in range(c['a'] + 1, c['b']):
        if not lines[i].strip():
            continue
        line = lines[i]
        m = _ECHO.match(line) or _COMPACT.match(line)
        if m and m[1] == num and m[2] and re.match(r'\.?($|\s)', line[m.end():]):
            c.update(path=['art:' + num + '-' + m[2]], label_raw=line[line.index('Art'):m.end(2)])
        break


def complete(lines, chunks, unit, shim):
    """Complete the label from its line, not a later occurrence in the body.

    The scanner reads the address and display separately; in particular its
    generic display grammar can stop at 조, or at the first decimal number.
    """
    country = unit.split(':')[-1].split('-')[0]
    br = shim == 'pt_md' or country == 'br'
    out = []
    for c in chunks:
        if out and _printed_echo(lines, out, c):
            continue
        if len(c['path']) != 1 or not c['path'][0].startswith('art:'):
            out.append(c)
            continue
        line = lines[c['a']]
        num = c['path'][0][4:]
        if out and country in ('br', 'cz') and _echo(lines, out[-1], c, country):
            out[-1]['b'] = c['b']
            continue
        if shim == 'ko':
            m = shims._KO.match(line)
            if m and m[2] and num == m[1] + '-' + m[2]:
                c['label_raw'] = line[line.index('제'):m.end(2)]
        elif br:
            m = shims._PT.fullmatch(line)
            if m and m[2] and num in (m[1], m[1] + '-' + m[2]):
                c.update(path=['art:' + m[1] + '-' + m[2]],
                         label_raw=line[line.index('Art'):m.end(2)])
            elif country == 'br' and m and num == m[1] and not m[2]:
                _printed_branch(lines, c, num)
            elif out and (m := _ECHO.match(line)):
                if m[2] and num == m[1]:
                    c.update(path=['art:' + m[1] + '-' + m[2]],
                             label_raw=line[line.index('Art'):m.end(2)])
                prev = out[-1]
                # A duplicate boundary only if the first provision is *just*
                # a matching display. A repeat after content is a fresh node.
                if (prev['context'] == c['context'] and prev['path'] == c['path']
                        and (h := shims._PT.fullmatch(lines[prev['a']]))
                        and h.groups() == m.groups()
                        and not any(t.strip() for t in lines[prev['a'] + 1:c['a']])):
                    prev['b'] = c['b']
                    continue
        elif unit == 'i:caricom' and (m := _ROMAN.fullmatch(line.strip())):
            # Keep the printed tail literal (including 1 vs I). Slash is
            # reserved for address steps, so encode it within this step.
            if num == m[1].lower():
                c.update(path=['art:' + m[1].lower() + m[2].lower().replace('/', '%2F')], label_raw=m[0])
        elif m := _ES.match(line):
            # Keep the spelling in the address (nonies != novies), folding
            # only the acute as in the unaccented Quater form.
            stem = m[2] + m[3].lower().replace('á', 'a')
            if num in (m[2], stem):
                c.update(path=['art:' + stem], label_raw=m[1])
        out.append(c)
    if country == 'us' and shim is None and out and out[0]['path'] == ['pre']:
        return _ordinance(lines, out)
    return out


_US_SECTION = re.compile(r'## ((?:Section|SECTION) (\d{1,5}(?:[.-]\d{1,5}(?:[A-Z]\d+)?)?)([.:]?))')


def _ordinance(lines, chunks):
    """A publisher can mark any line starting with Section, even in a title,
    a survey or an instruction inserting text into the existing code. Require
    an ordinance and the transition into a separately printed section one.
    """
    pre = chunks[0]
    start = pre['a']
    first = next((j for j, c in enumerate(chunks[1:4], 1) if c['path'] == ['sec:1']), None)
    if not first or chunks[first]['a'] > start + 120 or any(c['context'] for c in chunks[:first + 1]):
        return chunks
    body = chunks[first]['a']
    if not start < body < len(lines)-1:
        return chunks
    marker, printed = lines[body].strip(), lines[body+1].strip()
    suffix = marker == '## Section 1' and printed.startswith(('Section 1, That ', 'Section 1/ That '))
    bare = marker == '## Section 1' and printed.startswith('Section 1 That ')
    if not (bare or suffix) and marker not in ('## Section 1.', '## Section 1:'):
        return chunks
    header = ' '.join(t.strip() for t in lines[start:chunks[1]['a']] if t.strip())
    if not re.search(r'\b(?:an ordinance|ordinance no\b)', header, re.I):
        return chunks
    stop = next((i for i in range(body-1, start, -1) if lines[i].strip()), start)
    verb = next((i for i in range(stop, max(start, stop-3), -1) if lines[i].strip() and formulas.ORDAINED.fullmatch(
        ' '.join(s.strip() for s in lines[i:stop+1] if s.strip()))), None)
    if verb is None:
        return chunks
    if first > 1:
        a = chunks[1]['a']
        m = _US_SECTION.fullmatch(lines[a].strip())
        if (not m or not m[1].startswith('SECTION ') or '.' not in m[2] or m[3]
                or not re.search(r'\bAN ORDINANCE AMENDING\b', header)
                or not re.search(r'\b(?:OF|AMENDING|ADDING|REPEALING)$', header)
                or not 1 < verb-a <= 8 or not (suffix or printed.startswith(marker[3:] + ' '))
                or any(c['path'] != ['sec:' + m[2]] or c['a'] > a+1 for c in chunks[1:first])
                or not re.match(re.escape(m[1]) + r' (?:OF (?:ORDINANCE|CHAPTER)|THEREOF|RELATING TO)\b',
                                lines[a+1].strip()) or any(t.lstrip().startswith('#') for t in lines[a+2:verb])):
            return chunks
    out = [dict(pre, b=stop+1, verb=verb)]
    folded = None
    for c in chunks[first:]:
        a = c['a']
        prior = out[-1]
        if folded == (a, c['path']) and not c['context']:
            prior['b'] = max(prior['b'], c['b'])
            continue
        folded = None
        if (a == prior['a'] + 1 and c['path'] == prior['path'] and not c['context']
                and prior.get('echo_label') and prior['echo_label'][1] == a):
            prior['b'] = max(c['b'], prior['b'])
            continue
        m = _US_SECTION.fullmatch(lines[a].strip()) if a+1 < len(lines) else None
        if m and not c['context'] and len(c['path']) == 1 and c['path'][0].startswith('sec:'):
            echo = lines[a+1].strip()
            exact = c['path'] == ['sec:' + m[2]]
            enact = m[2].isdigit() and re.match(re.escape(m[1]) + r' +That ', echo)
            if (exact and echo.startswith(m[1] + ' ') and (m[3] or enact)
                    and c.get('label_raw') in (m[1], m[1][:-1])):
                c = dict(c, echo_label=(a, a+1), label_raw=m[1])
            elif a == body and suffix and exact:
                c = dict(c, echo_label=(a, a+1), label_raw=printed[:10])
            elif (m[3] != ':' and prior.get('echo_label') and a > prior['a'] + 1
                  and not prior['context'] and prior['path'][0].startswith('sec:')):
                before = next((s.rstrip() for s in reversed(lines[max(a-3, prior['a']):a]) if s.strip()), '')
                if m[3] == '.':
                    fold = (exact and '.' in m[2] and echo == m[1]
                            and re.search(r'\b(?:in accordance with|listed under)$', before))
                else:
                    after = next((s.strip() for s in lines[a+2:a+5] if s.strip()), '')
                    fold = ((exact and m[2].isdigit() and 1 <= int(m[2]) <= 36
                             and re.search(r'\bQuarter\b.{0,36}(?:\bof(?: -)?|,)$', before)
                             and re.match(re.escape(m[1]) + r', Township \d+(?: North| South)?,? Range \d+\b', echo))
                        or _edit(lines, prior, m[2], echo)
                        or (exact and '.' in m[2] and _insert(before, echo, m[1], m[2], after)))
                if fold:
                    folded = a+1, c['path']
                    prior['b'] = max(prior['b'], c['b'])
                    continue
        out.append(c)
    if out[-1]['path'][0].startswith('sec:') and not out[-1]['context']:
        out[-1]['ordinance'] = True
    return out


def _edit(lines, prior, num, echo):
    """Instructions addressed to the very section named in the clause."""
    if '.' not in num or not re.match(re.escape('Section ' + num) +
                                     r' (?:first paragraph|Subsection \d+), (?:change phrase|after),', echo):
        return False
    a = prior['echo_label'][1]
    intro = ' '.join(s.strip() for s in lines[a:a+3])
    return bool(re.match(re.escape(prior['label_raw']) + r' +That Section ' + re.escape(num) +
                         r', of Ordinance \d+, be, and the same is hereby amended as follows:', intro))


def _insert(before, echo, label, num, after):
    if re.search(r'\bamended by adding thereto$', before):
        return echo == label + ' to read as follows:' and after.startswith(num + ' ')
    if re.search(r'\bamended, by amending$', before):
        m = re.fullmatch(re.escape(label) + r' ([A-Z][A-Za-z ]{1,60}) to read as follows:', echo)
        return m and after.startswith(num + ' ' + m[1] + ':')
