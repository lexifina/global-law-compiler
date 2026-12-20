"""Ordered source blocks need file roles as well as shared boundaries."""
import pytest

from compiler.frontends.repo_prov import embedded


PT = ('Portaria n.º 123/87\nde 3 de Maio\n1.º O quadro é aprovado.\n2.º Entra em vigor hoje.\n'
      'Assinada em 1 de Maio de 1987.\nO Secretário de Estado da Educação\n'
      'ANEXO I\nTabela A\nANEXO II\nTabela B')
TL = ('RESOLUÇÃO DO GOVERNO N.º 9/2024\n1. A comissão entra em funções.\n'
      'Aprovada em Conselho de Ministros\nPublique-se.\nO Primeiro Ministro,\n____\nANEXO\nTabela A')
TZ = ('# Text\nGOVERNMENT NOTICE\n____\nORDER\n____\n(Made under section 128)\n'
      '1. These rules apply.\n____\nSCHEDULE\n____\n(Made under paragraph 2)\nItem')
KN = ('Regulations (Amendment) Act\n[Published 7 June]\nBE IT ENACTED by the King’s Most '
      'Excellent Majesty, by the National Assembly as follows:')
ZA = ('GENERAL EXPLANATORY NOTE:\nA Bill.\nBE IT ENACTED by the Parliament of the '
      'Republic of South Africa, as follows:—\nAmendment of section 12')


def parse(u, text, member='text', filename='texto.md', **kw):
    c = dict(dict(file='acts/' + filename, path=[member], _members={}), **kw)
    data = ('№\n' + text).encode()
    s = len('№\n'.encode())
    out = embedded.split_file(data, s, len(data), 'provision', c, unit=u)
    if out:
        assert embedded._covers(data, s, len(data), out)
        for p in out:
            if p.get('label'):
                assert p['label'] in data[p['s']:p['e']].decode()
    return out or []


@pytest.mark.parametrize('cc,text,filename,expected', [
    ('pt', PT, 'texto.md', 'provision signature annex annex'),
    ('tl', TL, 'texto.md', 'provision signature annex'),
    ('tz', TZ, 'text.md', 'provision annex'),
])
def test_order_keeps_enacted_text_and_separates_attachments(cc, text, filename, expected):
    out = parse('n:' + cc, text, filename=filename)
    assert [p['kind'] for p in out] == expected.split()
    assert out[0]['orig'] and sum(bool(p.get('orig')) for p in out) == 1
    for p in out:
        if p['kind'] == 'annex':
            assert [x['kind'] for x in p['children']] == ['heading', 'note']


@pytest.mark.parametrize('cc,text,expected', [
    ('kn', KN, 'preamble enacting_words'), ('za', ZA, 'preamble enacting_words heading'),
])
def test_standalone_front_member(cc, text, expected):
    out = parse('n:' + cc, text, 'pre-matter', 'front-matter.md', _members={'sec:1': b'1. Scope.'})
    assert [p['kind'] for p in out] == expected.split()
    assert not any(p.get('orig') for p in out)


def test_requires_member_kind_and_shared_order():
    assert not parse('n:tz', TZ, 'art:1', 'text.md')
    assert not parse('n:za', ZA, 'pre-matter', 'front-matter.md')
    assert not parse('n:za', ZA, 'pre-matter', 'front-matter.md', _members={'art:2': b''})
    assert not parse('n:pt', 'Portaria n.º 123/87\nNo texto da expressão\nANEXO\nTabela A')


def test_index_has_section_member_for_front_guard():
    m = embedded._member_index([('x', b'', '', '', b'x', '')], {'x': [{'path': ['sec:1']}]})
    assert m['sec:1'] == b'x'


YE = 'مادة (14) : لا يجوز ذلك.\nالباب الرابع\nفي الرقابة والتفتيش'
MX = '(ADICIONADO, P.O. 24 DE DICIEMBRE DE 2022)\nArticulo 57-10. Por la autorización se pagará.'
CG = ('# Article premier\nPARTIE OFFICIELLE\nLe Président promulgue la loi dont la '
      'teneur suit :\nArticle premier : Est autorisée la ratification.')
CR = ('N° 1\nEL PRESIDENTE DE LA REPÚBLICA\nDECRETA:\nAceptar y ratificar el '
      'Convenio.\nDado en la Casa Presidencial, en San José, a los ocho días.')
RES = ('SERVICIO NACIONAL DE SALUD ANIMAL\nEL DIRECTOR GENERAL\nRESUELVE:\n'
       '1º—Otorgar permisos.\n2º—Las guías.')


@pytest.mark.parametrize('unit,text,num,file,kinds,label', [
    ('n:ye', YE, '14', 'مادة-014.md', 'provision heading', 'مادة (14)'),
    ('n:ye', YE.replace(' (14) ', '(2)'), '2', 'مادة-002.md', 'provision heading', 'مادة(2)'),
    ('s:mx-chh', MX, '57-10', 'art-057-10.md', 'note provision', 'Articulo 57-10.'),
    ('n:cg', CG, '1', 'art-001.md', 'preamble provision', 'Article premier'),
    ('n:cr', CR, '1', 'articulo-1.md', 'preamble enacting_words provision signature', None),
    ('n:cr', RES, '1', 'articulo-1.md', 'preamble enacting_words provision provision', '1º'),
])
def test_numbered_envelope(unit, text, num, file, kinds, label):
    out = parse(unit, text, 'art:' + num, file)
    assert [p['kind'] for p in out] == kinds.split()
    orig, = [p for p in out if p.get('orig')]
    assert orig['kind'] == 'provision' and orig.get('label') == label
    if unit == 'n:ye':
        assert out[-1]['printed_division'] == 'الباب الرابع'
    if text == RES:
        assert out[-1]['label'] == '2º' and out[-1]['path'] == ['art:2']
        assert out[-1]['point'] and not out[-1]['count']
    for wrong in (parse(unit, text, 'art:999', file), parse(unit, text, 'art:' + num, 'another.md')):
        # Independent leaf cuts can still recognise a signature or heading.
        assert not any(p.get('label') or p['kind'] in ('note', 'enacting_words') for p in wrong)


def test_numbered_envelope_discordant():
    assert not any(p.get('label') for p in parse('n:ye', YE, 'art:1', 'مادة-001.md'))
    assert not parse('s:mx-chh', MX, 'art:57-1', 'art-057-1.md')
    assert not parse('n:cr', RES, 'art:1', 'articulo-1.md', _members={'art:2': None})
    assert not parse('n:cr', RES.replace('2º', '3º'), 'art:1', 'articulo-1.md')
