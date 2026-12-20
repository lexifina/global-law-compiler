"""Transcribe designations of classified displays. Never infer structure here."""
import re

from ..common.label_numbers import roman_canonical
from ..common.printed_label import printed_label
from compiler.tests.shared.absorb import match_line


# The shared matcher also sees prose and so abstains on some isolated headings,
# notably 'Section 6.1', Roman ordinals, and letters on schedules. Keep the
# entire marker, or nothing: not just 'Section 6', or 'Nr' from the next line.
_NUM = r'\d+(?:[.:]\d+)*(?:\.[ªº]|[a-zA-Z])?'
_DIV = re.compile(
    r'(?i:section|chapter|part[e]?|subpart|division|article|titre|chapitre|t[íi]tulo|cap[íi]tulo|'
    r'(?:sub)?se(?:c?[çc][ãa]o|cci[óo]n)|hoofdstuk|titel|deel|afdeling|paragraaf|bab|bagian|'
    r'paragraf|rozdzia[łl]|dzia[łl])\s+'
    rf'(?P<ordinal>{_NUM}|[IVXLCDMivxlcdm]+|(?i:[UÚ]nic[oa]))[.:]?')
_ES = re.compile(r'(?i:t[íi]tulo|cap[íi]tulo)\s+(?:PRIMERO|SEGUNDO|TERCERO|CUARTO|QUINTO|'
                 r'SEXTO|S[ÉE]PTIMO|OCTAVO|NOVENO|D[ÉE]CIMO)\.')
_EAST = re.compile(r'(?:第\s*[一二三四五六七八九十百千万〇零\d]+\s*[章節节編编款]|제\s*\d+\s*[장절관편])')
_ID = re.compile(r'(?i:bagian\s+ke(?:satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|'
                 r'sebelas|(?:dua|tiga|empat|lima|enam|tujuh|delapan|sembilan)\s*belas))\b[.:]?')
_TR = re.compile(r'(?:ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU|ONUNCU)\s+(?:BÖLÜM|KISIM)\b')
_FORM = r'(?:별지\s*제\s*\d+\s*호\s*서식|별표\s*\d+)'
_KO = re.compile(rf'(?:\[{_FORM}\]|{_FORM})')
_SCHEDULE = re.compile(r'(?i:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)\s+SCHEDULE[.:]?')
_ANNEX = re.compile(
    r'(?i:za[łl][ąa]cznik|lampiran|anexo|annexe?|appendix|schedule|anlage|anhang|bijlage|allegato)\s+'
    r'(?:(?i:nr\.?|no\.?|n[º°])\s*)?'
    rf'(?P<ordinal>{_NUM}|[IVXLCDM]+|[A-Z]|“[A-Z]”|"[A-Z]"|(?i:[ÚU]nico|unique))[.:]?')
_EXPL = re.compile(rf'(?i:pasal|artikel|§)\s*{_NUM}[.:]?')
_REFERENCE = re.compile(r'(?i)(?:of|under|applies|is|van|de|da|du|del|des|der|nach)\b')


def _literal(line, m, *, annex=False):
    if 'ordinal' in m.groupdict():
        value = m['ordinal']
        if re.fullmatch('[IVXLCDMivxlcdm]+', value) and not roman_canonical(value):
            return ''
    rest = line[m.end():]
    if rest and not rest[0].isspace() and not rest.startswith(('—', '–', '- ')):
        return ''
    if not annex and _REFERENCE.match(caption := rest.lstrip()):
        # On classified headings only. A capitalized article can introduce
        # the title itself; keep the reference veto for running prose.
        marker = m[0].split()[0].lower()
        if not (
            marker == 'hoofdstuk' and caption.startswith('De ')
            or marker == 'chapitre' and re.match(r'Du [A-ZÀ-ÖØ-Þ]', caption)
            or marker in ('título', 'titulo', 'capítulo', 'capitulo')
            and m[0].endswith('.')
            and re.match(r'(?:(?:De (?:la|las|los)|DE (?:LA|LAS|LOS)) \S|(?:Del|DEL) [A-ZÁÉÍÓÚÜÑ])', caption)
        ):
            return ''
    return m[0]


def designation(kind, line, lang):
    """On one line already assigned a role; no title, contents or body text."""
    if kind == 'annex':
        m = _KO.match(line) or _ANNEX.match(line) or _SCHEDULE.match(line)
        if m:
            return _literal(line, m, annex=True)
    elif kind == 'note':
        if m := _EXPL.match(line):
            return _literal(line, m)
    elif kind == 'division':
        if m := _EAST.match(line):
            return m[0]
        if m := _ES.match(line) or _DIV.match(line) or _ID.match(line) or _TR.match(line):
            return _literal(line, m)
    else:
        return ''

    hit = match_line(line)
    if hit and hit[0] == ('provision' if kind == 'note' else kind):
        lab = printed_label(line, lang)
        if lab and line.startswith(lab):
            return lab
        # Written ordinals, e.g. 'CAPITULO SEGUNDO.' No bare schedule word.
        token = hit[2]
        if kind == 'division' and line.startswith(token) and ' ' in token:
            if re.fullmatch(r'[IVXLCDMivxlcdm]+', token.split()[-1]) and not roman_canonical(token.split()[-1]):
                return ''
            stop = len(token)
            if line[stop:stop + 1] in ('.', ':'):
                stop += 1
            if not line[stop:] or line[stop].isspace() or line[stop] in '—–':
                return line[:stop]
    elif not hit and kind == 'division' and line[:1].isnumeric():
        return printed_label(line, lang)
    return ''


def apply(data, nodes, lang):
    """Use an opening display once, also on its direct, co-starting division.

    No occurrence label or address changes: provisions are labelled earlier,
    before their own words and path are recorded. A division without a direct
    opening head must not borrow a descendant's label from its computed hull.
    """
    divisions = {n['node_key']: n for n in nodes if n['kind'] == 'division'}
    for n in nodes:
        kind = n['kind']
        if n.get('label_source') != 'counted' or not n['segments']:
            continue
        parent = None
        if kind == 'heading':
            role = n.get('ext', {}).get('role')
            if role is None and n['parent_key'] in divisions:
                parent = divisions[n['parent_key']]
            elif role != 'division_head':
                continue
            kind = 'division'
        elif kind != 'annex' and not (kind == 'note' and n.get('ext', {}).get('role') == 'explanatory'):
            continue
        h, start, end, _ = n['segments'][0]
        # Bound the work and never complete an incomplete token at the cutoff.
        part = data[start:min(start + 2048, end)]
        if b'\n' not in part and len(part) < end - start:
            continue
        line = part.partition(b'\n')[0].decode().strip()
        line = re.sub(r'^#{1,6}\s+', '', line)
        lab = designation(kind, line, lang or '')
        if lab and line.startswith(lab):
            n.update(label_source='text', label_raw=lab)
            if (parent and parent.get('label_source') == 'counted' and parent['segments']
                    and parent['segments'][0][:2] == [h, start] and end <= parent['segments'][0][2]):
                parent.update(label_source='text', label_raw=lab)
