"""The S abbreviation in the generic recognizer also matches Romanian register rows."""
import pytest

from compiler.frontends.repo_prov import folder, ids


ROWS = 'SM-CF001\n1\nSC BAND EST\n2\nSM- SD001\n3\nSC\n4\nSM-\nSD002\n5\n'
NAMES = 'S.C. ACME\nData\nSC DEMO EST\nData\nS.C. TEST\nData\n'


def emit(tmp_path, text, unit='n:ro', name='text.md'):
    path = 'anexa/2023/test'
    d = tmp_path / path
    d.mkdir(parents=True)
    (d / name).write_bytes(text.encode())
    rec = dict(unit=unit, act='test', path=path, root=str(tmp_path), title='Test', work='w:' + unit + '/test',
               expression='current', holding=unit, retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    return [n for n in out['node'] if n['kind'] == 'provision']


@pytest.mark.parametrize('rows', [ROWS, NAMES, 'S.C. ACME\nDate\nS.C. TEST\nDate\n'])
def test_registry_not_lettered_sections(tmp_path, rows):
    text = '# Text\nNotă\n...\n' + rows
    nodes = emit(tmp_path, text)
    assert [n['ext']['path'] for n in nodes] == [['text']]
    _, a, b, _ = nodes[0]['segments'][0]
    assert text.encode()[a:b] == text.strip().encode()


@pytest.mark.parametrize('rows', [NAMES, ROWS])
def test_registry_in_articles(tmp_path, rows):
    text = '# Text\nArticolul 1\nLista\nArticolul 2\n' + rows + 'Articolul 3\nData\n'
    nodes = emit(tmp_path, text)
    assert [n['ext']['path'] for n in nodes] == [['art:1'], ['art:2'], ['art:3']]
    _, a, b, _ = nodes[1]['segments'][0]
    assert text.encode()[a:b] == ('Articolul 2\n' + rows).encode()


@pytest.mark.parametrize('unit,text', [('n:ro', '# Text\nSection 1. Terms\nBody\nSection 2. Scope\nBody\n'),
                                       ('n:ro', '# Text\nNotă\n' + NAMES + 'Section 8. Scope\nBody\n'),
                                       ('n:ro', '# Text\nNotă\nSC NAME ONE\nData\nSC NAME TWO\nData\n'),
                                       ('t:xx', '# Text\nNotă\n' + ROWS),
                                       ('n:ro', '# Other\nNotă\n' + ROWS)])
def test_keep_other_splits(tmp_path, unit, text):
    nodes = emit(tmp_path, text, unit)
    assert len(nodes) >= 2 and all(n['ext']['path'][0].startswith('sec:') for n in nodes)
