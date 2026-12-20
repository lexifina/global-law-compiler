"""Separate tests for the five BE ownership errors in the ce7d3d0 draw."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

import pytest


def articles(text):
    from compiler.frontends.multilang.adapter import _be_text
    data = text.encode()
    keys = SimpleNamespace(node_key=lambda tree, path: str(path))
    nodes = _be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                     {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                     {'_seen': {}}, keys, Counter())
    return [(n['ext']['label_key'], n['ext'].get('scope'),
             data[s:e].decode()) for n in nodes if n['kind'] == 'provision'
            for _, s, e, _ in n['segments']]


def test_top_level_control():
    assert [a[:2] for a in articles('Art. 1. A.\n\nArt. 2. B.')] == [
        ('1', None), ('2', None)]


@pytest.mark.xfail(reason='FLAG-10264', raises=AssertionError)
def test_annex_addresses():
    rows = articles('Art. 1. A.\n\nANNEXE\n\nArt. N. Règlement.\n\n'
                    'Art. 1N. X.\n\nArt. 2N. Y.')
    assert [body for _, scope, body in rows if scope and scope[0].startswith('ann:')
            and body.startswith(('Art. 1N.', 'Art. 2N.'))] == ['Art. 1N. X.', 'Art. 2N. Y.']


@pytest.mark.xfail(reason='FLAG-10265', raises=AssertionError)
def test_insertion_not_enacted_sibling():
    rows = articles("Art. 1. Le texte est complété par l'article suivant :\n\n"
                    'Art. 57ter. X. ".\n\nArt. 2. Y.')
    assert [key for key, scope, _ in rows if not scope] == ['1', '2']


@pytest.mark.parametrize('body,marker', [
    pytest.param('Art. 58. X : « Y. » Section 2. - Modifications\n\nArt. 59. Z.',
                 'Section 2.', marks=pytest.mark.xfail(reason='FLAG-10266', raises=AssertionError)),
    pytest.param('Art. 67. X.\n\nPromulguons le présent décret, ordonnons sa publication.',
                 'Promulguons', marks=pytest.mark.xfail(reason='FLAG-10267', raises=AssertionError)),
    pytest.param('RAPPORT AU ROI\n\nCet article est libellé comme suit : «\n\n'
                 'Art. 13. X. »\n\nAnalyse.\n\nNous avons arrêté et arrêtons :\n\nArticle 1er. Z.',
                 'Nous avons', marks=pytest.mark.xfail(reason='FLAG-10268', raises=AssertionError)),
])
def test_external_material(body, marker):
    rows = articles(body)
    if not rows or not any(key in ("58", "67", "13") for key, _, _ in rows):
        pytest.fail("missing witness article")
    assert not any(marker in text for _, _, text in rows)
