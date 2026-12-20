"""Differential lint: a tree (or the trees of one act) against the flat index rows of that act.

Read only.  Each disagreement is classified:
  parser_bug           the tree is wrong (the index and the source file agree, the tree differs)
  index_bug            the flat index is wrong (the tree follows the source file, the index differs)
  candidate_law_fault  both sides agree and the numbering itself is irregular (gap, duplicate, order)
  not_comparable       one side carries no data for the check
"""
import re

NUMRX = re.compile(r'(\d+)([a-z]{0,3})$', re.I)


def num(label):
    """'5', 'Art. 5a.', 'sec:12', 'file:pt-003.md', 'SEC. 2.' -> (5, 'a') or None."""
    if label is None:
        return None
    s = str(label).strip().rstrip('.').strip()
    s = re.sub(r'\.md$', '', s)
    s = re.sub(r'-dup-\d+$', '', s)
    m = NUMRX.search(s)
    if not m:
        return None
    return int(m.group(1)), m.group(2).lower()


def runs(labels, restart=False):
    """Split a sequence of labels into numbered runs.  restart=True: a '1' starts a new run
    (flat index rows whose numbering restarts per schedule)."""
    out, cur = [], []
    for lab in labels:
        n = num(lab)
        if n is None:
            continue
        if restart and cur and n == (1, ''):
            out.append(cur)
            cur = []
        cur.append(n)
    if cur:
        out.append(cur)
    return out


def continuity(labels, restart=False):
    """-> dict kind -> list of findings: gap (missing integers), duplicate, out_of_order."""
    f = {'gap': [], 'duplicate': [], 'out_of_order': []}
    for r in runs(labels, restart):
        seen = set()
        for i, n in enumerate(r):
            if n in seen:
                f['duplicate'].append(fmt(n))
            seen.add(n)
            if i and n < r[i - 1]:
                f['out_of_order'].append('%d%s after %d%s' % (n + r[i - 1]))
        ints = sorted({n[0] for n in r})
        if ints:
            missing = sorted(set(range(ints[0], ints[-1] + 1)) - set(ints))
            if len(missing) <= 50:
                f['gap'] += [str(m) for m in missing]
            else:
                f['gap'].append('%d..%d (%d missing)' % (missing[0], missing[-1], len(missing)))
    return f


def agree(tree_f, idx_f):
    """Compare continuity findings of both sides -> list of (class, kind, value)."""
    out = []
    for kind in ('gap', 'duplicate', 'out_of_order'):
        t, i = set(tree_f[kind]), set(idx_f[kind])
        for v in sorted(t & i):
            out.append(('candidate_law_fault', 'numbering_' + kind, v))
        for v in sorted(t - i):
            out.append(('parser_bug', 'tree_only_' + kind, v))
        for v in sorted(i - t):
            out.append(('index_bug', 'index_only_' + kind, v))
    return out


def norm_title(s):
    return re.sub(r'\s+', ' ', (s or '')).strip().rstrip('.').casefold()


def compare_title(tree_title, idx_title):
    if not tree_title or not idx_title:
        return None if not (tree_title or idx_title) else ('not_comparable', 'title_one_side', tree_title or idx_title)
    if norm_title(tree_title) == norm_title(idx_title):
        return None
    a, b = norm_title(tree_title), norm_title(idx_title)
    if a.startswith(b) or b.startswith(a):
        return ('index_bug' if len(a) > len(b) else 'parser_bug', 'title_truncated', '%s | %s' % (tree_title[:120], idx_title[:120]))
    return ('parser_bug', 'title_differs', '%s | %s' % (tree_title[:120], idx_title[:120]))


def compare_keys(tree_keys, idx_keys):
    """Provision identity sets (file basenames or index paths). -> findings."""
    t, i = set(tree_keys), set(idx_keys)
    out = [('parser_bug', 'provision_missing_in_tree', k) for k in sorted(i - t)]
    out += [('index_bug', 'provision_missing_in_index', k) for k in sorted(t - i)]
    return out


# ---- refinements (run 1, after inspecting examples) ----
CN = {'零': 0, '〇': 0, '○': 0, '一': 1, '二': 2, '两': 2, '三': 3, '四': 4, '五': 5, '六': 6,
      '七': 7, '八': 8, '九': 9}
CNU = {'十': 10, '百': 100, '千': 1000}
SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
FILERX = re.compile(r'^([a-z]+)-(\d+)(?:-(?!dup-)([a-z]{1,3}))?(?:-(\d+))?(?:-dup-(\d+))?\.md$')


def cn_int(s):
    """Chinese numeral (第二十八条 -> 28); None when not a numeral."""
    m = re.search(r'第([零〇○一二两三四五六七八九十百千]+)条', s or '')
    if not m:
        return None
    total, cur = 0, 0
    for ch in m.group(1):
        if ch in CN:
            cur = cur * 10 + CN[ch] if ch in '零〇○' or cur else CN[ch]
        else:
            total += (cur or 1) * CNU[ch]
            cur = 0
    return total + cur


