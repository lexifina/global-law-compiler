"""Independent page and population checks for the preserved-layout profile.

Use freshly measured outputs and sizes, not values from the store under test.
Hash *all* input files before calling population. Blank and over-size inputs
stay in the ledger; missing measurements are not a reason for exclusion.
"""
from unicodedata import normalize


def layer_result(raw, count):
    parts = raw.split(b'\f')
    if not parts[-1].strip():
        parts.pop()
    if type(count) is not int or count < max(1, len(parts)):
        raise ValueError('page count')
    text, spans, missing = bytearray(), [], []
    for page in range(1, count + 1):
        s = parts[page - 1].decode('utf8', 'replace') if page <= len(parts) else ''
        if not s.replace('\x00', '').strip():
            missing.append(page)
            continue
        start = len(text)
        text.extend(normalize('NFC', s.replace('\r\n', '\n').replace('\r', '\n')).encode())
        if not text.endswith(b'\n'):
            text.extend(b'\n')
        spans.append([page, start, len(text)])
    return bytes(text), spans, missing


def population(frozen, measured, limit):
    expected = {i: (path, h) for i, path, h in frozen}
    if len(expected) != len(frozen):
        raise ValueError('repeat id')
    eligible, reasons = [], {}
    for row in measured:
        i = row['id']
        if expected.pop(i, None) != (row['path'], row['source_sha256']):
            raise ValueError(('binding', i))
        size = row.get('bytes')
        if type(size) is not int or size < 0:
            raise ValueError(('size', i))
        if size > limit:
            reasons[i] = 'too_large'
            continue
        n, k = row.get('pages'), row.get('text_bytes')
        if type(n) is not int or n < 1 or type(k) is not int or k < 0:
            raise ValueError(('measurement', i))
        if k:
            eligible.append(i)
        else:
            reasons[i] = 'no_text_layer'
    if expected:
        raise ValueError(('missing', sorted(expected)))
    return sorted(eligible), reasons
