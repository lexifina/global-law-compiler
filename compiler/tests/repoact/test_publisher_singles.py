"""Explicit section 1 under a publisher's synopsis, not freestanding text."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('tail', ['', '\n---\nبيروت في1/2/2020\nرئيس المجلس', '\n---\n7/6/2007'])
def test_single_after_recitals(tail):
    body = '## مادة 1\n\nقرار المجلس: يعمل بهذا القرار.'
    rows, _ = _nodes('# قرار\n\nالمستندات:\n\nتقرر ما يلي:\n\n' + body + tail, 'n:lb', lang='ar')
    assert [(n['label_raw'], t) for n, t in rows if n['kind'] == 'provision'] == [('مادة 1', body)]
    if tail:
        assert rows[-1][0]['kind'] == 'furniture' and rows[-1][1] == tail.strip()


_KAR = ('# 1 KAR 001:001. Terms.\n\nActual Regulation Body\n\n## RELATES TO:\nKRS 1.\n'
        '## NECESSITY, FUNCTION, AND CONFORMITY:\nAuthority.\n\n')


@pytest.mark.parametrize('history', ['', 'HISTORY:\n(1 Ky.R. 1; eff. 1-1-2000.)\n'])
@pytest.mark.parametrize('extra', ['', '\nRegulatory Impact Analysis\nCosts.'])
def test_kar_first_and_only(history, extra):
    body = '## Section 1.\n\nDefinitions.\n\n## (1)\n\nThe following terms apply.'
    tail = 'History\n' + history + 'Addendum\nForms (Trailing Info)' + extra
    rows, _ = _nodes(_KAR + body + '\n\n' + tail, 's:us-ky', lang='en')
    assert [(n['label_raw'], t) for n, t in rows if n['kind'] == 'provision'] == [('Section 1.', body)]
    assert [t.splitlines()[0] for n, t in rows if n['kind'] == 'note'][-2:] == ['History', 'Addendum']


def test_quoted_history_not_a_record():
    rows, _ = _nodes(_KAR + '## Section 1.\nTerm.\nHistory\nDetails.', 's:us-ky', lang='en')
    assert rows[-1][1].endswith('Term.\nHistory\nDetails.')