def label_num(label):
    """Tree label -> (int, suffix) or None: 'Article 5a', 'Artículo 1º', '2.', '第二十八条', '39²'."""
    if label is None:
        return None
    n = cn_int(label)
    if n is not None:
        return (n, '')
    s = str(label).strip()
    m = re.search(r'(\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', s)
    if m:
        return (int(m.group(1)), '^%03d' % int(m.group(2).translate(SUP)))
    s = s.replace('º', '').replace('°', '').replace('o.', '')
    s = re.sub(r'\b(punkts|pants|bis|ter)\b', '', s).strip().rstrip('.').strip()
    m = re.match(r'^(?:[^\d]{0,24}?)(\d+)\s*([a-z]{0,3})\b', s, re.I)
    return (int(m.group(1)), m.group(2).lower()) if m else None


def file_key(base):
    """'art-001-2.md' -> ('art', run '2', (1, '')); 'art-039-a.md' -> ('art', '', (39, 'a'));
    'pt-003-dup-2.md' -> ('pt', 'dup2', (3, '')); other names -> None."""
    m = FILERX.match(base or '')
    if not m:
        return None
    pfx, n, suf, run, dup = m.groups()
    r = (run or '') + ('dup' + dup if dup else '')
    return pfx, r, (int(n), (suf or ''))


def fmt(n):
    """(39, '^004') -> '39^4' (superscript suffix padded only for ordering)."""
    return '%d%s' % (n[0], re.sub(r'\^0*(\d)', r'^\1', n[1]))


def _lastmiss(ints):
    for x, y in zip(reversed(ints[:-1]), reversed(ints[1:])):
        if y - x > 1:
            return y - 1
    return ints[-1]


def seq_findings(nums):
    """Continuity of one run of (int, suffix) -> {'gap','duplicate','out_of_order'}."""
    f = {'gap': [], 'duplicate': [], 'out_of_order': []}
    seen = set()
    for i, n in enumerate(nums):
        if n in seen:
            f['duplicate'].append(fmt(n))
        seen.add(n)
        if i and n < nums[i - 1]:
            f['out_of_order'].append('%s after %s' % (fmt(n), fmt(nums[i - 1])))
    ints = sorted({n[0] for n in nums})
    if ints:
        # walk consecutive numbers instead of materialising the range (labels such as 2,000,000 occur)
        miss, total = [], 0
        for x, y in zip(ints, ints[1:]):
            if y - x > 1:
                total += y - x - 1
                if len(miss) <= 50:
                    miss.extend(range(x + 1, min(y, x + 52)))
        if total:
            f['gap'] = [str(m) for m in miss[:total]] if total <= 50 else ['%d..%d (%d missing)' % (miss[0], _lastmiss(ints), total)]
    return f


def gap_intervals(nums):
    """missing integers of one run as closed intervals [(a, b), ...]."""
    ints = sorted({n[0] for n in nums})
    return [(x + 1, y - 1) for x, y in zip(ints, ints[1:]) if y - x > 1]


def iv_and(A, B):
    out, i, j = [], 0, 0
    while i < len(A) and j < len(B):
        lo, hi = max(A[i][0], B[j][0]), min(A[i][1], B[j][1])
        if lo <= hi:
            out.append((lo, hi))
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return out


def iv_sub(A, B):
    out = []
    for a, b in A:
        cur = a
        for c, d in B:
            if d < cur or c > b:
                continue
            if c > cur:
                out.append((cur, c - 1))
            cur = max(cur, d + 1)
            if cur > b:
                break
        if cur <= b:
            out.append((cur, b))
    return out


def iv_fmt(ivs):
    """single numbers when the total is at most 50 (as seq_findings), else one range per interval."""
    total = sum(b - a + 1 for a, b in ivs)
    if total <= 50:
        return [str(x) for a, b in ivs for x in range(a, b + 1)]
    return ['%d' % a if a == b else '%d..%d (%d missing)' % (a, b, b - a + 1) for a, b in ivs]


def agree_runs(tree_nums, idx_nums):
    """Both sides as sequences for ONE numbering run.  Gaps found on both sides are candidate
    law faults only when both runs are otherwise clean (no duplicate, no disorder); duplicates
    and disorder found on both sides are 'not_comparable' (several numbering runs merged)."""
    t, i = seq_findings(tree_nums), seq_findings(idx_nums)
    clean = not (t['duplicate'] or t['out_of_order'] or i['duplicate'] or i['out_of_order'])
    out = []
    # gaps are compared as sets of missing numbers (intervals), never as range strings:
    # '11..372' against '11..371' is one shared gap 11..371 plus one tree-only number (FLAG-60120)
    ga, gb = gap_intervals(tree_nums), gap_intervals(idx_nums)
    for v in iv_fmt(iv_and(ga, gb)):
        out.append(('candidate_law_fault', 'numbering_gap', v) if clean else ('not_comparable', 'both_sides_gap', v))
    for v in iv_fmt(iv_sub(ga, gb)):
        out.append(('parser_bug', 'tree_only_gap', v))
    for v in iv_fmt(iv_sub(gb, ga)):
        out.append(('index_bug', 'index_only_gap', v))
    for kind in ('duplicate', 'out_of_order'):
        a, b = set(t[kind]), set(i[kind])
        for v in sorted(a & b):
            if kind == 'gap' and clean:
                out.append(('candidate_law_fault', 'numbering_gap', v))
            else:
                out.append(('not_comparable', 'both_sides_' + kind, v))
        for v in sorted(a - b):
            out.append(('parser_bug', 'tree_only_' + kind, v))
        for v in sorted(b - a):
            out.append(('index_bug', 'index_only_' + kind, v))
    return out
