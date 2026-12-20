"""Division captions and article sequences across publisher formats."""
import pytest

from compiler.frontends.repo_prov import embedded as E


def parts(src, kind='provision', path='art:1'):
    a = src.encode()
    ps = E.split_file(a, 0, len(a), kind, {'path': [path]}) or []
    assert E._covers(a, 0, len(a), ps)
    return [(p['kind'], a[p['s']:p['e']].decode()) for p in ps]


@pytest.mark.parametrize('headings', [
    ['## CAPO II\n## DISPOSIZIONI FINALI', '### Sezione I\n### Ambito'],
    ['## PART IX\nBUSINESS RECORDS'],
    ['II. FEJEZET\nTárgy'],
    ['## Sección Primera\n### Alcance'],
    ['TITOLO I Osservatorio cantonale'],
    ['## BAB I\n## PENGERTIAN'],
    ['## HOOFDSTUK II\n## Omvang'],
])
def test_headings_keep_markers_and_captions(headings):
    src = 'Art. 1. Text.'
    assert parts('\n'.join([src] + headings)) == [('provision', src)] + [('heading', h) for h in headings]


@pytest.mark.parametrize('end', ['Fait le 1er mai.', 'Given under my hand this day.', 'Palácio dos Bandeirantes, 1 de maio.'])
def test_single_article_close(end):
    assert parts('Titre\nArticle unique. Texte.\n' + end, 'preamble', 'preamble')[-1] == ('signature', end)


def test_no_close_on_word_prefix_or_reference():
    src = 'Titre\nArticle unique. Texte.\nFait légal.'
    assert parts(src, 'preamble', 'preamble')[-1][0] == 'provision'


def test_mixed_article_suffixes():
    regs = ['Artículo 1º— Regla', 'Artículo 2: Regla', 'Artículo 3. Regla']
    got = parts('REGLAMENTO DE LA LEY\n' + '\n'.join(regs))
    assert [text for k, text in got if k == 'provision'] == regs


def test_standalone_single_file_without_sibling_chunks():
    from compiler.frontends.repo_prov import adapter, ids
    rec = dict(unit='t:xx', act='a', path='a.md', work='w:t:xx/a', expression='current', holding='t:xx',
               licence='test', retrieved_from='file:a.md')
    src = 'Ato Declaratório Interpretativo\nArt. 1º Valor\nArt. 2º Prazo\nArt. 3º Vigência'.encode()
    one = {}
    _, stats = adapter.emit(one, rec, src, ids, 'dev')
    assert (stats['whole_text'], stats['preamble'], stats['provisions']) == (False, 1, 3)
    ps = [p for p in one['node'] if p['kind'] == 'provision']
    assert [p['ext']['path'] for p in ps] == [['art:1'], ['art:2'], ['art:3']]
    assert [src[p['segments'][0][1]:p['segments'][0][2]] for p in ps] == src.splitlines()[1:]
