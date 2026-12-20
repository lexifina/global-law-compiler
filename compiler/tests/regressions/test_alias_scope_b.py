"""A shared printed title does not establish a single treaty identity."""
import pytest

from compiler.ids.canon import IdentityError
from compiler.ids.crosswalk import Crosswalk, alias
from compiler.ids.registry import Registry


def test_four_issuers_keep_distinct_charters():
    reg = Registry()
    book = Crosswalk(reg)
    value = 'acts/charter'
    targets = {}
    for i in range(4):
        issuer = f'unit-{i}'
        ev = dict(text='a' * 64, start=i * 20, end=i * 20 + len(value))
        target = targets[issuer] = reg.mint('work', 'first_seen', 'test')
        book.add_alias(alias(issuer, issuer, value, target, ev))
        book.add_alias(alias(issuer, 'bare', value, target, ev, shared=True))
    saved = book.alias_snapshot()
    restored = Crosswalk.from_blobs(reg, saved)
    with pytest.raises(IdentityError, match='two keys'):
        restored.add_alias(alias(issuer, 'bare', value, target, ev))
    assert restored.alias_snapshot() == saved
    assert restored.lookup('bare', value) == dict(
        outcome='ambiguous', targets=sorted(targets.values()), retired=[])
    for scheme, expected in targets.items():
        assert restored.lookup(scheme, value) == dict(
            outcome='resolved', targets=[expected], retired=[])
        assert restored.lookup(scheme, value.upper())['outcome'] == 'missing'
