"""BE b1-2c682a1 ownership checks. Set P9_EDGE_SAMPLE to be/trees."""
from collections import Counter
from hashlib import sha256
import os
from pathlib import Path
from types import SimpleNamespace

import pytest


def pending(number):
    return pytest.mark.xfail(reason=f'FLAG-{number}', raises=AssertionError)


@pytest.mark.parametrize('digest,lang,anchors', [
    pytest.param('37cb81d7d706', 'fr', [
        (9387, 'Art.6.', 'article'), (9582, 'Donné', 'external'),
        (9685, 'ANNEXE', 'external'), (10028, 'CHAPITRE', 'external')], marks=pending(10296)),
    pytest.param('1a185f62a882', 'fr', [(2036, 'Annexe Commission', 'external')],
                 marks=pending(10297)),
    pytest.param('1163a78b796f', 'fr', [
        (6480, 'Annexe 1re', 'annex'), (15076, 'Annexe 4', 'annex'),
        (129943, 'Bijlage 1', 'annex'), (138371, 'Bijlage 4', 'annex')], marks=pending(10298)),
    pytest.param('d94bb2b9b055', 'nl', [
        (3531, 'Hoofdstuk', 'nested'), (3572, 'Art. XIbis 3.', 'nested'),
        (10611, 'Art. XIbis 11.', 'nested'), (12322, 'Art. XIbis 13.', 'nested')],
                 marks=pending(10299)),
    pytest.param('6394d6fba3f5', 'nl', [
        (1868, 'Bijlage 1', 'annex'), (1894, 'Bijlage 2', 'annex')], marks=pending(10300)),
    pytest.param('eaba63c21139', 'fr', [
        (14225, 'Article 4 :', 'article'), (15253, 'Article 5 :', 'article')], marks=pending(10301)),
    pytest.param('27dc27e4ddb3', 'fr', [
        (32426, 'Art. 15.', 'article'), (33548, 'Art. 16.', 'article')], marks=pending(10302)),
    ('cd633d675d3a', 'fr', [(142729, 'Art. 1N.', 'article'), (220368, 'Art. 2N.', 'article'),
                            (232715, 'Art. 3N.', 'article'), (263317, 'Art. 4N.', 'article')]),
])
def test_owner(digest, lang, anchors):
    if not os.getenv('P9_EDGE_SAMPLE'):
        pytest.skip('requires BE b1-2c682a1')
    root = Path(os.environ['P9_EDGE_SAMPLE']).absolute()/'blobs'
    for d in [*reversed(root.parents), root]:
        if d.is_symlink() or (d/'SEALED.md').exists():
            pytest.skip('not a direct unsealed shard')
    blob, = root.glob(digest+'*')
    if blob.is_symlink():
        pytest.fail('not a direct blob')
    data = blob.read_bytes()
    if sha256(data).hexdigest() != blob.name:
        pytest.fail('digest mismatch')
    from compiler.frontends.multilang.adapter import _be_text
    keys = SimpleNamespace(node_key=lambda tree, path: str(path))
    nodes = _be_text('t', 'root', blob.name, data, data.decode(), lang,
                     {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                     {'_seen': {}}, keys, Counter())
    bad = []
    for pos, token, mode in anchors:
        if not data.startswith(token.encode(), pos):
            pytest.fail('wrong source token')
        owners = [(n['kind'], x, y) for n in nodes if n['kind'] not in ('instrument', 'division')
                  for _, x, y, _ in n['segments'] if x <= pos < y]
        if len(owners) != 1:
            pytest.fail(f'{pos}: {owners}')
        kind, start, end = owners[0]
        if mode == 'article':
            ok = kind == 'provision' and start == pos
        elif mode == 'nested':
            ok = start == pos and any(n['node_key'] == child['parent_key']
                                      and n['kind'] != 'instrument'
                                      for child in nodes for n in nodes
                                      if any(x == pos for _, x, _, _ in child['segments']))
        elif mode == 'external':
            ok = kind == 'signature' if token == 'Donné' else kind in ('annex', 'heading')
        else:
            ok = kind in ('annex', 'heading') and data[start:pos].strip(b'# \r\n\t') == b''
        if not ok:
            bad.append((pos, kind, start, end))
    assert not bad, bad
