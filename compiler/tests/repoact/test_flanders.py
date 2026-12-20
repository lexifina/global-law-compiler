"""The regional register distinguishes rubric, dispositive text and appendix with explicit markup."""
import pytest

from .test_shared_boundaries import _nodes


def _read(text):
    rows, _ = _nodes('# Besluit\n\n' + text, lang='nl')
    return rows[1:]


def _of(rows, kind):
    return [s for n, s in rows if n['kind'] == kind]


@pytest.mark.parametrize('word', ['BIJLAGE', 'Bijlage', 'BIJLAGE 1'])
def test_linked_appendices(word):
    rows = _read('### Aanhef\nGrondslag\n### ART. 1.\n...\n### ART. 2.\nOvergang.\n'
                 f'### {word}\n...\n### BIJLAGE 2\nTabel')
    assert _of(rows, 'annex') == [f'### {word}\n...', '### BIJLAGE 2\nTabel']
    assert _of(rows, 'provision')[-1].endswith('Overgang.')


def test_unique():
    rows = _read('### Aanhef\nBesluit :\n### Enig artikel\nA.\n### BIJLAGE\nB.')
    assert _of(rows, 'preamble') == ['### Aanhef\nBesluit :']
    assert _of(rows, 'provision') == ['### Enig artikel\nA.']
    assert [n['label_raw'] for n, _ in rows if n['kind'] == 'provision'] == ['Enig artikel']


@pytest.mark.parametrize('rubric', ['Hoofdstuk 1. Definities', 'HOOFDSTUK I BEGRIPPEN',
                                    'HOOFDSTUK 1/1. Bereik', 'Kredieten lopend jaar'])
def test_short_and_long_rubrics(rubric):
    rows = _read(f'## TITEL I\n\n## {rubric}\n### ART 1.\nA\n## TITEL II\n'
                 '## [Afdeling 1.]\n### ART 3.\nB')
    assert _of(rows, 'heading') == ['## TITEL I', '## ' + rubric, '## TITEL II', '## [Afdeling 1.]']
    assert _of(rows, 'provision') == ['### ART 1.\nA', '### ART 3.\nB']
    assert rows[0][0]['parent_key'] != rows[1][0]['parent_key'] == rows[2][0]['parent_key']


def test_empty_chapter():
    rows = _read('### ART 1.\nA\n## Hoofdstuk 2. A\n## Hoofdstuk 3. B\n### ART 4.\nB')
    assert _of(rows, 'heading') == ['## Hoofdstuk 2. A', '## Hoofdstuk 3. B']
    assert rows[1][0]['parent_key'] != rows[2][0]['parent_key'] == rows[3][0]['parent_key']


def test_annex_with_number_reset():
    rows = _read('### ART. 1.\n...\n## Bijlage: Reglement\n### Aanhef\n...\n## TITEL I\n'
                 '### ART. 1.\n...\n### ART. 1/1.\n...\n### ART II.2.\n...')
    assert _of(rows, 'annex') == ['## Bijlage: Reglement']
    articles = [n for n, _ in rows if n['kind'] == 'provision']
    assert [n['label_raw'] for n in articles] == ['ART. 1.', 'ART. 1.', 'ART. 1/1.', 'ART II.2.']
    assert articles[0]['ext']['path'] != articles[1]['ext']['path']
    assert not any('identity_pending' in n['ext'] for n in articles)


@pytest.mark.parametrize('gap', ['', '<br>\n'])
def test_amending_block_is_not_a_sequence_of_live_articles(gap):
    rows = _read(f'### ART 2.\nWordt ingevoegd, dat luidt als volgt:<br>\n{gap}'
                 '“HOOFDSTUK I/1. A<br>\n<br>\nAfdeling 1. B<br>\nArt. 1/1. C<br>\n'
                 'Afdeling 2. D<br>\nArt. 1/2. E.”\n### ART 3.\nF.')
    assert len(_of(rows, 'provision')) == 2
    assert _of(rows, 'provision')[0].endswith(('volgt:<br>\n' + gap).rstrip())
    assert len(_of(rows, 'heading')) == 3
    assert _of(rows, 'paragraph') == ['Art. 1/1. C<br>', 'Art. 1/2. E.”']


def test_unmarked_reference_kept():
    rows = _read('### ART 1.\nAfdeling 1. van het decreet wordt opgeheven.\n### ART 2.\nB.')
    assert 'Afdeling 1.' in _of(rows, 'provision')[0]
