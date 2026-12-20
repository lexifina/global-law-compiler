"""High-precision candidates, not a resolver or a rights equivalence rule."""
import re


def route_witness(a, b):
    """After matching direct spans, check two routes to one input coordinate.

    Caller supplies `bound` (rendition text linked to acquisition with the
    given source digest) and `single` (no other acquisition of this layer
    in that shard). Require full matching pins. Reject unknown route pairs;
    never strip file suffixes globally, including for other split holdings.
    """
    for k, size in [('commit', 40), ('source_sha256', 64)]:
        value = a.get(k)
        if (not isinstance(value, str) or value != b.get(k)
                or not re.fullmatch('[a-f0-9]{%d}' % size, value)):
            return None
    for record in (a, b):
        path = record.get('path')
        if (record.get('bound') is not True or record.get('single') is not True
                or not isinstance(path, str) or '\\' in path
                or any(x in ('', '.', '..') for x in path.split('/'))):
            return None
    for first, other in [(a, b), (b, a)]:
        pair = (first.get('holding'), other.get('holding'))
        x, y = first['path'], other['path']
        if pair == ('n:be', 'ast-inputs/belgium-law.git') and x == y:
            return 'BE'
        if (pair == ('2:us-sal-split', '2:us-sal')
                and re.fullmatch(r'statutes-at-large/vol-[0-9]+/pl-[0-9]+-[0-9]+\.md', y)
                and x == y[:-3] + '/text.md'):
            return 'US SAL'
    return None
