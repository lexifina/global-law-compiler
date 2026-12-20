"""A printed designation is evidence for the existing member, not a new key."""
import pytest

from compiler.frontends.repo_prov import adapter, folder, ids


@pytest.mark.parametrize('step,label,rest', [
    ('art:1', 'Art. 1.', '\r\nOggetto\r\n1. La disciplina.'),
    ('art:11', 'Artículo 11º', '.- Objeto'),
    ('art:1', 'Art. 1º:', ' Alcance.'),
    ('art:2', 'Articolo 2', '\nDisposizioni'),
    ('art:4-1', 'Artículo 4-1.', ' Objeto'),
    ('art:3', 'Статья 3.', '- Текст'),
    ('art:10-2', '제10조의2', '(정의) 이 법에서'),
    ('art:2', 'الفصل 2', ' : نص'),
    ('sec:3', '3.', ' Commencement'),
    ('sec:101', '§ 101.', ' Scope.'),
    ('par:1', '§ 1.', ' Rechte'),
])
def test_designations(step, label, rest):
    data = 'Ñ\n'.encode() + ('\r\n' + label + rest).encode()
    path = ['part:3', step]
    assert adapter.printed_article(data, (3, len(data)), None, path) == (label, path)


@pytest.mark.parametrize('path,first', [
    (['art:4'], 'Artículo 4-1. Objeto'), (['art:4-1'], 'Artículo 4. Objeto'),
    (['art:1'], 'CAPÍTULO 1. Objeto'), (['art:1'], 'Art. 1 of the Act.'),
    (['art:1'], 'Art. 1 de la Constitución'), (['art:1'], '"Art. 1. Texto"'),
    (['art:1'], '1. Terms'), (['sec:1'], '1. 12. 1993'),
    (['sec:2'], 'Section 2 of that Act'), (['sec:1'], 'Article 1.'),
    (['art:2'], 'Article 2 | Table | Table'), (['art:2', 'cont'], 'Article 2'),
    (['text'], 'Art. 1.'), (['art:1'], '제1조의2(정의)'),
])
def test_not_this_member(path, first):
    data = (first + '\nArt. 1. More').encode()
    assert adapter.printed_article(data, (0, len(data)), None, path) == (None, path)


def test_article_file(tmp_path):
    p = tmp_path / 'demo' / 'art-1.md'
    p.parent.mkdir()
    p.write_bytes(b'Art. 1.\r\nAmbito\r\n1. Disciplina.\r\n')
    rec = dict(unit='n:it', act='demo', path='demo', root=str(tmp_path), title='Test', work='w:n:it/demo',
               expression='current', holding='n:it', retrieved_from='file:' + str(p.parent), licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'dev', {})
    n, = [v for v in out['node'] if v['kind'] == 'provision']
    assert n['ext']['path'] == ['art:1']
    assert n['label_source'] == 'text' and n['label_raw'] == 'Art. 1.'
    h, = [v for v in out['node'] if v['ext'].get('role') == 'provision_heading']
    _, s, e, _ = h['segments'][0]
    assert p.read_bytes().replace(b'\r', b'')[s:e] == b'Ambito'
