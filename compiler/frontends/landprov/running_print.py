"""Separate running print from the words on either side, at source byte offsets."""
from bisect import bisect_left
from collections import defaultdict
import re


_NEXT = re.compile(r'^(?:[ \t]|　)*次へ(?:[ \t]|　)*(?=\r?$)'.encode(), re.M)


def body(A):
    """Only a standalone navigation control at the end of a Japanese member."""
    end = len(A.rstrip())
    m = _NEXT.match(A, A.rfind(b'\n', 0, end) + 1)
    return m.span() if m else (len(A), len(A))


def members(T, root, texts, positions):
    for name, A, th in texts:
        a, b = body(A)
        if a == b or A[:a].strip():
            yield name, A[:a], th
        if a < b:
            T.add('furniture', root, th, a, b,
                  ord_source='contents_list', ext=dict(member=positions[name], file=name, role='navigation'))


# A running municipal title on a line by itself with a short page token.
# Scanned folios can have an interleaved speck line or a misread numeral.
_TITLE = re.compile(rb'(?m)^[ \t]*(MUNICIPAL[ \t]+CODE[ \t]+CITY[ \t]+OF[ \t]+SPOKANE\.?)'
                    rb'(?:[ \t]+(\d{1,4}))?[ \t]*\r?$')
_PAGE = rb'''(?=[^\r\n]*\d)(?:["'inoOrM0-9 \t]|\xe2\x80\x98){1,9}'''
_BEFORE = re.compile(rb'(?m)^(' + _PAGE + rb')\s+(?:~[a-z]?\s+)?\Z')
_AFTER = re.compile(rb'\s+(' + _PAGE + rb')(?=\s*\n|\Z)')


def municipal(A):
    for m in _TITLE.finditer(A):
        if m[2]:
            yield m.start(1), m.end(2)
        elif before := _BEFORE.search(A[:m.start()], max(0, m.start() - 40)):
            yield before.start(1), m.end(1)
        elif after := _AFTER.match(A, m.end()):
            yield m.start(1), after.start(1) + len(after[1].rstrip())


# A split printed page is often glued directly to the following word, title
# number or section number. Do not extend the cut into that continuation.
_VOLUME = re.compile(r'(?:^|/)vol-(\d+)(?:/|$)')
_WRAPPED = re.compile(rb'\[\[Page \d{2,3} STAT\. \d+\]\]', re.I)
_STAT = re.compile(rb'(\d{1,3})[ \t]+STAT\.[ \t]+[ab]?(\d+)(?:\xe2\x80\x93(\d+))?', re.I)
_CITE = re.compile(rb'(?:\bsee|\bcf\.?|[\[(])\s*$', re.I)
_USC = re.compile(rb'[ \t]+USC\b')
_TRAILING_VOL = re.compile(rb'[A-Z]?[ \t]+Stat\.?[ \t]+\d', re.I)
_JOINT = re.compile(rb'[ \t]+(?:and|or|to|through) +\d{1,3} +stat\.', re.I)
_REFERENCE = re.compile(rb'(?:\b(?:see|cf\.?|citing|amended by)|[\[(]|\b(?:public|private) law [\d\x80-\xff,;:.\- ]+|\bstat\. [\dab]+(?:[;,]| (?:and|or)))\s*$', re.I)
_DATE = re.compile(rb'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)(?: +\d{1,2},)? *$', re.I)


_SUFFIX = re.compile(rb'[a-z](?:[.,;:)\]]| (?:as amended|et seq\.)|$)', re.I)
_INITIAL = re.compile(rb'[A-Z]\. *[A-Z]')
_AMENDMENT = re.compile(rb' +(?:deleting|inserting|striking|adding)\b', re.I)
_CONGRESS = re.compile(rb' +[A-Z][a-z-]+ Congress\b')
_CODE_SUFFIX = re.compile(rb'U\. *S\. *C\. *(?:\d+[a-z]?\xe2\x80\x93)? *$')
_DAY = re.compile(rb', +(?:18|19)\d\d')
_YEAR = re.compile(rb'\byear +$', re.I)


def _printed(A, a, m, volume):
    """Pre-capitals volumes print 'Stat.' on running pages AND references.
    In these editions a bare same-volume imprint splits words, lines, even
    numbers. Elsewhere require a word break for the ambiguous mixed case.
    """
    left = A[max(0, a-80):a]
    right = A[m.end():m.end()+36]
    alpha = right[:1].isalpha()
    if b'STAT.' in m[0]:
        return not (_CITE.search(left) and not alpha and len(m[2]) <= 4)
    if m[3] and len(m[2]) <= 4 or _JOINT.match(right):
        return False
    if _SUFFIX.match(right) and not _TRAILING_VOL.match(right):
        # A new initial or the interrupted number of a code section;
        # neither a suffix in the page citation nor part of the page.
        return bool(_INITIAL.match(right) and not _CITE.search(left) or
                    len(m[2]) > 4 and _CODE_SUFFIX.search(left))
    if left[-1:].isalpha() or alpha:
        return bool(left[-1:].isalpha() or not _CITE.search(left) or right.startswith(b'that '))
    # In the split editions before v52 (including the volume of code
    # amendments) and from v89 onwards Stat. usually introduces a citation.
    if not 52 <= volume <= 88:
        return False
    if _REFERENCE.search(left):
        return bool(_CONGRESS.match(right) or _AMENDMENT.match(right) or
                    len(m[2]) > 4 and _USC.match(right))
    if len(m[2]) > 4 or _DATE.search(left) and _DAY.match(right):
        return True
    return not (right.startswith((b'.', b';', b')', b',', b']', b' et seq.')) or
                re.search(rb'\b(?:under|in) +$', left, re.I) and
                re.match(rb' of (?:this|that|the|such) (?:Act|section)\b', right))


