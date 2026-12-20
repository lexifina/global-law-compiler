"""Printed designators, not a renumbering of repeated amendments."""
import pytest

from .test_adapter import bundle, rec, all_pass


def readings(body, unit, shim=None):
    raw = ('# Example\n\n' + body).encode()
    b, _ = bundle([(rec('labels', unit=unit, line_shim=shim), raw)])
    all_pass(b)
    out = []
    for node in b.rows('node'):
        if node['kind'] == 'provision':
            _, s, e, _ = node['segments'][0]
            label = node.get('label_raw')
            assert node['label_source'] == 'text' and label.encode() in raw[s:e]
            out.append((node['ext']['path'][0], label))
    return out


def test_ko_branch_with_index_reading():
    assert readings('## 제4조(목적)\n예시.\n## 제4조의2(목적)\n예시.\n## 제4조의 3\n예시.',
                    'l:kr-example', 'ko') == [('art:4', '제4조'), ('art:4-2', '제4조의2'),
                                              ('art:4-3', '제4조의 3')]


@pytest.mark.parametrize('shim', [None, 'pt_md'])
def test_inserted_articles(shim):
    assert readings('## Art. 24\nArt. 24. Texto.\n## Art. 24-A\nArt. 24-A. Norma.\n'
                    '## Art. 24-B\n\nArt. 24º-B. Objeto.\n## Art. 25\nArt. 25. Final.',
                    's:br-example', shim) == [('art:24', 'Art. 24'), ('art:24-A', 'Art. 24-A'),
                                              ('art:24-B', 'Art. 24-B'), ('art:25', 'Art. 25')]


def test_latin_suffix_spellings():
    suffixes = ['Bis', 'Ter', 'Quáter', 'Quinquies', 'Septies', 'Nonies']
    body = '\n'.join(f'ARTÍCULO 36 {word}. La norma define el objeto.' for word in suffixes)
    result = readings(body, '2:mx-example')
    for i, word in enumerate(suffixes):
        # Preserve already assigned paths, including nonies (not novies).
        assert result[i] == ('art:36' + word.lower().replace('á', 'a'), 'ARTÍCULO 36 ' + word + '.')


@pytest.mark.parametrize('prefix,ordinal', [('Art. ', '°'), ('Art.', '°'), ('Art. ', '.º'), ('Art. ', '.°')])
def test_echo_not_a_second_provision(prefix, ordinal):
    body = f'## {prefix}1\n{prefix}1{ordinal} - A norma entra em vigor.'
    assert readings(body, 'l:br-example') == [('art:1', prefix + '1')]


def test_different_branch_and_actual_repeat_are_not_echoes():
    body = ('## Art. 1\nArt. 1° - A norma entra em vigor.\n## Art. 1\n'
            'Art. 1° - A norma entra em vigor.\n## Art. 1-A\nArt. 1º-A. Texto.')
    assert readings(body, 'l:br-example') == [('art:1', 'Art. 1'), ('art:1', 'Art. 1'),
                                             ('art:1-A', 'Art. 1-A')]


def test_plain_repeat_with_intervening_text_is_not_an_echo():
    body = '## Art. 2\nTexto anterior.\nArt. 2° - Este decreto entra em vigor.'
    assert [p for p, _ in readings(body, 'l:br-example')] == ['art:2', 'art:2']


def test_dash_sentence_and_non_suffix_words():
    assert [p for p, _ in readings('## Art. 2 - A norma\nObjeto.\n## Art. 3 - O prazo\nTexto.',
                                    'l:br-example')] == ['art:2', 'art:3']
    assert [p for p, _ in readings('ARTÍCULO 5 Terminal. Dato.\nARTÍCULO 6 Bisiesto. Dato.',
                                    '2:mx-example')] == ['art:5', 'art:6']


def test_long_first_line_does_not_hide_an_insertion():
    body = '\n'.join('ARTÍCULO 36' + suffix + '. ' + 'La norma define el objeto. ' * 6
                     for suffix in ('', ' Ter', ' Quáter', ' Quinquies', ' Septies'))
    assert readings(body, '2:mx-example') == [('art:36', 'ARTÍCULO 36.'), ('art:36ter', 'ARTÍCULO 36 Ter.'),
                                             ('art:36quater', 'ARTÍCULO 36 Quáter.'),
                                             ('art:36quinquies', 'ARTÍCULO 36 Quinquies.'),
                                             ('art:36septies', 'ARTÍCULO 36 Septies.')]


def test_long_reference_does_not_open_a_provision():
    body = ('ARTÍCULO 36. El procedimiento señalado por el\nARTÍCULO 36 Quáter de la ley ' + 'se aplicará ' * 8
            + 'en este caso.\nARTÍCULO 37. Definiciones.')
    assert [p for p, _ in readings(body, '2:mx-example')] == ['art:36', 'art:37']


@pytest.mark.parametrize('ordinal', ['°', '.º', '.°'])
def test_echo_require_matching_suffix(ordinal):
    body = '## Art. 1-A\nArt. 1' + ordinal + '-A. Texto.'
    assert readings(body, 'l:br-example') == [('art:1-A', 'Art. 1-A')]
    body = '## Art. 1-A\nArt. 1' + ordinal + '-B. Texto.'
    assert readings(body, 'l:br-example') == [('art:1-A', 'Art. 1-A'), ('art:1-B', 'Art. 1' + ordinal + '-B')]


@pytest.mark.parametrize('shim', [None, 'pt_md'])
@pytest.mark.parametrize('ordinal', ['º', '°'])
def test_compact_printed_branch_after_repeated_versions(shim, ordinal):
    body = ('## Art. 1\nArt. 1º. Texto anterior.\n## Art. 1\nArt. 1º. Texto novo.\n'
            f'## Art. 1\n\nArt. 1{ordinal}A. Fica declarado.\n## Art. 2\nArt. 2º. Final.')
    assert readings(body, 'l:br-example', shim) == [
        ('art:1', 'Art. 1'), ('art:1', 'Art. 1'), ('art:1-A', f'Art. 1{ordinal}A'), ('art:2', 'Art. 2')]


@pytest.mark.parametrize('line', ['Art. 1º A. Norma.', 'Art. 1ºA norma', 'Art. 1ºAo final.',
                                  'Art. 2ºA. Fica.', 'Nos termos do Art. 1ºA.'])
def test_not_compact_suffix(line):
    assert readings('## Art. 1\n' + line + '\n## Art. 2\nArt. 2º. Final.', 'l:br-example')[0] == ('art:1', 'Art. 1')
    assert readings('## Art. 1\nArt. 1ºA. Norma.\n## Art. 2\nArt. 2º. Final.', 'l:pt-example', 'pt_md')[0] == ('art:1', 'Art. 1')
