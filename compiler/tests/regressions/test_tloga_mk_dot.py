"""A dot after a Macedonian article keyword between consecutive siblings."""
import pytest

b1 = pytest.importorskip('compiler.frontends.scripts.b1')


@pytest.mark.parametrize('middle', ['Член 27', 'Член27',
    pytest.param('Член.27', marks=pytest.mark.xfail(reason='FLAG-10356', raises=AssertionError)),
    pytest.param('Член. 27', marks=pytest.mark.xfail(reason='FLAG-10356', raises=AssertionError)),
    'Според Член.27'])
def test_dot(middle):
    prefix = '# ЗАКОН\n\nЧлен 26\nТекст.\n\n'
    raw = (prefix + middle + '\nТекст.\n\nЧлен 28\nТекст.\n').encode()
    rec = dict(gid='mk-Cyrl/1', unit='l:mk-gevgelija', act=1, file='x.md')
    out = {'tree': []}
    marks = b1.read_marks(rec['gid'], raw, rec['unit'], rec['file'])
    b1.nodes(out, 't:' + 'a'*64, raw, b1.sha(raw), marks, rec, 'w:x')
    starts = [n['segments'][0][1] for n in out['node'] if n['kind'] == 'provision']
    assert starts == [raw.index('Член 26'.encode()),
                      *([len(prefix.encode())] if middle.startswith('Член') else []),
                      raw.index('Член 28'.encode())]
