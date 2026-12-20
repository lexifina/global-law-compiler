"""Diagnostic only: sorted LF list and seeded draws, not a scope decision."""
from collections.abc import Iterable
from typing import BinaryIO
import hashlib
import random
import heapq


def check_draw(source: BinaryIO, sha256: str, count: int, seed: int,
               sample: Iterable[str]) -> tuple[str, ...]:
    """Check nonempty strictly sorted UTF-8 IDs, one per LF including final LF.

    Compare membership with Random(seed).sample(list, 2000) or all for <=2000.
    Return draw order. Raise ValueError on malformed data or disagreement.
    Only LF is a separator; CR is data. Caller pins eligible digest/count, verifies
    ownership and accounts separately for every sampled route and source.
    """
    if type(count) is not int or not 0 < count <= 2**63-1 or type(seed) is not int:
        raise ValueError('invalid population size or seed')
    indices = random.Random(seed).sample(range(count), 2000) if count > 2000 else range(count)
    wanted = set(indices)
    taken = {}
    for idx, item in enumerate(_population(source, sha256, count)):
        if idx in wanted:
            taken[idx] = item
    return _compare(tuple(taken[i] for i in indices), sample)


def _population(source, sha256, count):
    digest = hashlib.sha256()
    prev = ''
    seen = 0
    for line in source:
        if not line.endswith(b'\n'):
            raise ValueError('missing final LF')
        digest.update(line)
        item = line[:-1].decode('utf-8')
        if item <= prev:
            raise ValueError('empty, repeated or unordered id')
        yield item
        prev = item
        seen += 1
    if seen != count or digest.hexdigest() != sha256:
        raise ValueError('population size or digest differs')


def _compare(wanted, sample):
    actual = set()
    for item in sample:
        if type(item) is not str or item in actual or len(actual) == len(wanted):
            raise ValueError('invalid, repeated or excess sample id')
        actual.add(item)
    if actual != set(wanted):
        raise ValueError('sample membership differs')
    return wanted


def check_ranked(source: BinaryIO, sha256: str, count: int, seed: str,
                 sample: Iterable[str]) -> tuple[str, ...]:
    """Same file contract; smallest 2000 SHA256(seed NUL id), returned in ID order.

    Scope must be final before ranking. No post-draw exclusions or replacements.
    Not equivalent to random-index sampling. Require review of declared protocol.
    """
    if type(count) is not int or count <= 0 or type(seed) is not str:
        raise ValueError('invalid population size or seed')
    prefix = seed.encode('utf-8') + b'\0'
    pairs = ((hashlib.sha256(prefix + item.encode('utf-8')).digest(), item)
             for item in _population(source, sha256, count))
    chosen = heapq.nsmallest(2000, pairs)
    return _compare(tuple(sorted(item for _, item in chosen)), sample)
