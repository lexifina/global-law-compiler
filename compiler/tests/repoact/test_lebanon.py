"""A second article series, and conflicting duplicated budget text."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('suffix', ['اصدار', 'إصدار'])
def test_distinct_issue_series(suffix):
    text = f'# قانون\n\n## مادة 1\n\nصدر.\n\n## مادة 1 {suffix}\n\nقرار المجلس.\n\n## مادة 2\n\nيعمل.'
    rows, _ = _nodes(text, 'n:lb', lang='ar')
    parts = [n for n, s in rows if n['kind'] == 'provision']
    assert [n['label_raw'] for n in parts] == ['مادة 1', 'مادة 1 ' + suffix, 'مادة 2']
    assert parts[0]['ext']['path'] != parts[1]['ext']['path']


@pytest.mark.parametrize('nested,same,conflict', [(1, True, True), (2, True, False), (1, False, False)])
def test_source_and_destination_accounts(nested, same, conflict):
    budget = 'ينقل في الجزء الأول من موازنة عام 1998، الاعتماد.\nالباب 27 - وزارة\nالفصل 2 - الوظيفة'
    body = budget if same else 'تطبق أحكام المادة.'
    text = f'# قانون\n\n## مادة 1\n\n{budget}\n\n## مادة 2\n\nمادة {nested}: {body}'
    rows, _ = _nodes(text, 'n:lb', lang='ar')
    assert any(n['kind'] == 'provision' and budget in s for n, s in rows)
    assert rows[-1][0]['kind'] == ('unparsed' if conflict else 'provision')
    if conflict:
        assert rows[-1][0]['ext']['reason'] == 'repeated_article_text'
        assert rows[-1][1].strip().startswith('## مادة 2')
