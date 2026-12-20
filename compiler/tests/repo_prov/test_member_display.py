"""File-bound title extents: end matter with an enclosed treaty and front files."""
import pytest

from compiler.frontends.repo_prov import folder, ids


def emit(tmp_path, text, unit, filename, siblings=()):
    path = 'acts/2023/test'
    d = tmp_path / path
    d.mkdir(parents=True, exist_ok=True)
    for name, value in [(filename, text), *siblings]:
        (d / name).write_bytes(value.encode())
    record = dict(unit=unit, act='test', path=path, root=str(tmp_path), title='Test', work='w:' + unit + '/test',
                  expression='current', holding=unit, retrieved_from='file:test', licence='test',
                  official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, record, ids, 'test', {})
    return [n for n in out['node'] if n['kind'] not in ('instrument', 'division')]


def pieces(nodes, text):
    return sorted((a, b, n['kind'], text.encode()[a:b].decode()) for n in nodes
                  for _, a, b, role in n['segments'] if n['kind'] != 'quote')


@pytest.mark.parametrize('label', ['Artículo', 'ARTICLE'])
def test_enclosed_article_wrapped_caption(tmp_path, label):
    title = 'Medidas de protección de los servicios\nPúblicos'
    t = (f'DADA EN LA SALA.\nACUERDO\n{label} 1\n{title}\n1. Cada Parte adoptará medidas.\n'
         f'2. Las Partes cooperarán.\n{label} 2\nVigencia\nEl acuerdo tendrá efecto.\n')
    nodes = emit(tmp_path, t, 'n:ar', 'cierre.md')
    spans = pieces(nodes, t)
    assert [s for _, _, k, s in spans if k == 'heading'] == [title, 'Vigencia']
    assert [n['ext']['path'][-1] for n in nodes if n['kind'] == 'provision'] == ['art:1', 'art:2']
    assert all(r <= a and not t.encode()[r:a].strip() for (_, r, *_), (a, *_) in zip(spans, spans[1:]))
    assert spans[0][0] == 0 and spans[-1][1] == len(t.encode().rstrip())


@pytest.mark.parametrize('continuation', ['Obligaciones.\n1. Texto.', 'Anexo\n1. Texto.',
                                          'Nota\nEl texto comienza.', 'Responsabilidad\n\n1. Texto.',
                                          'III\n1. Texto.', 'Nota\n2. Texto.', 'Nota\n1.1. Texto.'])
def test_standalone_material_not_joined_to_caption(tmp_path, continuation):
    t = ('DADA EN LA SALA.\nACUERDO\nArtículo 1\nReglas generales\n' + continuation +
         '\nArtículo 2\nVigencia\nEl acuerdo tendrá efecto.')
    spans = pieces(emit(tmp_path, t, 'n:ar', 'cierre.md'), t)
    assert [s for _, _, k, s in spans if k == 'heading'][0] == 'Reglas generales'


ME = 'Na osnovu člana 2 zakona, ministarstvo na sjednici donijelo je'
RS = 'На основу члана 7 закона, градско веће\nна седници одржаној 1. марта доноси'
BODY = 'I\nОдређује се рок.\nII\nОво решење објавити у гласнику.'


@pytest.mark.parametrize('unit,filename,basis,title,body', [
    ('n:me', '0-uvod.md', ME, 'P R A V I L N I K O IZRADI\nINŽENjERSKIH PLANOVA', ''),
    ('n:me', '0-uvod.md', ME.replace('donijelo', 'donijela'), 'O D L U K U', ''),
    ('n:me', '0-uvod.md', 'На основу члана 3 закона Влада донијела је', 'ОДЛУКУ', ''),
    ('l:rs', 'tekst.md', RS, 'Р Е Ш Е Њ Е\nО ОДРЕЂИВАЊУ\nРОКА', BODY),
    ('l:rs', 'tekst.md', RS, 'РЕШЕЊЕ\nО ОБЈАВЉИВАЊУ', BODY),
])
def test_front_file_with_basis_then_display(tmp_path, unit, filename, basis, title, body):
    t = (basis + '\n' + title + '\n' + body).replace('\n', '\r\n')
    nodes = emit(tmp_path, t, unit, filename)
    t = t.replace("\r\n", "\n")  # spans address normalized text
    spans = pieces(nodes, t)
    expected = [('preamble', basis), ('heading', title)] + ([('provision', body)] if body else [])
    assert [(k, x) for _, _, k, x in spans] == expected
    assert [n['ext']['path'] for n in nodes if n['ext'].get('path')] == [['text'] if body else ['pre:0']]
    assert all(r <= a and not t.encode()[r:a].strip() for (_, r, *_), (a, *_) in zip(spans, spans[1:]))


@pytest.mark.parametrize('unit,filename,t', [
    ('n:me', '0-uvod.md', ME + '\nPRAVILNIK\nI.\nODREDBE'),
    ('n:me', '0-uvod.md', ME + '\nPRAVILNIK\nPrimjenjuje se odmah.'),
    ('n:me', '0-uvod.md', 'Prepis odluke\nPRAVILNIK'),
    ('n:me', 'tekst.md', ME + '\nPRAVILNIK'),
    ('l:rs', 'tekst.md', RS + '\nРЕШЕЊЕ\nI\nБез друге тачке.'),
    ('l:rs', 'tekst.md', 'ОБЈАВА\nРЕШЕЊЕ\n' + BODY),
    ('l:rs', 'tekst.md', RS + '\nРЕШЕЊЕ\nМешани текст.\n' + BODY),
])
def test_do_not_infer_display_without_complete_frame(tmp_path, unit, filename, t):
    assert not [n for n in emit(tmp_path, t, unit, filename) if n['kind'] == 'heading']
