"""Operational continuity at corrected ancestor labels, not a same-pin gate."""
import gzip
import hashlib
import json
import os
from pathlib import Path

import pytest


def read(path, compressed=False):
    for part in (*reversed(path.parents), path):
        assert not part.is_symlink() and not (part / 'SEALED.md').exists()
    with (gzip.open(path) if compressed else path.open()) as f:
        yield from map(json.loads, f)


def witness(path, start, end, text):
    for n in read(path / 'tables/node.jsonl'):
        if n['kind'] != 'paragraph' or n['segments'][0][:3] != [text, start, end]:
            continue
        t = next(r for r in read(path / 'tables/tree.jsonl') if r['tree_id'] == n['tree_id'])
        r = next(v for v in read(path / 'tables/rendition.jsonl') if v['rendition_id'] == t['rendition'])
        assert r['text'] == text
        a = next(r for r in read(path.with_suffix('.map')) if r['tree_id'] == n['tree_id'])
        for h in [text, a['source_sha256']]:
            assert len(h) == 64 and all(c in '0123456789abcdef' for c in h)
            b = path / 'blobs' / h
            assert not b.is_symlink() and not b.parent.is_symlink()
            assert not (b.parent / 'SEALED.md').exists()
            assert hashlib.sha256(b.read_bytes()).hexdigest() == h
        return (a['source_sha256'], t['work'], r['expression'], n['content_key']), n
    pytest.fail('missing pinned paragraph')


@pytest.mark.parametrize('shard,start,end,text', [
    ('s09', 644068, 644241, '5485034de676d6d8fc0feb0765fb100419a41604d32781f5313f105e1da3d6aa'),
    ('s26', 196, 496, '37df1ae503ef832429e473439e94f075bd176b708a84ebb069cfd792556dac63'),
])
def test_corrected_part(shard, start, end, text):
    if not os.getenv('TLOGA_FMX_ROOT'):
        pytest.skip('needs both stored generations')
    root = Path(os.environ['TLOGA_FMX_ROOT']).absolute()
    for folder, pin in [("pass7", "2cc190f8"), ("pass8", "8cf8f69b")]:
        manifest = root / folder / shard / "manifest.json"
        for part in (*reversed(manifest.parents), manifest):
            assert not part.is_symlink() and not (part / "SEALED.md").exists()
        assert json.loads(manifest.read_text())["commit"].startswith(pin)
    old, a = witness(root / 'pass7' / shard, start, end, text)
    new, b = witness(root / 'pass8' / shard, start, end, text)
    assert new == old
    if b['provision_key'] != a['provision_key']:
        evidence = root / 'full8' / f'migration-{shard}.jsonl.gz'
        source, work, expression, content = old
        matches = [r for r in read(evidence, compressed=True)
                   if r['old_commit'] == '2cc190f8a260d3fd82f231bf6dc65206dcf96fa5'
                   and r['new_commit'] == '8cf8f69b126ca35bc1f79057c61a43a1d8d9c138'
                   and r.get('old_p') == a['provision_key']
                   and r['expression'] == expression and r['work'] == work
                   and r['source_sha256'] == source and r['text_sha256'] == text]
        entry, = matches
        assert entry['new_p'] == b['provision_key']
        assert entry['segments'] == a['segments'] == b['segments']
        assert entry['content_key'] == content
        assert entry['kind'] == a['kind'] == b['kind']