def _continues(A, a, m, peers):
    """Reserve a day or year, or the volume of an adjacent reference."""
    digits = m[2]
    right = A[m.end():m.end()+30]
    if _TRAILING_VOL.match(right) and len(digits) >= 3:
        return digits[:-2]
    left = A[max(0, a-25):a]
    if _DATE.search(left) or _YEAR.search(left):
        if len(digits) > 4 and digits[-4:-2] == b'19':
            return digits[:-4]
        if _DAY.match(right) and len(digits) > 1:
            return digits[:-2] if len(digits) >= 6 and 10 <= int(digits[-2:]) <= 31 else digits[:-1]
    # The next section number may be glued to the page. Adjacent
    # pages usually occur in separate members of the same act.
    if len(digits) > 4 or len(digits) == 4 and int(digits) > 2500:
        widths = [j for j in range(1, min(len(digits), 5))
                  if any(int(digits[:j])+k in peers for k in (-2, -1, 1, 2))]
        if len(widths) == 1:
            return digits[:widths[0]]
    return digits


def _width(digits, adjacent, maxwidth, usc):
    if len(digits) <= maxwidth and not usc:
        return len(digits)
    widths = range(1, min(len(digits), maxwidth) + 1)
    for neighbour in adjacent:
        if neighbour:
            for i in widths:
                if abs(int(digits[:i]) - neighbour) <= 1:
                    return i
    if usc:
        for i in (2, 1):
            if len(digits) > i and digits[-i] != 48 and int(digits[-i:]) <= 54:
                return min(len(digits) - i, maxwidth)
    return min(len(digits), maxwidth)


_MARGINAL = re.compile(rb'\.?\s+(?:\d{1,3} +(?:Stat\.|U\. *S\. *C\.)|D\. *C\. *Code\b)')
_LAW_END = re.compile(rb'\b(?:Public|Private) Law \d+\.$')
_LIST = re.compile(rb', +\([ivx]+\) ')


def _interruption(A, a, m, peers):
    """A run of three imprints corroborates otherwise ambiguous breaks:
    a marginal citation displaced into another, a title after a sentence,
    or punctuation separated from a quoted name or list item.
    """
    if not peers or m[3] or len(m[2]) > 4 or b'Stat.' not in m[0]:
        return False
    p = int(m[2])
    if p-1 not in peers or p+1 not in peers:
        return False
    left, right = A[max(0, a-80):a], A[m.end():m.end()+36]
    if _CITE.search(left):
        return False
    return bool(_MARGINAL.match(right) or
                _LAW_END.search(left) and re.match(rb' +[A-Z][a-z]', right) or
                _LIST.match(right) and not _REFERENCE.search(left))


def _hits(A, v, peers=()):
    for m in _STAT.finditer(A):
        a = m.start()
        # A short volume can itself be glued onto a preceding number.
        if v and m[1].endswith(str(v).encode()) and (
                int(m[1]) != v or A[a-1:a].isdigit()):
            # Preserve an adjoining number; a complete volume in a citation
            # is not the current volume just because its last digits match.
            if b'STAT.' in m[0] or A[a-1:a].isdigit() or int(m[1]) == v:
                a += len(m[1]) - len(str(v))
        volume = int(A[a:m.end(1)])
        if (volume == v or b'STAT.' in m[0]) and (
                _printed(A, a, m, volume) or _interruption(A, a, m, peers)):
            yield a, volume, m


def _series(texts, v):
    """A folder may be filed under the wrong volume. Only accept an
    alternate printed volume evidenced by consecutive pages, not a cite.
    """
    pages = defaultdict(set)
    for _, A, _ in texts:
        if b'STAT.' in A:
            for _, volume, m in _hits(A, v):
                if b'STAT.' in m[0] and 0 < v - volume <= 5:
                    pages[volume].add((int(m[2][:6]), int((m[3] or b'0')[:4])))
    return {vol for vol, numbers in pages.items() if any(
        (p+1, q) in numbers or (p, q+1) in numbers for p, q in numbers)}


