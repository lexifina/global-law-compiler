"""Ordinal article labels are printed addresses, not the start of their captions."""
import pytest

from compiler.frontends.repo_prov import adapter, folder, ids


def emit(tmp, lines, loose):
    p = tmp / 'demo' / 'texto.md'
    p.parent.mkdir()
    p.write_text('\n'.join(lines) + '\n')
    rec = dict(unit='n:pt', act='demo', path='demo', root=str(tmp), title='Test', work='w:n:pt/demo',
               expression='current', holding='n:pt', retrieved_from='file:' + str(tmp) + '/demo', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    if loose:
        adapter.emit(out, dict(rec, path='demo/texto.md'), p.read_bytes(), ids, 'dev')
    else:
        folder.emit_act(out, rec, ids, 'dev', {})
    return out['node'], p.read_bytes()


@pytest.mark.parametrize('loose', [False, True])
@pytest.mark.parametrize('prefix', ['Artigo ', 'Art. '])
def test_distinct_addresses(tmp_path, loose, prefix):
    labels = [prefix + x for x in ('1.º', '1.º-A', '1.º-AB', '2.º')]
    nodes, data = emit(tmp_path, [x + '\nReservas\nA primeira norma.' for x in labels], loose)
    articles = [n for n in nodes if n['kind'] == 'provision']
    assert [n.get('label_raw') for n in articles] == labels
    assert [n['ext']['path'][-1] for n in articles] == ['art:1', 'art:1a', 'art:1ab', 'art:2']
    assert len({n['ext']['provision_candidate']['address'] for n in articles}) == 4
    assert not any('identity_pending' in n['ext'] for n in articles)
    headings = [n for n in nodes if n['kind'] == 'heading']
    assert len(headings) == 4
    for n in headings:
        _, a, b, _ = n['segments'][0]
        assert data[a:b] == b'Reservas'


def test_unchanged_real_repetition(tmp_path):
    nodes, _ = emit(tmp_path, ['Artigo 1.º-J, n.º 1) Texto.', 'Artigo 1.º-J Outra versão.', 'Artigo 2.º'], False)
    a, b, c = [n for n in nodes if n['kind'] == 'provision']
    assert a['label_raw'] == b['label_raw'] == 'Artigo 1.º-J'
    assert a['ext']['identity_pending'] == b['ext']['identity_pending'] == 'address_collision'
    assert 'identity_pending' not in c['ext']


@pytest.mark.parametrize('line,label,step', [
    ('Artigo 1.º-Até ao fim', 'Artigo 1.', 'art:1'), ('Artigo 1.º-A-2', 'Artigo 1.', 'art:1'),
    ('Artigo 2.º-A', 'Artigo 2.', 'art:1'), ('Artigo 1.º-A', 'Artigo 1.', 'sec:1'),
    ('Ver Artigo 1.º-A', 'Artigo 1.', 'art:1'), ('Artigo 1.º-A', 'Artigo 2.', 'art:1'),
    ('Artigo 1.º-A', '', 'art:1'), ('Artigo 1.º-A', 'Artigo 1.', 'art:1b'),
])
def test_not_an_address_repair(line, label, step):
    data = line.encode()
    assert adapter.printed_article(data, (0, len(data)), label, [step]) == (label, [step])


def test_literal_bounded_by_span():
    body = 'Artigo 19.º-C'.encode()
    path = ['ch:2', 'art:19']
    assert adapter.printed_article(body, (0, 10), 'Artigo 19.', path) == ('Artigo 19.', path)
    assert adapter.printed_article(body, (0, len(body)), 'Artigo 19.', path) == ('Artigo 19.º-C', ['ch:2', 'art:19c'])
    assert path == ['ch:2', 'art:19']
