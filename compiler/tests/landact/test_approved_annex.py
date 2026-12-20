"""The parent order has its own operative provisions before the approved text."""
import pytest
from .test_adapter import bundle, rec, all_pass


ORDER = '''# Orden de convocatoria

A propuesta del Consejo,

DISPONGO:

Primero. Autorización

Autorizar la convocatoria.

Segundo. Bases reguladoras

Aprobar las bases reguladoras, que se incluyen como anexo I, para la convocatoria.

Disposición adicional. Facultad de desarrollo

Se autoriza al titular para dictar las disposiciones.

Disposición final. Entrada en vigor

Esta orden entrará en vigor mañana.

Santiago de Compostela, 12 de abril de 2024

La Presidencia

ANEXO I

Bases reguladoras para la concesión de subvenciones en régimen de concurrencia competitiva

## Artículo 1. Objeto

Las presentes bases tienen por objeto regular el procedimiento.

## Artículo 2. Solicitudes

Las solicitudes se presentarán por vía electrónica.
'''


def tree(text, unit='s:es-example'):
    data = ('---\ntitle: Orden\n---\n\n' + text).encode()
    b, _ = bundle([(rec('a', unit=unit), data)])
    all_pass(b)
    return list(b.rows('node'))


def test_articles_are_in_approved_annex():
    rows = tree(ORDER)
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert ann['label_raw'] == 'ANEXO I'
    inside = [n for n in rows if n['parent_key'] == ann['node_key']]
    assert [n['kind'] for n in inside] == ['heading', 'provision', 'provision']
    assert [n['ext']['path'] for n in inside[1:]] == [['ann:i', 'art:1'], ['ann:i', 'art:2']]
    assert [n['label_raw'] for n in rows if n['kind'] == 'provision'] == [
        'Primero.', 'Segundo.', 'Disposición adicional.', 'Disposición final.', 'Artículo 1.', 'Artículo 2.']
    assert [n['kind'] for n in rows if n['kind'] in ('preamble', 'furniture', 'annex')] == [
        'preamble', 'furniture', 'annex']


@pytest.mark.parametrize('a,b', [('DISPONGO:', 'Solicita:'), ('como anexo I,', 'como anexo II,'),
                                 ('Segundo.', 'Tercero.'), ('Artículo 2.', 'Artículo 3.'),
                                 ('12 de abril de 2024', 'en el plazo indicado'),
                                 ('ANEXO I', 'ANEXO I de otra orden'),
                                 ('Se autoriza', '«Se autoriza')])
def test_incomplete_evidence_does_not_reparent(a, b):
    assert not any(n['ext'].get('path') == ['ann:i', 'art:1'] for n in tree(ORDER.replace(a, b))
                   if n['kind'] == 'provision')
