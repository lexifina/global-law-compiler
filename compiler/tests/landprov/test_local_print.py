"""Printed structural boundaries in municipal compilations and article transcriptions."""
from _lp_util import build, kind, text
from compiler.frontends.landprov import run


def parse(unit, body, name='text.md'):
    out = build({name: body.encode()}, 2, unit=unit)
    v = run.verify_one(out, 'test')
    assert v['replay'] == v['validator'] == 'pass', v
    return out


def test_transitory_items_and_endorsement():
    raw = ('---\ntitle: Ley\n---\n# LEY\n### CAPÍTULO I. Texto\n###### Artículo 1o.\nTexto.\n'
           '### CAPÍTULO II\n###### Artículo 1 Bis.\nLa regla.\nT R A N S I T O R I O S\n'
           'PRIMERO. La primera.\nSEGUNDO. La segunda.\nDado en el Palacio, el día 1.')
    out = parse('s:mx-demo', raw, 'scjn-2.md')
    prov = kind(out, 'provision')
    assert [n.get('label_raw') for n in prov] == ['Artículo 1o.', 'Artículo 1 Bis.', 'PRIMERO.', 'SEGUNDO.']
    assert not any('CAPÍTULO' in text(out, n) or 'Dado en' in text(out, n) for n in prov)
    assert len(kind(out, 'heading')) >= 4
    assert any(text(out, n).startswith('Dado en') for n in kind(out, 'note'))


def test_unmarked_federal_items_not_article_references():
    raw = ('ARTICULO PRIMERO.—Se dispone.\nartículo sexto de este ordenamiento.\n'
           'ARTICULO SEGUNDO.—Otra.\nTRANSITORIO\nUNICO.—El presente.\nDado en la capital.')
    out = parse('2:mx-federal-conanp-wave5', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == [
        'ARTICULO PRIMERO.', 'ARTICULO SEGUNDO.', 'UNICO.']
    assert any(text(out, n) == 'TRANSITORIO' for n in kind(out, 'heading'))


def test_folios_and_sections():
    raw = ('---\ntitle: Satzung\n---\nAbschnitt 1\n§ 1 Versorgung\n(1) Nach\nSeite 1 von 3\n'
           '§ 14 Abs. 2 gilt dies.\nAbschnitt 2\n## §2 Text\n(1) Gebühr.\nAusgefertigt: heute')
    out = parse('l:de-example', raw)
    prov = kind(out, 'provision')
    assert [n.get('label_raw') for n in prov] == ['§ 1', '§2']
    assert {text(out, n) for n in kind(out, 'note')} >= {'Seite 1 von 3', 'Ausgefertigt: heute'}
    assert not any('Abschnitt' in text(out, n) for n in prov)
    assert {text(out, n) for n in kind(out, 'heading')} >= {'Versorgung', 'Text', 'Abschnitt 2'}


def test_numbered_headings_are_separate():
    out = parse('l:de-example', '## 1. Allgemeines\nText.\n## 2. Schluss\nText.\nVI 5\n')
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['1.', '2.']
    assert len(kind(out, 'heading')) == 2
    assert any(text(out, n) == 'VI 5' for n in kind(out, 'note'))
