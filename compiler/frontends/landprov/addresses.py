"""Printed member designations. Never synthesize a label from an address."""
import re
from . import labels


_CFR_NUM = r'\d+\.\d[0-9A-Za-z]*(?:-\d[A-Za-z0-9]*)*(?:\([A-Za-z0-9]+\))*'
_CFR = re.compile(rf'§§?\s*{_CFR_NUM}(?:[-–](?:§\s*)?{_CFR_NUM})?(?=$|\s)')
_AU_NUMBER = r'\d{1,5}(?:\.\d{1,5})*[A-Z]{0,4}'
_AU_OPEN = re.compile(rf'(\[?)({_AU_NUMBER})(\]?)(?:([-,]\s*)({_AU_NUMBER}))?(?=\s|$)')


def au_number(stem, line):
    """A stand-alone number needs corroboration by its member (not a year or a date)."""
    m = _AU_OPEN.match(line)
    if not m or bool(m[1]) != bool(m[3]):
        return None
    if m[5] and not line[m.end():].lstrip().startswith(('(Repealed)', '[Repealed]')):
        return None
    parts = (m[2] + ('.' + m[5] if m[5] else '')).lower().split('.')
    address = stem.rsplit('sec-', 1)[-1].split('-')
    if len(parts) == 2 and m[4] and m[4].startswith(',') and len(address) == 1:
        parts.pop()  # file for the first section of a comma-separated repeal
    if 'sec-' not in stem or len(address) != len(parts):
        return None
    if all(a.lstrip('0') == b.lstrip('0') for a, b in zip(address, parts)):
        return m[0]
    return None


def plural_article(number, line):
    """A plural article heading with a singular number and operative dash."""
    m = re.match(r'Art[ií]culos\s+(\d{1,5})\.(?=\s*[-–—])', line.strip(), re.I)
    if m and int(m[1]) == number:
        return m[0]


def provision(unit, stem, line, markup):
    if unit == '2:eu' and stem in ('art-sole', 'text') and re.fullmatch('Sole article', line, re.I):
        return line
    if unit == '2:cr-gaceta' and stem == 'disposiciones-transitorias':
        if m := re.match(r'Transitorio\.(?=\s|$)', line, re.I):
            return m[0]
    if unit == 'l:cr' and (m := re.fullmatch(r'articulo-(\d+)', stem)):
        if int(m[1]) == 1 and (sole := re.match(r'[ÚU]nico(?=\.[—-] )', line, re.I)):
            return sole[0]
        if label := plural_article(int(m[1]), line):
            return label
    if unit == '2:us-cfr' and stem.startswith('sec-') and markup:
        m = _CFR.match(line) or re.match(r'\d+\.\d+-\d+(?=\s)', line)
        if m:
            return m[0]
    if unit == '2:cn-gongbao-split':
        if stem.startswith('pt-') and (pt := labels.point_label(line)):
            return pt[1]
        if stem.startswith('art-') and (m := re.match(r'[-–—]\s*[”"“](第[一二三四五六七八九十百]+[条條])[”"“]', line)):
            return m[1]
    if ((unit in ('l:cr', '2:cr-gaceta') and stem.startswith('articulo-')) or
            (unit == 's:ar-b' and stem.startswith('art-'))):
        m = re.match(r'(?:Art[ií]culo\.?|Art\.)\s*\d{1,5}[º°]?\.?(?=\s*[-–—])', line, re.I)
        if m:
            return m[0]
    if unit == 'l:tr' and stem == 'summary':
        # No space in some runs; not a date, range or decimal amount.
        m = re.match(r'\d{1,3}[-.](?=\(?[A-ZÇĞİÖŞÜ])', line)
        if m:
            return m[0]
    if unit in ('s:au-nsw', 's:au-qld'):
        return au_number(stem, line)
    return None


_DIVISION = re.compile(r'(?:Cap[ií]\??tulo|Secci[oó]n|T[ií]tulo|Se[çc][ãa]o|Subse[çc][ãa]o|'
                       r'Subdivision|Division|Part|Chapter|Section|Title)\s+'
                       r'(?:\d+[a-z]{0,3}|[ivxlcdm]+|[a-z]|[uú]nic[ao]|s[ée]tim[ao])\b', re.I)
_ANNEX = re.compile(r'(?:Appendix|Schedule|Anexo)\s+(?:\d+[a-z]{0,3}|[ivxlcdm]+|[a-z])\b|'
                    r'Anexo[ivxlcdm]+\b|\d+\.\s*pielikums\b', re.I)
_STRUCTURAL = {'structural_heading', 'structural_heading_following', 'chapter', 'section',
               'replacement_heading', 'division', 'schedule_part'}


def structure(node, unit, blobs, ordinal_heading):
    """Only the structure itself has an address, not the duplicate title child."""
    kind = node['kind']
    if kind not in ('annex', 'heading') or node.get('label_raw'):
        return
    ext = node.get('ext') or {}
    if kind == 'heading' and ext.get('role') not in _STRUCTURAL:
        return
    if unit not in ('2:us-cfr', '2:cn-gongbao-split', '2:cr-gaceta', 'l:cr', 's:ar-b', 's:br-sp',
                    '2:eu', 's:au-nsw', 's:au-qld', 'l:lv-local', '2:lv-vestnesis-split'):
        return
    h, a, b, _ = node['segments'][0]
    opening = blobs[h][a:min(a + 512, b)].decode('utf-8', 'ignore')
    line = opening.split('\n', 1)[0].strip(' \t#*-\r')
    lab = None
    if unit == '2:cr-gaceta' and ext.get('role') == 'section' and (m := _DIVISION.match(opening)):
        lab = m[0]
    elif kind == 'annex' and (m := _ANNEX.match(line)):
        lab = m[0]
    elif kind == 'heading' or unit in ('s:au-nsw', 's:au-qld'):
        if m := _DIVISION.match(line) or re.match(r'第[一二三四五六七八九十百零〇0-9]+[章节節編编]', line):
            lab = m[0]
        elif unit in ('l:cr', '2:cr-gaceta', 's:ar-b'):
            words = re.split(r'\s*[:—–-]|\s{2,}', line, 1)[0].strip()
            if ordinal_heading(words):
                lab = words
        elif kind == 'annex':
            stem = ext.get('file', '').rsplit('.', 1)[0]
            lab = au_number(stem, line)
    if lab and lab.encode() in blobs[h][a:min(a + 512, b)]:
        node.update(label_raw=lab, label_source='text')
