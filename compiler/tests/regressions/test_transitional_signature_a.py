"""MX: a new article after a signature must not reopen a sibling's hull."""
from collections import defaultdict
from types import SimpleNamespace

import pytest

adapter = pytest.importorskip('compiler.frontends.gazette.adapter')

TEXT = """---
title: Decreto de prueba
---

DECRETO

ARTICULO 1o.- Texto de prueba.

TRANSITORIOS

PRIMERO.- Este Decreto entrará en vigor al día siguiente.

Dado en la residencia del Poder Ejecutivo Federal a los cinco días.

Artículo 15 Fracciones I y II del Reglamento Interior de la Secretaría de Salud, se emite.

CAPITULO I

ARTICULO 1. Prueba.
"""


def test_signature_closes_transitional_division():
    # Only the segment geometry is under test; independent of key implementation.
    keys = SimpleNamespace(rendition_id=lambda *args: 'm:test',
                           build_spec_digests=lambda *args: {}, REF_SPEC='test',
                           tree_id=lambda *args: 't:test',
                           node_key=lambda tid, p: str(p))
    unit = '2:mx-dof-sidof-r2-regulations-wave9'
    rec = dict(unit=unit, holding=unit, act='acts/decree/1987/1', path='test.md',
               work='w:test', expression='current', release='test', retrieved_from='file:/test')
    out = {}
    adapter.emit(out, rec, TEXT.encode(), keys, 'test')
    children = defaultdict(list)
    assert any(n['kind'] == 'signature' for n in out['node'])
    for n in out['node']:
        for _, start, end, _ in n['segments']:
            if start < end:
                children[n['parent_key']].append((start, end, n['kind']))
    for group in children.values():
        group.sort()
        for a, b in zip(group, group[1:]):
            assert a[1] <= b[0], (a, b)
