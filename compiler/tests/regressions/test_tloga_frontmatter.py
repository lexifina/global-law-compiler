"""FLAG-10329: a repository envelope does not belong to the printed heading or law."""
import hashlib

import pytest


@pytest.mark.parametrize('gid,unit,body', [
    ('fa-Arab/1', '2:af', 'مقرره\nمتن'),
    ('hy-Armn/1', '2:am', 'ՈՐՈՇՈՒՄ\n1. Սահմանել։\n2. Սույն որոշումն է։'),
])
@pytest.mark.parametrize('framed', [False, pytest.param(True, marks=pytest.mark.xfail(
    reason='FLAG-10329 envelope mixed with legal nodes', strict=False))])
def test_not_legal_frontmatter(gid, unit, body, framed):
    from compiler.frontends.scripts import b1

    header = (b'---\nlevel: "national-secondary"\njurisdiction: "' +
              unit[2:].encode() + b'"\nnumber: "44"\nyear: 2024\n---\n') if framed else b''
    data = header + body.encode()
    out = {'tree': []}
    b1.nodes(out, 't:' + '1' * 64, data, hashlib.sha256(data).hexdigest(),
             b1.read_marks(gid, data, unit, 'a.md'),
             dict(unit=unit, file='a.md', act='A', gid=gid), 'w:a')
    root, *children = out['node']
    assert root['segments'][0][1:3] == [0, len(data)]
    segments = [s for n in children if n['kind'] in ('provision', 'heading', 'paragraph')
                for s in n['segments']]
    assert segments and any(s[2] > len(header) for s in segments)
    assert all(s[1] >= len(header) for s in segments)
