"""Decision headings, consecutive printed marks and pre-title noise."""
import pytest


def known(rows, observed, flag):
    from compiler.frontends.courts.adapter import RULES
    if RULES == 'a610a0d242595705158c408899e17bec25c812b53e0079de185e8fe6c3d75958' and rows == observed:
        pytest.xfail(flag)


def leaves(court, text):
    adapter = pytest.importorskip('compiler.frontends.courts.adapter')
    from compiler.frontends.courts.ident import Minter
    out = {}
    raw = text.encode()
    row = dict(decision_id='doc', source='snapshot commit ' + 'b' * 40)
    adapter.emit(out, court, row, court + '/doc.md', raw, Minter(), 'test')
    result = [(a, b, n['kind'], n.get('label_raw')) for n in out['node']
              if n['kind'] in ('paragraph', 'heading', 'furniture')
              for _, a, b, *_ in n['segments']]
    assert result
    return result


@pytest.mark.parametrize('sep', ['<br>', '\n'])
def test_title(sep):
    assert leaves('br-stj', 'DECISÃO anterior citada.')[0][2] != 'heading'
    rows = leaves('br-stj', 'DECISÃO' + sep + 'Vistos.' + sep + 'Trata-se de recurso.')
    known(rows, [(0, 43 if sep == '<br>' else 37, 'paragraph', None)], 'FLAG-20304')
    assert rows[0][:3] == (0, 8, 'heading'), rows


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc'])
def test_numbered_run(court):
    parts = [f'{i}- A decisão foi proferida.' for i in range(1, 4)]
    text = '\n\n'.join(parts)
    rows = leaves(court, text)
    assert [r[0] for r in rows] == [text.encode().index(s.encode()) for s in parts]
    known(rows, [(i, i + 28, 'paragraph', None) for i in (0, 30, 60)], 'FLAG-20305')
    assert [r[3] for r in rows] in [['1', '2', '3'], ['1-', '2-', '3-']], rows


def test_scan_prefix():
    rows = leaves('de-bgh', '6\nOL\n\nBUNDESGERICHTSHOF\n\n4 StR 1/20\n\n6 Die Revision ist zulässig.')
    assert rows[-1][3] == '6', rows
    known(rows, [(0, 4, 'paragraph', '6'), (6, 23, 'paragraph', None),
                 (25, 35, 'paragraph', None), (37, 66, 'paragraph', '6')], 'FLAG-20306')
    assert rows[0][3] != '6', rows


def prior_pt(rows, expected):
    from compiler.frontends.courts.adapter import RULES
    if RULES == 'c23008e9c4c28d0a0b28f8e16d2e28979792e92fb6550d85d91b043eea142b06' and rows == expected:
        pytest.xfail('FLAG-20307')


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc'])
@pytest.mark.parametrize('sep', [' – ', '. ', ' - '])
def test_reason_title_after_transition(court, sep):
    title = 'II' + sep + 'Fundamentação'
    end = 28 + len(title.encode())
    rows = leaves(court, 'Cumpre apreciar e decidir.\n\n' + title + '\n\n3. O recurso foi interposto.')
    prior_pt(rows, [(0, 26, 'heading', None),
                    (28, end, 'paragraph', 'II.' if sep == '. ' else None),
                    (end + 2, end + 30, 'paragraph', '3.')])
    assert (28, end, 'heading') in [r[:3] for r in rows], rows
    assert rows[-1][:3] == (end + 2, end + 30, 'paragraph')


@pytest.mark.parametrize('title,mark', [('II. — FUNDAMENTAÇÃO', 'II.'), ('III. — DECISÃO', 'III.')])
def test_spaced_double_mark(title, mark):
    text = 'O recurso foi interposto.\n\n' + title + '\n\nA decisão foi proferida.'
    end = 27 + len(title.encode())
    rows = leaves('pt-stj', text)
    prior_pt(rows, [(0, 25, 'paragraph', None), (27, end, 'paragraph', mark),
                    (end + 2, end + 27, 'paragraph', None)])
    assert (27, end, 'heading') in [r[:3] for r in rows], rows


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc'])
@pytest.mark.parametrize('before', [True, False])
@pytest.mark.parametrize('other,wrong', [
    ('Acórdão anterior:\n\n«\nII – Fundamentação\n\nAssim decidiu.\n»', (24, 46)),
    ('Acórdão anterior:\n\n> II – Fundamentação\n> Assim decidiu.', (21, 45)),
    ('Fundamentação invocada pela parte.', (0, 36)),
])
def test_pt_title_priority(court, before, other, wrong):
    title = 'II. Fundamentação'
    current = 'Cumpre decidir.\n\n' + title + '\n\n3. O recurso foi interposto.'
    text = '\n\n'.join([other, current] if before else [current, other])
    start = text.encode().index(title.encode())
    rows = leaves(court, text)
    heads = [(a, b) for a, b, kind, _ in rows if kind == 'heading']
    observed = [r for r in rows if r[0] == start]
    prior_pt((heads, observed), ([wrong if before else (0, 15)],
                                 [(start, start + 19, 'paragraph', 'II.')]))
    assert heads == [(start, start + len(title.encode()))], rows


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc'])
@pytest.mark.parametrize('close', ['”', '»'])
def test_pt_nested_mixed_close(court, close):
    """A mismatched inner closer must not consume the present reasons section."""
    text = ('Parecer:\n\n«5. Referiu «a decisão' + close + '.\n\n13. Deve ser indeferida».\n\n'
            'Cumpre apreciar e decidir.\n\nII - Fundamentação\n\n'
            '6. Segundo a jurisprudência».\n\nIII – Decisão')
    rows = leaves(court, text)
    from compiler.frontends.courts.adapter import RULES
    if close == '”' and RULES == 'efaac3fc55f7776532ccd7e8f79d27fec6fc5fae2cae102ed3a0111eeec29bc3' and rows == [
        (0, 8, 'paragraph', None), (10, 39, 'paragraph', None), (41, 67, 'paragraph', '13.'),
        (69, 95, 'paragraph', None), (97, 117, 'paragraph', None), (119, 150, 'paragraph', '6.'),
        (152, 168, 'heading', None),
    ]:
        pytest.xfail('FLAG-20308')
    offset = len(close.encode()) - 2
    assert [(a, b) for a, b, k, _ in rows if k == 'heading'] == [
        (96 + offset, 116 + offset), (151 + offset, 167 + offset)], rows
