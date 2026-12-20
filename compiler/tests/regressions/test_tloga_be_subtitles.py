"""Printed Flemish preamble subtitles have independent boundaries."""
import hashlib
import os
from pathlib import Path
import re

import pytest


@pytest.fixture(scope='module')
def at():
    sample = os.getenv('P9_BE_EF16035')
    if not sample:
        pytest.skip('set P9_BE_EF16035 to be/trees or be/rerun/trees')
    root = Path(sample).absolute() / 'blobs'
    for d in [*reversed(root.parents), root]:
        if d.name == '..' or d.is_symlink() or (d / 'SEALED.md').exists():
            pytest.skip('requires direct unsealed trees')
    adapter = pytest.importorskip('compiler.frontends.multilang.adapter')
    keys = pytest.importorskip('glcv.keys')

    def read(digest, path, start, visible, *, owners=False, rows=False):
        blob = root / digest
        assert not blob.is_symlink()
        raw = blob.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        text = adapter.as_text(raw)[start:].decode().splitlines()[0]
        assert re.sub('<[^>]*>', '', text).startswith(visible)
        out = {}
        adapter.emit(out, 'BE', path, raw, keys, 'test', path.rsplit('/', 1)[0])
        if rows:
            return out['node']
        if owners:
            return [n for n in out['node'] if n['kind'] == 'provision'
                    and any(a < start < b for _, a, b, *_ in n['segments'])]
        node, = [n for n in out['node'] if n['kind'] == 'provision' and n['segments'][0][1] == start]
        return node
    return read


@pytest.mark.parametrize('start,visible', [(293, 'Rechtsgronden'), (595, 'Vormvereiste')])
def test_preamble(at, start, visible):
    rows = at('0c29671794b8d1aa1f7f6f5363f3257ed5397218c94cdacd82c6d084fb510dc1',
              'arrete/autorite-flamande/2020/2020020531/text.md', start, visible, rows=True)
    assert any(n['kind'] == 'heading' and any(a == start and b <= start + len(visible) + 3
               for _, a, b, *_ in n['segments']) for n in rows)
