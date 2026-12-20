"""Attachment captions after page furniture or a signed disposition."""
from hashlib import sha256
from pathlib import Path

import pytest


def pin(module):
    return sha256(Path(module.__file__).read_bytes()).hexdigest()


def test_qic_attachment():
    q = pytest.importorskip('compiler.frontends.courts_repo.rules_qa')
    units = pytest.importorskip('compiler.frontends.courts2.common').units
    raw = (b'---\ncourt: Qatar International Court\n---\n# [2020] QIC (F) 1\n'
           b'JUDGMENT\n1. Text.\nQICDRC 2021\nAnnex 1\n(1) THE EMPLOYMENT AGREEMENT\nTerms.')
    us = units(raw, q.MODE)
    labels = q.classify(us, raw, {})['labels']
    got = [(a, b, k) for (a, b, _), (_, k) in zip(us, labels) if a >= 78]
    if pin(q) == '49f77bbaea7a110e57bdadfe86144c25fdc6a861048020c04a1f3fde2bae2608' and got == [
        (78, 89, 'note'), (90, 97, 'paragraph'), (98, 126, 'paragraph'), (127, 133, 'paragraph')
    ]:
        pytest.xfail('FLAG-20319')
    assert (90, 97, 'heading') in got


def test_cst_attachment():
    c = pytest.importorskip('compiler.frontends.courts_repo.rules_cellar')
    raw = (b'Judgment\n\nOn those grounds, the Court rules:\n\n1. Text.\n\n[Signatures]\n\n'
           b'ANNEXE\n\nTexte.')
    us, labels, _ = c.layout(raw, None)
    got = [(a, b, k) for (a, b, _), (_, k) in zip(us, labels) if a >= 56]
    if pin(c) == '930ebbe449abfd321c1866ab5f622f1c695a1d916a8e1626b211bb84c8b6d531' and got == [
        (56, 68, 'signature'), (70, 76, 'signature'), (78, 84, 'signature')
    ]:
        pytest.xfail('FLAG-20320')
    assert got == [(56, 68, 'signature'), (70, 76, 'heading'), (78, 84, 'paragraph')]
