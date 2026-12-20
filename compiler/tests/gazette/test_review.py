"""A new key or a changed span alone does not establish a repair."""
import pytest
from compiler.tests.gazette.review import confirm, notices


def review(s, segments, flag, marker):
    data = s.encode()
    owners = [(a, b, k, r, 'ok') for a, b, k, r in segments]
    confirm(data, owners, flag, data.index(marker.encode()))


def test_not_merely_a_cut_at_the_separator():
    s = 'Fin.\n---\nFait le 22 août.\n(1) Note'
    a = len(s.partition('(1)')[0].encode())
    owners = [(0, 4, 'provision', None), (5, 8, 'furniture', None), (9, a-1, 'signature', None),
              (a, len(s.encode()), 'note', 'publication_note')]
    review(s, owners, 'FR signature', '---')
    review(s, owners, 'FR footnote', '(1)')
    for bad in [owners[:2], owners + owners[:2], owners[:2]+[(9, a-1, 'provision', None)]]:
        with pytest.raises(ValueError):
            review(s, bad, 'FR signature', '---')
    with pytest.raises(ValueError):
        review(s, owners[:-1]+[(9, len(s.encode()), 'signature', None)], 'FR footnote', '(1)')


def test_heading_vs_terminal_article():
    s = '## Article\n\nTITRE III'
    review(s, [(0, len(s), 'heading', None)], 'FR heading', '##')
    with pytest.raises(ValueError):
        review(s, [(0, len(s), 'provision', None)], 'FR heading', '##')
    review('## Article', [(0, 10, 'provision', None)], 'FR heading', '##')


def test_align_by_issue_not_order():
    item = 'Bekanntmachung\nüber den Geltungsbereich des Übereinkommens Nr. '
    a = ('# ' + item.replace('\n', ' ') + '2\n').encode()
    x = (item+'1\nVom 1. Mai 1999\n').encode()
    y = (item+'2\nVom 2. Mai 1999\n').encode()
    for before, after in [(x, b''), (b'', x)]:
        data = a+before+y+after
        i, j = len(a+before), len(a+before+y)
        others = [(len(a), i, 'note', 'adjacent_notice', 'parse_partial'),
                  (j, len(data), 'note', 'adjacent_notice', 'parse_partial')]
        assert notices(data, others + [(i, j, 'provision', None, 'parse_partial')]) == (1, 1)
        with pytest.raises(ValueError):
            notices(data, [(len(a), len(data), 'provision', None, 'ok')])
