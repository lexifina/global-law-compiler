"""Issued exhibits and caption labels broken at layout boundaries."""
import pytest
from .test_shared_boundaries import _nodes


HU = ('# A Kormány 12/2007. (I. 31.) Korm. rendelete\n\n1. § A.\n2. § Ez a rendelet.\n'
      'X. Y. s. k.,\n')
AUTH = 'a 12/2007. (I. 31.) Korm. rendelethez'


@pytest.mark.parametrize('title,exhibits', [('miniszterelnök', ['1. melléklet', '2. melléklet']),
                                            ('gazdasági miniszter', ['Melléklet'])])
@pytest.mark.parametrize('extra', ['A Kormány tagjainak\nrendeletei',
                                   'A Központi Kárrendezési Iroda\nk ö z l e m é n y e\nSzöveg.'])
def test_authority_below_caption(title, exhibits, extra):
    body = HU + title + '\n\n' + ''.join(x + '\n' + AUTH + '\nTáblázat.\n' for x in exhibits) + extra
    rows, _ = _nodes(body, unit='2:hu-kozlony', lang='hu')
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'annex'] == exhibits
    assert [t for n, t in rows if n['kind'] == 'furniture'] == ['X. Y. s. k.,\n' + title]
    assert rows[-1][0]['kind'] == 'unparsed' and rows[-1][1] == extra


@pytest.mark.parametrize('grant', [AUTH.replace('12/', '112/'), AUTH.replace('12/', '2/'),
                                    AUTH.replace('rendelethez', 'rendeletben')])
def test_other_instrument_not_bound_to_grant(grant):
    body = HU + 'miniszterelnök\n\nMelléklet\n' + grant + '\nSzöveg.'
    rows, _ = _nodes(body, unit='2:hu-kozlony', lang='hu')
    # A generic terminal boundary may still separate the exhibit.
    assert not any(n.get('label_raw') for n, t in rows if n['kind'] == 'annex')


@pytest.mark.parametrize('unit', ['s:br-mt', 'l:br-sao-paulo'])
def test_amending_letter_kept_in_display_number(unit):
    body = '\n\n'.join('## Art. ' + x + '\n\nArt. ' + x + ' Texto.' for x in ('10', '10-A', '11'))
    rows, _ = _nodes(body, unit=unit, lang='pt')
    assert [n.get('label_raw') for n, t in rows] == ['Art. 10', 'Art. 10-A', 'Art. 11']
    assert len({tuple(n['ext']['path']) for n, t in rows}) == 3


def test_intervening_dash_is_not_an_identifier():
    body = '## Art. 2 - A matéria\n\nArt. 2 - A matéria.\n\n## Art. 3\n\nArt. 3 Texto.'
    rows, _ = _nodes(body, unit='s:br-mt', lang='pt')
    assert [n.get('label_raw') for n, t in rows] == ['Art. 2', 'Art. 3']


MD = '# Chapter 01. RULES\n\n## Regulation .01. Scope.\n\nBody.\n\n## Regulation .02. Definitions.\n\nA. Text.'


def test_chapter_regulations_dot_numbers():
    rows, _ = _nodes(MD, unit='l:us-md-local', lang='en')
    provisions = [(n.get('label_raw'), t) for n, t in rows if n['kind'] == 'provision']
    assert provisions == [('Regulation .01', '## Regulation .01. Scope.\n\nBody.'),
                          ('Regulation .02', '## Regulation .02. Definitions.\n\nA. Text.')]


@pytest.mark.parametrize('text', [MD.replace('.02.', '.01.'), MD.replace('Chapter', 'Appendix'),
                                  MD.replace('## ', '')])
def test_uncorroborated_dot_numbers(text):
    rows, _ = _nodes(text, unit='l:us-md-local', lang='en')
    assert not any((n.get('label_raw') or '').startswith('Regulation .') for n, _ in rows)
