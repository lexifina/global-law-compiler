"""An event series can resume after a gap; a day lookup is not a clock."""
import pytest

from compiler.ids.canon import IdentityError
from compiler.ids.crosswalk import Crosswalk, alias
from compiler.ids.registry import Registry


def test_non_contiguous_series_after_restart():
    reg = Registry()
    book = Crosswalk(reg)
    key = reg.mint('work', 'first_seen', 'events')
    for first, last in [('2020-01-01', '2020-02-28'), ('2020-03-01', None)]:
        evidence = dict(text='a' * 64, start=0, end=4)
        book.add_alias(alias('test', 'series', 'item', key, evidence, first, last))
    cold = Crosswalk.from_blobs(reg, book.alias_snapshot())
    for day in ['2020-02-28', '2020-03-01', None]:
        assert cold.lookup('series', 'item', day) == dict(
            outcome='resolved', targets=[key], retired=[])
    assert cold.lookup('series', 'item', '2020-02-29') == dict(
        outcome='missing', targets=[], retired=[])
    with pytest.raises(IdentityError):
        cold.lookup('series', 'item', '2020-02-28T12:00:00')
