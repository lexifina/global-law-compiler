"""Independent single-file checks for a unit TAB file digest draw.

Apply to unique rows from each persisted run, not an export of suggested
keys. `held` is keyed by input id, computed directly from unit roots and
raw file bytes. Compare samples, tree sets, key links and replay separately.
"""
from hashlib import sha256
from unicodedata import normalize


def readable(raw, tax):
    """Exclusion reason. Pass None only for a verified missing holding."""
    if raw is None:
        return 'not held'
    if sha256(raw).hexdigest() in tax:
        return 'tax profile'
    try:
        raw.decode('utf-8')
    except UnicodeDecodeError:
        return 'not utf-8'
    return None


def bind_errors(row, tree, acq, rend, tx, root, held, blob, recipe, rendition_key):
    errors = []
    h, path, item = row['source_sha256'], row['path'], row['id']
    if row['unit'] + '\t' + row['file'] != item or row['tree_id'] != tree['tree_id']:
        errors.append('sample')
    if held.get(item) != (path, h):
        errors.append('held')
    if not (acq.get('acquisition_id') == tree['acquisition'] and acq.get('source_sha256') == h
            and acq.get('path') == row['file'] and acq.get('holding') == row['unit']
            and acq.get('retrieved_from') == 'file:' + path):
        errors.append('acquisition')
    raw = blob(h)
    if raw is None or sha256(raw).hexdigest() != h:
        return errors + ['raw']
    try:
        text = normalize('NFC', raw.decode().replace('\r\n', '\n').replace('\r', '\n')).encode()
    except UnicodeDecodeError:
        return errors + ['utf8']
    t = sha256(text).hexdigest()
    if blob(t) != text:
        errors.append('normalized')
    if not (tx.get('text_sha256') == t and tx.get('source_sha256') == h
            and tx.get('method') == 'as_received' and tx.get('extractor') == recipe):
        errors.append('text')
    rid = rendition_key('current', 'marked_text', [(t, recipe)])
    if not (tree.get('rendition') == rend.get('rendition_id') == rid
            and rend.get('text') == t and rend.get('expression') == 'current'
            and tree['work'] == rend.get('work')):
        errors.append('rendition')
    if not (tree['root_key'] == root.get('node_key') and root.get('segments') == [[t, 0, len(text), None]]):
        errors.append('root')
    return errors
