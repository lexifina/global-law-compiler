"""A contents list never supplies an article or its parent division."""
import pytest

from .test_adapter import _provs_and_contents, all_pass, bundle, rec


def inspect(text, unit):
    data = ('# Example\n\n' + text).encode()
    b, _ = bundle([(rec('example', unit=unit), data)])
    all_pass(b)
    pro, contents = _provs_and_contents(b, data)

    def read(n):
        return b''.join(data[a:z] for _, a, z, *_ in n['segments']).decode()

    return (pro, [read(n) for n in contents],
            [read(n) for n in b.rows('node') if n['kind'] == 'preamble'],
            [n for n in b.rows('node') if n['kind'] == 'division'])


TITLE = 'Acuerdo relativo a la distribución postal'
POST = (TITLE + '\n\níndice de materias\n\nDisposiciones preliminares\nArt.\n'
        '1.    Objeto del Acuerdo\n\nTítulo I\nTasas y derechos\n'
        '2.    Tasas\nCapítulo II\nEntregas\n3.    Entrega\n\n' + TITLE + '\n\n'
        'Los Gobiernos, visto el\narticulo 22. párrafo 4. de la Constitución, convienen:\n'
        '\nArticulo 1\nObjeto del Acuerdo\nEl presente Acuerdo se aplica a todos.\n'
        'Articulo 2\nTasas\nTexto.\nArticulo 3\nEntrega\nFin.')


def test_list_under_repeated_instrument_title():
    pro, contents, pre, div = inspect(POST, 'i:upu')
    assert pro == [['art:1'], ['art:2'], ['art:3']]
    assert not div
    assert len(contents) == 1 and contents[0].startswith('índice') and contents[0].endswith('Entrega')
    assert any('visto el\narticulo 22.' in p for p in pre)


@pytest.mark.parametrize('text', [POST.replace(TITLE, 'Otro texto', 1),
                                  POST.replace('Objeto del Acuerdo', 'Condiciones', 1),
                                  POST.replace('índice de materias', 'Disposiciones'),
                                  POST.replace('2.    Tasas', 'Articulo 2\nTasas')])
def test_no_restart_without_corroboration(text):
    assert not inspect(text, 'i:upu')[1]


PAR = ('Aufgrund der Vorschrift erlassen:\nInhaltsübersicht\nI. Allgemeine Bestimmungen\n'
       '§ 1 Zusammensetzung des Gemeinderats, Vorsitzender\n§ 2 Unterrichtungsrecht\n'
       '§ 3 Schlussbestimmungen\n\nI. Allgemeine Bestimmungen\n\n'
       '## § 1 Zusammensetzung des Gemeinderats, Vorsitzender\nText.\n'
       '## § 2 Unterrichtungsrecht\nText.\n## § 3 Schlussbestimmungen\nText.')


def test_plain_register_and_marked_body_including_long_captions():
    pro, contents, pre, _ = inspect(PAR, 'l:de-example')
    assert pro == [['par:1'], ['par:2'], ['par:3']]
    assert len(contents) == 1 and contents[0].startswith('Inhaltsübersicht')
    assert contents[0].endswith('§ 3 Schlussbestimmungen')
    assert any('Aufgrund der Vorschrift' in p for p in pre)
    assert not any('§' in p for p in pre)


@pytest.mark.parametrize('text', [PAR.replace('§ 2 Unterrichtungsrecht', '§ 2 Texte', 1),
                                  PAR.replace('§ 3 Schlussbestimmungen', '§ 2 Unterrichtungsrecht', 1),
                                  PAR.replace('Inhaltsübersicht', 'Begründung'),
                                  PAR.replace('§ 2', '§ 4', 1)])
def test_plain_register_requires_matching_entries(text):
    assert not inspect(text, 'l:de-example')[1]


def test_list_also_confirms_caption_below_wide_margin_display():
    text = POST.replace('Articulo 2\nTasas', 'Articulo 2' + ' ' * 70 + 'tT1\nTasas')
    pro, contents, _, _ = inspect(text, 'i:upu')
    assert pro == [['art:1'], ['art:2'], ['art:3']]
    assert len(contents) == 1


def test_margin_and_list_not_sufficient_when_caption_differs():
    from compiler.frontends.landact.adapter import layout
    text = POST.replace('Articulo 2\nTasas', 'Articulo 2' + ' ' * 70 + 'tT1\nOtro')
    assert ['art:2'] not in [c['path'] for c in layout(text, 'upu')[3]]
