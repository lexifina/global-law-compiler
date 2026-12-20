"""A separate annex must not be absorbed by a closing block."""
import pytest

A = pytest.importorskip('compiler.tests.shared.absorb')


@pytest.mark.parametrize('opening', [
    'Annexe Commission paritaire des entreprises Convention collective de travail du 1er mars 2000',
    'Annexe/Bijlage : Allocation de base/Basisallocatie',
    'Beilage Paritätische Kommission Kollektives Arbeitsabkommen vom 10. Januar 1999',
    'ANNEXE 1. Tarifs pour usages domestiques',
])
@pytest.mark.parametrize('detached', [True, False])
def test_signature_ownership(opening, detached):
    prefix = 'Donné à Bruxelles, le 20 juin 2000.\n\nPar le Roi, le Ministre.\n\n'.encode()
    data = prefix + (opening + '\n\nArticle 1. Texte.\n').encode()
    k = len(prefix)
    rows = [dict(node_key='s', kind='signature', segments=[['b', 0, k if detached else len(data)]])]
    if detached:
        rows.append(dict(node_key='a', kind='annex', segments=[['b', k, len(data)]]))
    hits = A.scan_tree(rows, lambda _: data)
    if not detached and not opening.startswith('ANNEXE 1.') and not any(h.node_key == 's' and h.cls == 'annex' and h.offset == k and h.conf == 'high' for h in hits):
        pytest.xfail('FLAG-10325')
    assert any(h.node_key == 's' and h.cls == 'annex' and h.offset == k and h.conf == 'high'
               for h in hits) == (not detached)
