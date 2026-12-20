"""V2 quantitative gates only. Supply distinct source IDs, not tree IDs.

The country inference assumes a simple random sample or verified census;
complete parser-wide checks, spot review and flag scope separately. Use the
upper end of the two-sided Wilson interval for larger random samples.
"""
from math import sqrt


def _bounds(k, n):
    z = 1.959963984540054
    mid = k + z*z/2
    half = z*sqrt(k*(1-k/n) + z*z/4)
    return [max(0, (mid-half)/(n+z*z)), min(1, (mid+half)/(n+z*z))]


def rates(ids, lost, serious, closing, *, exhaustive=False):
    d = set(ids)
    n = len(d)
    l, s, c = map(set, (lost, serious, closing))
    if not n or n != len(ids) or (l | s | c) - d:
        raise ValueError('invalid source denominator or unbound findings')
    c -= s
    base = not l and 50*len(c) <= n
    pooled = base and 200*len(s) <= n
    country = pooled if exhaustive else base and (
        (n >= 600 and not s) or (n > 600 and _bounds(len(s), n)[1] <= .005))
    return dict(docs=n, lost=len(l), serious=len(s), closing=len(c),
                pooled=pooled, country=country)


def spot(first, total=None):
    """A close initial draw cannot be credited until extended to 300."""
    close = 93 <= first <= 96
    k, n = first, 100
    if not 0 <= first <= 100:
        raise ValueError('invalid first draw')
    if total is not None:
        if not close or not first <= total <= first + 200:
            raise ValueError('invalid extension')
        k, n = total, 300
    extend = close and n == 100
    return {'value': k, 'den': n, 'threshold': .95, 'extend': extend,
            'wilson95': _bounds(k, n), 'pass': not extend and 20*k >= 19*n}
