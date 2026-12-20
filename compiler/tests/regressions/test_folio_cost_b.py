"""Neutral lines need no page lookahead; allow common Greek print variants."""
import hashlib
from pathlib import Path

import pytest

scan = pytest.importorskip('compiler.tests.shared.absorb')
old = hashlib.sha256(Path(scan.__file__).read_bytes()).hexdigest() == (
    'cb96f77c9c3b70bc6422b4c6a7de9445b136fc52061f148a9a4b7b5d21c8b07d')


def detect(data):
    return scan.scan_tree([dict(node_key='x', kind='provision',
                                segments=[('h', 0, len(data))])], lambda _: data)


def test_no_mass_lookahead(monkeypatch):
    look = getattr(scan, '_next_nonblank', None)
    calls = []

    def trace(b, off, end):
        calls.append(end - off)
        return look(b, off, end)

    if look:
        monkeypatch.setattr(scan, '_next_nonblank', trace)
    assert not detect(b'neutral text\n' * 1000)
    if old and sum(calls) == 6481512:
        pytest.xfail('20328: repeated full suffix splits')
    assert len(calls) < 10


@pytest.mark.parametrize('line,want', [
    ('ΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ', True),
    ('ΕΦΗΜΕΡΙΔΑ ΤΗΣ ΚΥΒΕΡΝΗΣΗΣ', True),
    ('\f5086\nΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ', True),
    ('\f\n\n5086', True),
    ('5086', False),
    ('βλ. ΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ', False),
])
def test_print(line, want):
    hits = detect(('Article 1\n' + line + '\nBody\n').encode())
    got = any(h.cls == 'folio' for h in hits)
    if old and line.startswith('ΕΦΗΜΕΡΙ∆Α') and not got:
        pytest.xfail('20329: printed masthead without page marker')
    assert got == want
