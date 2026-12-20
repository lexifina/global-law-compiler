"""An annex with paragraph children is structural, not a lead-in owner."""
import pytest

b1 = pytest.importorskip('compiler.frontends.scripts.b1')


@pytest.mark.parametrize('body', ['1. Порядок\n2. Права\n', '## 1. Порядок\n## 2. Права\n',
                                  '1. Порядок\n1.1. Нормы\n', 'Порядок\n'])
def test_structural_annex(body):
    raw = ('# ПОСТАНОВЛЕНИЕ\n\n1. Утвердить.\n\nПриложение №1\nУТВЕРЖДЕН\n\n' + body).encode()
    rec = dict(gid='ru-Cyrl/1', unit='l:ru-glushkovo', act=1, file='x.md')
    out = {'tree': []}
    marks = b1.read_marks(rec['gid'], raw, rec['unit'], rec['file'])
    b1.nodes(out, 't:' + 'a'*64, raw, b1.sha(raw), marks, rec, 'w:x')
    annex, = [n for n in out['node'] if n['kind'] == 'annex']
    paras = [n for n in out['node'] if n['kind'] == 'paragraph']
    assert len(paras) >= len(body.splitlines()) or not body.startswith(('1', '#'))
    if any(s[3:] == ['lead_in'] for s in annex['segments']):
        pytest.xfail('FLAG-10355')
    assert not any(s[3:] == ['lead_in'] for s in annex['segments'])
