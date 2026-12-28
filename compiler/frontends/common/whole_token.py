"""Whole printed identifiers in bytes, one copy for the holdings passes of courts and p6courts."""
import re

IDCH = re.compile(rb"[A-Za-z0-9:]")
# "." "/" "-" followed by an id character extend a printed docket (123/20-1, 2022000001/1/A2): a prefix
# of such a compound is not a proved alias of it (FLAG-20244)
EXT = (46, 47, 45)


def _idch(b):
    return b is not None and IDCH.match(bytes([b])) is not None


def whole(hay, v):
    """v occurs in hay as a whole token: no id character or '.' before, no id character after, and no
    '.', '/' or '-' joined to an id character on either side (the token is not part of a longer docket)."""
    i = 0
    while True:
        i = hay.find(v, i)
        if i < 0:
            return False
        j = i + len(v)
        pre = hay[i - 1] if i else None
        post = hay[j] if j < len(hay) else None
        post2 = hay[j + 1] if j + 1 < len(hay) else None
        pre2 = hay[i - 2] if i > 1 else None
        if not (pre is not None and (_idch(pre) or pre == 46)) and not _idch(post) \
                and not (post in EXT and _idch(post2)) and not (pre in EXT and _idch(pre2)):
            return True
        i += 1


def tokens(span, maxlen):
    """Every substring of span bounded as a whole token and at most maxlen bytes long."""
    n = len(span)
    st = [i for i in range(n) if _idch(span[i]) and (i == 0 or not (_idch(span[i - 1]) or span[i - 1] == 46))]
    en = [j for j in range(1, n + 1) if _idch(span[j - 1]) and (j == n or not (
        _idch(span[j]) or (span[j] == 46 and j + 1 < n and _idch(span[j + 1]))))]
    for i in st:
        for j in en:
            if i < j <= i + maxlen:
                yield span[i:j]
