"""Czech municipal statute: topics for paired articles in the printed contents."""
import pytest

from .test_repoact import all_pass, bundle, rec


def _topics(before, after, variant='Hospodářský rozvoj', second=5):
    body = ('OBSAH STRANA\n\nČl. 1 Název ………… 1\n\nČl. 4-5 ' + variant + ' ………… 8\n\nČÁST I. PŮSOBNOST\n\n'
            + ''.join(f'ČLÁNEK {n} - NÁZEV\n\nOdstavec číslo {n}.\n\n' for n in (1, 2))
            + 'ČLÁNEK 3 - ÚČEL\n\nDalší ustanovení. 65)' + before + 'HOSPODÁŘSKÝ ROZVOJ' + after
            + 'ČLÁNEK 4' + (' ' if after == ' ' else '') + '- PŮSOBNOST MĚSTA\n\nMěsto.\n\n'
            + f'ČLÁNEK {second} - PŮSOBNOST ČÁSTÍ\n\nČásti.\n\nČLÁNEK 7 - ZÁVĚR\n\nKonec.\n').encode()
    b, _ = bundle([(rec('topics'), body)])
    all_pass(b)
    return [(n, body[s:e].decode()) for n in b.rows('node') for _, s, e, _ in n['segments']]


@pytest.mark.parametrize('before,after,variant', [
    ('\n\n', '\n\n', 'Hospodářský rozvoj'),   # separate paragraph
    (' ', '\n\n', 'Hospodářský rozvoj'),       # inline after a footnote
    ('\n\n', ' ', 'Hospodářský rozvoj'),       # shares its line with the article mark
    (' ', '\n\n', 'Hospodářská rozvoj'),       # one letter differs; use the body spelling
])
def test_paired_heading(before, after, variant):
    rows = _topics(before, after, variant)
    topic, = [n for n, t in rows if n['kind'] == 'heading' and t == 'HOSPODÁŘSKÝ ROZVOJ']
    assert [t.split('- ')[0].strip() for n, t in rows if n['kind'] == 'provision'
            and n['parent_key'] == topic['parent_key']] == ['ČLÁNEK 4', 'ČLÁNEK 5']
    assert any(n['kind'] == 'provision' and t.endswith('65)') for n, t in rows)


@pytest.mark.parametrize('variant,second', [('Územní rozvoj', 5), ('Hospodářský rozvoj', 6)])
def test_no_backing_pair(variant, second):
    rows = _topics(' ', '\n\n', variant, second)
    assert not any(n['kind'] == 'heading' and t == 'HOSPODÁŘSKÝ ROZVOJ' for n, t in rows)
