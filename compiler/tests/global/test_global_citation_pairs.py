"""J3 references after work and version selection, not extraction or date inference."""
import pytest

from compiler.ids.canon import hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones
from test_global_adjacent_quotes import CASES


CONTEXTS = CASES | {
    'code': 'Code civil art. 1', 'statute': 'Act s. 1',
    'consolidated': 'consolidated version', 'amendment only': 'omit paragraph 1',
    'authentic editions': 'fr-Latn / de-Latn', 'publication': 'published 2023-12-31',
    'commencement': 'effective 2024-01-01',
}


@pytest.mark.parametrize('label', CONTEXTS.values(), ids=CONTEXTS.keys())
def test_parallel_targets(label):
    """An implementing law repeats the treaty verbatim, then each changes separately."""
    reg = Registry()
    walk, events, ends = Crosswalk(reg), Lineage(), Tombstones()
    targets = {}
    address = 'art:1'
    for level in ('L0', 'L2'):
        work = reg.mint('work', 'first_seen', 'g1')
        old = None
        for step, text in enumerate((label, label + ' ' + level), 1):
            gen = 'g' + str(step)
            version = reg.mint('expression', 'first_seen', gen)
            node = hashed_key('node', [work, version, address])
            item = occurrence(node, address, pexpr_key(text), label)
            row, = resolve(reg, walk, events, ends, gen, work, version, None,
                           [item], from_version=old, observed_at='2026-12-16T00:00:00Z')
            assert row['outcome'] == ('new' if old is None else 'retexted')
            targets[level, step] = work, version, node, pexpr_key(text)
            old = version

    # Look up historical targets after both amendments. Neither the common
    # address nor the common original words suffice to choose between works.
    pairs = {}
    for ref, (work, version, node, words) in targets.items():
        key, = walk.seen_at(work, version, address)
        sight = walk.sightings(work, version)[key]
        assert sight['occurrence'] == node and key != node
        assert (sight['label'], sight['pexpr']) == (label, words)
        pairs[ref] = key, sight['pexpr']
        other = targets['L0' if ref[0] == 'L2' else 'L2', ref[1]][0]
        assert walk.seen_at(other, version, address) == []
    assert len(set(pairs.values())) == 4
    assert pairs['L0', 1][1] == pairs['L2', 1][1]
    for level in ('L0', 'L2'):
        assert pairs[level, 1][0] == pairs[level, 2][0]
