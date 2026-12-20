"""Detached enacting words at the end of recitals or before an unmarked body."""
import re


_VERB = re.compile(r'(?:DECRETA|RESUELVE|RESOLVE|ACUERDA|ARR[ÊE]TE|D[ÉE]CR[ÈE]TE|VERORDNET|D[ÉE]CIDE)\s*:', re.I)
_SPACED = re.compile(r'(?:D\s+E\s+C\s+R\s+E\s+T\s+A|R\s+E\s+S\s+U\s+E\s+L\s+V\s+E)\s*:?', re.I)
_START = re.compile(r'(?:Faço saber que|O PRESIDENTE DA REPÚBLICA,? (?:no uso|faço)|BE IT ENACTED|'
                    r'NOW,? THEREFORE|ENACTED by|IT IS HEREBY ORDERED)\b', re.I)
_END = re.compile(r'(?:decreta|resolve|lei(?: complementar)?|decreto|resolução|follows|ordered)\s*:\s*[—–-]*$', re.I)
ORDAINED = re.compile(r'BE IT ORDAINED BY [^:;]{1,200}:', re.I)
_BODY = re.compile(r'(?:#+\s*|(?:Art(?:icle|igo|ículo)?\.?|Section|CAP[ÍI]TULO)\s*\d|\d+[.)])', re.I)


_ORDER = re.compile(r"NOW, THEREFORE, I, [\w .’'-]{2,100}, President of the Philippines, "
                    r'by virtue of the powers vested in me by law, do hereby(?= (?:create|declare) \S)', re.I)


def detached(data, start, end, whole, country=''):
    """Match complete lines, not a reference or an extract from an article."""
    candidate = None
    limit = min(end, start + 16384) if whole else end
    for line in re.finditer(rb'[^\n]+', data[start:limit]):
        if line.end() + start == limit < end:
            break
        text = line[0].decode().strip()
        if not text:
            continue
        if _BODY.match(text):
            if whole:
                break
            candidate = None
            continue
        if re.search(r'\b(?:Hei|Ha) por bem (?:Decretar|ordenar) o seguinte:$', text, re.I):
            return start + line.start(), start + line.end()
        if whole and country == 'ph' and (m := _ORDER.match(text)):
            a = start + line.start() + line[0].index(m[0].encode())
            return a, a + len(m[0].encode())
        if _START.match(text):
            candidate = start + line.start()
        if candidate is not None and start + line.end() - candidate > 2048:
            candidate = None
        if candidate is not None and _END.search(text):
            return candidate, start + line.end()
        if country == 'es' and not whole and text == 'ACUERDO:':
            return start + line.start(), start + line.end()
        if ORDAINED.fullmatch(text) or _VERB.fullmatch(text) or _SPACED.fullmatch(text):
            return start + line.start(), start + line.end()
    return None


DIVISION = re.compile(r'(?:CAP[ÍI]TULO|SE[CÇ]ÃO|T[ÍI]TULO|SECCI[ÓO]N|CHAPTER)\s+(?:[IVXLCDM]+|\d+)\b', re.I)



def sole(lines, start):
    """Explicit singular articles, including marked headings after an enacting verb."""
    prev, found = '', None
    for n in range(start, len(lines)):
        t = lines[n].strip()
        if not t:
            continue
        if _VERB.fullmatch(prev):
            t = t.removeprefix('## ')
        m = re.match(r'(Artigo\s+[uú]nico)\s*[.—–:-](?:\s|$)', t, re.I)
        if m and prev.endswith(':'):
            if found:
                return None
            found = n, m[1]
        prev = t
    if found:
        n, label = found
        return [dict(path=['pre'], label_raw=None, context=[], a=start, b=n),
                dict(path=['art:unico'], label_raw=label, context=[], a=n, b=len(lines))]
