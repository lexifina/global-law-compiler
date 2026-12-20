"""Batch selection for a sorted FILES.tsv.gz. Not a parser or store writer."""
import gzip
import hashlib
from collections.abc import Callable, Iterable, Iterator
from typing import BinaryIO, TypeVar

T = TypeVar('T')


def iter_groups(stream: Iterable[str], wanted: Iterable[int],
                decode_row: Callable[[list[str]], T]) -> Iterator[tuple[int, list[T]]]:
    """Yield requested shard IDs in strictly increasing order, including empty lists.

    Source IDs are nondecreasing ASCII decimal. Pass all fields to the lane's
    decoder, removing LF only. Exhaust before promotion: later errors invalidate
    the batch. Memory scales with the largest selected group, not the full plan.
    """
    ids = iter(wanted)
    previous = -1

    def advance():
        nonlocal previous
        for value in ids:
            if type(value) is not int or value <= previous:
                raise ValueError('requested IDs must be strictly increasing nonnegative integers')
            previous = value
            return value
        return None

    target = advance()
    last = -1
    group: list[T] = []
    for line_no, line in enumerate(stream, 1):
        fields = line.rstrip('\n').split('\t')
        key = fields[0]
        if not key.isascii() or not key.isdecimal():
            raise ValueError(f'invalid shard ID at line {line_no}')
        current = int(key)
        if current < last:
            raise ValueError(f'unsorted plan at line {line_no}')
        last = current
        while target is not None and target < current:
            yield target, group
            group = []
            target = advance()
        if target == current:
            group.append(decode_row(fields))
    while target is not None:
        yield target, group
        group = []
        target = advance()


def verified_groups(source: BinaryIO, expected_sha256: str, wanted: Iterable[int],
                    decode_row: Callable[[list[str]], T], *,
                    newline: str | None = None) -> Iterator[tuple[int, list[T]]]:
    """Check compressed bytes on a caller-owned immutable seekable file first.

    Opens UTF-8 text with the chosen newline policy. As for iter_groups,
    exhaust before publishing. Use an independently supplied plan digest.
    """
    source.seek(0)
    sha = hashlib.sha256()
    while block := source.read(1024 * 1024):
        sha.update(block)
    if sha.hexdigest() != expected_sha256:
        raise ValueError('plan SHA-256 mismatch')
    source.seek(0)
    with gzip.open(source, 'rt', encoding='utf-8', newline=newline) as text:
        yield from iter_groups(text, wanted, decode_row)
