"""Event dates, retirement and identifier reuse must remain independent."""
from compiler.ids.crosswalk import Crosswalk, alias
from compiler.ids.registry import Registry
from compiler.ids.canon import IdentityError, hashed_key
import pytest


def test_retired_expression_on_last_day():
    reg = Registry()
    before, after = [reg.mint('expression', 'first_seen', g) for g in ('a', 'b')]
    book = Crosswalk(reg)
    evidence = dict(text='a' * 64, start=0, end=4)
    last, first = '2024-02-29', '2024-03-01'
    book.add_alias(alias('test', 'series', 'item', before, evidence, valid_to=last))
    with pytest.raises(IdentityError, match='two keys'):
        book.add_alias(alias('test', 'series', 'item', after, evidence, valid_from=last))
    book.add_alias(alias('test', 'series', 'item', after, evidence, valid_from=first))
    snapshot = book.alias_snapshot()
    assert book.lookup('series', 'item', last)['retired'] == []
    reg.retire(before, hashed_key('tombstone', ['test', before]), 'c')
    assert book.lookup('series', 'item', last) == dict(
        outcome='resolved', targets=[before], retired=[before])
    assert book.lookup('series', 'item', first) == dict(
        outcome='resolved', targets=[after], retired=[])
    assert book.lookup('series', 'item') == dict(
        outcome='ambiguous', targets=sorted([before, after]), retired=[before])
    assert book.alias_snapshot() == snapshot