_ARTICLE_GAP = re.compile(rb'\b(?:[a-z]{3,}ing (?:in|to|by|for|on) the|such an?) +$')
_OBJECT_GAP = re.compile(rb'\b[a-z]{4,}(?:ts|ds|es) +$')


def _displaced(A, a, m, v, volume):
    """A single imprint in a neighbouring folder lacks a page sequence.
    Require a break between a determiner and its noun, or a verb and its
    object. Do not infer a displaced page from volume proximity alone.
    """
    if not v or volume != v-1 or b'STAT.' not in m[0] or m[3] or len(m[2]) > 4:
        return False
    left = A[max(0, a-56):a]
    right = A[m.end():m.end()+25]
    return bool(_ARTICLE_GAP.search(left) and re.match(rb' +[A-Za-z]', right) or
                _OBJECT_GAP.search(left) and re.match(rb' +an? +[a-z]', right))


def statutes(A, v, allowed, peers=()):
    if b'stat.' not in A.lower():
        return
    wrapped = {m.start()+len(b'[[Page '): m.span() for m in _WRAPPED.finditer(A)}
    yield from wrapped.values()
    hits = [(a, m) for a, volume, m in _hits(A, v, peers) if a not in wrapped
            and (volume in allowed or _displaced(A, a, m, v, volume))]
    for i, (start, m) in enumerate(hits):
        # Supplement pages add a short en-dash suffix. When a section
        # number intervenes, its dash does not belong to the folio.
        group = 3 if m[3] and len(m[2]) <= 4 else 2
        width = 3 if group == 3 else 4
        near = [int(n[group]) for _, n in hits[max(i-1, 0):i] + hits[i+1:i+2]
                if n[group] and len(n[group]) <= width]
        digits = _continues(A, start, m, peers) if group == 2 and b'STAT.' not in m[0] else m[group]
        # Once an adjacent page resolves the join, a following code
        # abbreviation must not subtract the title number a second time.
        size = (len(digits) if len(digits) < len(m[group]) else
                _width(digits, near, width, _USC.match(A, m.end(group))))
        end = m.start(group) + size
        yield start, end


def separate(T, root, unit, act, texts, positions):
    """Insert folios before role segmentation. Split a leaf (e.g. title or
    contents note) into siblings; in body words insert children instead.
    Reorder and re-key by occurrence path, never by possibly repeated SHA.
    """
    if unit not in ('2:us-sal-split', '2:us-pl-split') and not (unit.startswith('l:us-') and unit.endswith('-spokane')):
        return
    v = None
    allowed = set()
    if volume := _VOLUME.search(act):
        v = int(volume[1])
        allowed = {v} | _series(texts, v)
    elif unit == '2:us-pl-split' and act.startswith('public-laws/119/'):
        allowed = {139, 140}
    peers = set()
    if v and 52 <= v <= 88:
        peers = {int(m[2]) for _, A, _ in texts for m in _STAT.finditer(A)
                 if int(m[1]) == v and len(m[2]) <= 4 and not m[3]}
    cuts = {}
    for name, A, th in texts:
        spans = sorted(municipal(A) if unit.endswith('-spokane') else statutes(A, v, allowed, peers))
        if spans:
            cuts[positions[name]] = (A, spans, name)
    if not cuts:
        return
    kids = defaultdict(list)
    for n in T.nodes[1:]:
        kids[n['parent_key']].append(n)
    T.nodes = [root]
    T.nxt = {None: 1}

    def copy(n, parent, a, b):
        omit = {'_p', 'node_key', 'parent_key', 'ord', 'segments', 'kind', 'tree_id'}
        fields = {k: v for k, v in n.items() if k not in omit}
        return T.add(n['kind'], parent, n['segments'][0][0], a, b, **fields)

    def write(n, parent, pos):
        th, a, b, _ = n['segments'][0]
        children = kids.get(n['node_key'], ())
        A, pages, name = cuts.get(pos, (None, [], None))
        hits = pages[bisect_left(pages, (a,)):bisect_left(pages, (b,))]
        hits = [(x, y) for x, y in hits if y <= b]

        def page(p, x, y):
            T.add('furniture', p, th, x, y, ord_source='contents_list' if p is root else 'file_order',
                  ext=dict(member=pos, file=name, role='running_page'))

        if hits and not children and (n['kind'] != 'provision' or hits == [(a, b)]):
            for x, y in hits:
                if A[a:x].strip():
                    copy(n, parent, a, x)
                page(parent, x, y)
                a = y
            if A[a:b].strip():
                copy(n, parent, a, b)
            return
        new = copy(n, parent, a, b)
        j = 0
        for child in children:
            _, s, e, _ = child['segments'][0]
            while j < len(hits) and hits[j][1] <= s:
                page(new, *hits[j])
                j += 1
            write(child, new, pos)
            while j < len(hits) and hits[j][0] < e:
                j += 1
        for span in hits[j:]:
            page(new, *span)

    for n in kids[root['node_key']]:
        write(n, root, n.get('ext', {}).get('member'))
