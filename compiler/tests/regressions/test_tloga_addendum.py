"""File order must include prose before the first numbered addendum article."""
import pytest


@pytest.mark.parametrize('lang,body,annex,pre,art', [
    ('ko', '## 제1조(목적)', '## 부칙(조례제2406호,2026.6.29.)',
     '이 조례는 다음과 같이 시행한다.', '## 제1조(시행일)'),
    ('ja', '第1条　目的', '附　則', 'この条例は次のとおり施行する。', '第1条　施行期日'),
])
@pytest.mark.parametrize('intro', [
    pytest.param(True, marks=pytest.mark.xfail(raises=AssertionError, reason='FLAG-10310')),
    False,
])
def test_addendum_order(lang, body, annex, pre, art, intro):
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.landact.adapter')
    keys = pytest.importorskip('glcv.keys')
    rec = dict(unit='l:test', act='act/1', path='act/1.md', work='w:l:test/act/1',
               expression='current', holding='l:test', retrieved_from='file:/fixture/test.md',
               release='fixture', line_shim=lang)
    opening = [annex, pre] if intro else [annex]
    second = art.replace('1', '2')
    lines = [body, 'A.', *opening, art, 'B.', second, 'C.']
    data = ('\n\n'.join(lines) + '\n').encode()
    out = {}
    adapter.emit(out, rec, data, keys, 'test')
    nodes = out['node']
    parent, = [n for n in nodes if n['kind'] == 'annex']
    children = sorted((n for n in nodes if n.get('parent_key') == parent['node_key']),
                      key=lambda n: n['ord'])
    starts = [n['segments'][0][1] for n in children]
    offset = data.index(annex.encode())
    assert starts == [data.index(i.encode(), offset) for i in [*opening, art, second]]
