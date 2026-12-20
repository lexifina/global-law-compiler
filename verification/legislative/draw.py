"""B1.7 verifier readings. These are source anchors, not semantic judgements.

Inspect all segments of each selected node. Supply fresh extraction from held
bytes for non-plain streams. Review the heading, boundaries and structural
address at each anchor separately; a digest alone is not that review.
"""
import random
import re
from pathlib import Path
from hashlib import sha256


def sha(data):
    return sha256(data).hexdigest()


def choose(keys, seed):
    items = sorted(keys)
    if not all(t and n for t, n in items) or len(set(items)) != len(items):
        raise ValueError('invalid candidate set')
    return random.Random(seed).sample(items, 30)


def guard(root, p):
    """Absolute, local, immutable holding paths. Check before listing or opening."""
    root, p = Path(root), Path(p)
    if (not root.is_absolute() or not p.is_relative_to(root) or '..' in p.parts or
            'coe-ecthr' in p.parts or 'SEALED.md' in p.parts):
        raise ValueError('out of scope')
    for d in (*reversed(p.parents), p):
        if d.is_symlink():
            raise ValueError('link')
        marker = d / 'SEALED.md'
        if d.is_dir() and (marker.is_symlink() or marker.exists()):
            raise ValueError('sealed')
    if not p.is_file() and not p.is_dir():
        raise ValueError('not held')
    return p


def _matches(path, suffix):
    addr = Path(suffix)
    return (bool(addr.parts) and '..' not in addr.parts and
            Path(path).parts[-len(addr.parts):] == addr.parts)


def anchor(*, held, held_path, original, aq, txt, registered, independent,
           start, end, heading, file=None):
    """Bind one UTF-8 byte span to a fresh reading, retaining no source text."""
    if not _matches(held_path, aq['path']) or file and not _matches(held_path, file):
        raise ValueError('wrong file')
    src = sha(held)
    if (src != aq['source_sha256'] or src != txt['source_sha256'] or
            txt['acquisition'] != aq['acquisition_id'] or not txt['acquisition'] or
            held != original or independent != registered or
            sha(independent) != txt['text_sha256'] or
            (txt['method'] == 'as_received' and held != independent)):
        raise ValueError('wrong binding or reading')
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= len(independent):
        raise ValueError('bad interval')
    body = independent[start:end]
    lines = body.decode('utf-8').strip().split('\n')
    if not lines[0]:
        raise ValueError('empty')
    lead = lines[0].rstrip()
    if heading is not None:
        title = re.sub(r'^#{1,6}\s+', '', lead)
        want = ' '.join(heading.split())
        if not want or not ' '.join(title.split()).startswith(want):
            raise ValueError('heading not at anchor')
    return dict(source=src, path=sha(str(held_path).encode()), stream=txt['text_sha256'],
                start=start, end=end, span=sha(body), lead=sha(lead.encode()),
                first_line=1 + independent.count(b'\n', 0, start),
                last_line=1 + independent.count(b'\n', 0, end - 1))
