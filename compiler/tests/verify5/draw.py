"""Independent redraws for sorted B1 inventories. Do not infer a seed rule.

Verify the inventory's scope and each exclusion against the held sources
separately. Neither the inventory hash nor agreement with a supplied sample
establishes eligibility. For a digest draw, supply *only* exclusions actually
encountered before filling the sample; late exclusions are rejected.
"""
import hashlib
import heapq
import random


def index_draw(ids, seed, size=2000):
    """Position draw in draw order, or the entire list if small."""
    if not ids or not ids[0] or size < 1 or any(ids[i - 1] >= ids[i] for i in range(1, len(ids))):
        raise ValueError('need strictly sorted eligible IDs and a positive size')
    if len(ids) <= size:
        return list(ids)
    return random.Random(seed).sample(ids, size)


def _ranked(lines, seed, count, digest):
    prefix = seed.encode('utf-8') + b'\0'
    seen = 0
    prev = b''
    checksum = hashlib.sha256()
    for seen, raw in enumerate(lines, 1):
        checksum.update(raw)
        item = raw.removesuffix(b'\n')
        if raw == item or item <= prev or any(c in item for c in (b'\r', b'\n', b'\0')):
            raise ValueError(f'invalid or unsorted inventory at row {seen}')
        yield hashlib.sha256(prefix + item).digest(), item.decode('utf-8')
        prev = item
    if not seen or seen != count or checksum.hexdigest() != digest:
        raise ValueError(f'bad inventory count or digest: {seen}, {checksum.hexdigest()}')


def digest_draw(lines, seed, count, digest, *, size=2000, verified_skips=()):
    """Return IDs in list order. Pass decompressed LF-framed bytes, streamed."""
    skip = set(verified_skips)
    if len(skip) != len(verified_skips) or size < 1:
        raise ValueError('duplicate exclusion or invalid sample size')
    best = heapq.nsmallest(size + len(skip), _ranked(lines, seed, count, digest))
    keep = []
    for _, item in best:
        if item in skip:
            skip.remove(item)
        else:
            keep.append(item)
            if len(keep) == size:
                break
    if skip or not keep:
        raise ValueError(f'no sample or exclusion outside the draw: {sorted(skip)[:3]}')
    return sorted(keep)
