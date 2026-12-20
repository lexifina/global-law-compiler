"""Standalone running matter should not be inside an operative provision."""
import pytest

pytest.importorskip('pyarrow')
from compiler.frontends.landprov import adapter


@pytest.mark.parametrize('unit,file,prefix,marker,suffix', [
    pytest.param('jp-example', 'c057RG00000123.md', '第1条 目的\n第２条 定義\n本文\n', '次へ', '\n',
                 marks=pytest.mark.xfail(reason='FLAG-10357', raises=AssertionError)),
    pytest.param('us-spokane', 'a.md', 'Section 1. Purpose\nText.\nSection 2. Rules\nText.\n',
                 '176 \n\n\nMUNICIPAL  CODE  CITY  OF  SPOKANE ', '\ncontinued.\nSection 3. Effect\nText.',
                 marks=pytest.mark.xfail(reason='FLAG-10358', raises=AssertionError)),
    ('jp-example', 'c057RG00000123.md', '第1条 目的\n第２条 定義\n本文を', '次へ', '進める。\n'),
    ('us-spokane', 'a.md', 'Section 1. Purpose\nText.\nSection 2. Rules\nSee page ',
     '176 MUNICIPAL CODE CITY OF SPOKANE', ' for details.\nSection 3. Effect\nText.'),
])
def test_running_matter(unit, file, prefix, marker, suffix):
    source = (prefix + marker + suffix).encode()
    rows = adapter.build_act({'unit': 'l:' + unit}, {'act_id': 'a', 'corpus_path': 'a'}, {file: source})
    spans = [(a, b) for n in rows['node'] if n['kind'] == 'provision' for _, a, b, *_ in n['segments']]
    assert len(spans) >= 2
    assert any(a <= len(prefix.encode()) < b for a, b in spans) == (not prefix.endswith('\n'))


@pytest.mark.parametrize('prefix,marker,suffix,covered', [
    pytest.param('call-', '104 STAT. 1089', 'ing', False,
                 marks=pytest.mark.xfail(reason='FLAG-10358', raises=AssertionError)),
    pytest.param('ment, ', '74 STAT. 919', 'installations', False,
                 marks=pytest.mark.xfail(reason='FLAG-10358', raises=AssertionError)),
    ('see ', '74 STAT. 919', ' for details', True),
    ('see ', '74 Stat. 919', ' for details', True),
])
def test_statutes_folio(prefix, marker, suffix, covered):
    start = 'Section 1. Purpose\nText.\nSection 2. Rules\n' + prefix
    source = (start + marker + suffix + '.\nSection 3. Effect\nText.').encode()
    act = 'statutes-at-large/vol-%03d/pl-1-a' % int(marker.split()[0])
    rows = adapter.build_act({'unit': '2:us-sal-split'}, {'act_id': act, 'corpus_path': act},
                             {act + '.md': source})
    spans = [(a, b) for n in rows['node'] if n['kind'] == 'provision' for _, a, b, *_ in n['segments']]
    assert len(spans) >= 2
    lo = len(start.encode())
    hi = lo + len(marker.encode())
    assert any(a <= lo - 1 < b for a, b in spans)
    assert any(a <= hi < b for a, b in spans)
    assert any(a < hi and b > lo for a, b in spans) == covered
