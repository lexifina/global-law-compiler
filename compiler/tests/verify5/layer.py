"""Independent reconstruction for the reading-order, text-layer@1 profile only.

Use output from a fresh held-file extraction, not the store's text. Compare one
source at a time, with an independently measured page count. A textless file can
have complete page accounting but this check alone cannot establish a tree pass.
"""
from hashlib import sha256
from unicodedata import normalize


_CONTROL = {c: ' ' for c in [*range(32), 127] if c not in (9, 10)}


def pages(layer):
    parts = layer.decode('utf-8', 'replace').split('\f')
    if not parts[-1].strip():
        parts.pop()
    body, intervals, missing = bytearray(), [], []
    for page, part in enumerate(parts, 1):
        lines = part.replace('\r\n', '\n').replace('\r', '\n').translate(_CONTROL).split('\n')
        text = '\n'.join(s.rstrip(' \t') for s in lines).strip('\n')
        if not text.strip():
            missing.append(page)
            continue
        begin = len(body)
        body.extend(normalize('NFC', text).encode('utf-8') + b'\n')
        intervals.append([page, begin, len(body)])
    return bytes(body), intervals, missing


def layer_errors(layer, source, count, texts, marks, acquisitions, blob):
    data, intervals, missing = pages(layer)
    errors = []
    if not count or count != len(intervals) + len(missing):
        errors.append('page_count')
    noted = [(r.get('at') or {}).get('page') for r in marks
             if r.get('document') == source and r.get('reason') == 'no_text_layer' and r.get('span') is None]
    if not all(type(i) is int for i in noted) or sorted(noted) != missing:
        errors.append('page_marks')
    if len(texts) != int(bool(data)):
        return errors + ['text_rows']
    if not data:
        return errors
    t, = texts
    ext = t.get('ext') or {}
    if t.get('source_sha256') != source or acquisitions.get(t.get('acquisition'), {}).get('source_sha256') != source:
        errors.append('source')
    if t.get('method') != 'text_layer' or t.get('offset_unit') != 'utf8-bytes':
        errors.append('method')
    if ext.get('textless') != missing or ext.get('pages') != count or t.get('page_map') != intervals:
        errors.append('page_map')
    h = sha256(data).hexdigest()
    if t.get('text_sha256') != h or blob(h) != data:
        errors.append('stream')
    return errors
