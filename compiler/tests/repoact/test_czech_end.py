"""Printed Czech schedules are not the last operative clause."""
import pytest
from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('unit,closing,label', [
    ('n:cz', 'Dáno v Brně dne 1. ledna 2001.\n\nZa vládu\n\nČeské republiky', '## Příloha'),
    ('n:cz', 'Ministr:\n\nX, v. r.', '## Příloha č. 1'),
    ('l:cz', '| X starosta | Y místostarosta |', 'Příloha'),
    ('l:cz', 'X v.r. Y v.r. první náměstek hejtmana hejtman', 'Příloha číslo 1 nařízení kraje'),
])
def test_offices_before_annex(unit, closing, label):
    text = '### Článek 1\n\nPlatí.\n\n' + closing + '\n\n' + label + '\n\nText.'
    rows, _ = _nodes(text, unit, lang='cs')
    assert [(n['kind'], s) for n, s in rows] == [('provision', '### Článek 1\n\nPlatí.'),
                                               ('furniture', closing), ('annex', label+'\n\nText.')]
    assert rows[2][0]['label_raw'] == label.removeprefix('## ').split(' nařízení')[0]


def test_all_marked_attachments():
    text = ('OPATŘENÍ\n\nPublikuje se:\n\nMinistr - předseda\n\nVýboru:\n\nX v. r.\n\nOpatřením se mění.\n\n'
            '## Příloha č. 1\n\nText.\n\n## Příloha č. 2\n\nText.')
    rows, _ = _nodes(text, 'n:cz', lang='cs')
    assert [n['kind'] for n, s in rows] == ['provision','furniture','note','annex','annex']
    assert [n['label_raw'] for n, s in rows[-2:]] == ['Příloha č. 1','Příloha č. 2']


def test_parts_with_covers_and_oddily():
    cover = ('**ČESKO-POLSKÉ STÁTNÍ HRANICE**\n\n[obrázek]\n\n**HRANIČNÍ DOKUMENTY**\n\n'
             '**Hraniční úsek I**\n\n## Díl ')
    text = ('SDĚLENÍ\n\nOznamuje se.\n\n' + cover + '1\n\nText.\n\n' + cover + '2\n\nText.\n\n'
            'Brno, 17. března 2011\n\n[obrázek]\n\n## Příloha 1\n\n## Oddíl I\n\nBody\n\n'
            '## Oddíl II\n\nEnd\n\nPoznámky:\n\nZde.')
    rows, _ = _nodes(text, 'n:cz', lang='cs')
    assert [n['kind'] for n,s in rows] == ['preamble','annex','annex','furniture','annex','annex','annex','note']
    assert rows[2][1] == cover + '2\n\nText.'
    assert [n['label_raw'] for n,s in rows[1:3]+rows[4:7]] == ['Díl 1','Díl 2','Příloha 1','Oddíl I','Oddíl II']


def test_citation_not_annex():
    text = '### Článek 1\n\nPlatí.\n\nPříloha Obecně závazné vyhlášky města se mění.\n\nPříloha číslo 1 se ruší.'
    rows, _ = _nodes(text, 'l:cz', lang='cs')
    assert not [n for n,s in rows if n['kind'] == 'annex']
