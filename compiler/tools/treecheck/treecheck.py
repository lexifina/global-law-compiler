#!/usr/bin/env python3
"""Three checks on parsed laws and decisions (syntax trees). A hit is a lead for a reader, not a confirmed error.

  numbering  a number skipped or printed twice among the parts of one list
  unread     numbered lines of the source text that the tree does not hold as numbered parts
  refs       every marked cross-reference, resolved against the trees given

PATH is a saved tree (.json, .json.gz), a bundle folder (tables/ and blobs/), legislation.gov.uk XML (.xml, .xml.gz),
or a folder of these. One line per hit: file, kind, place, words (tab-separated); counts go to standard error.
Exit status: 0 no hit, 1 hits, 2 nothing to check.
"""
import argparse
import collections
import gzip
import json
import re
import sys
from pathlib import Path
from unittest.mock import patch

ROMAN = dict(i=1, v=5, x=10, l=50)
LABEL = re.compile(r'((?:.*[\W_])?)(?:(\d{1,4})([A-Za-z]{0,2}|[⁰¹²³⁴-⁹]+)|([A-Za-z]{1,6}))[ºª]?(\W*)')
JOINED = re.compile(r'\s*(?:&|,|–|\band\b|\bto\b)\s*')
LINE = re.compile(r'[ \t]*(\(?(?:\d{1,3}|[IVX]{1,5}|[A-Za-z])(?:[.)]|[ ]?[-–])(?=\s*[^\W\d]))')
UK_ID = re.compile(rb'DocumentURI="https?://www\.legislation\.gov\.uk/(?:id/)?([a-z]+/(?:[A-Z]\w*/)?[\w-]+/\d+)')
PINPOINT = re.compile(r'(?i)\b(section|regulation|article|rule|schedule)\s+(\d+)(?:\(\w+\))*\s+(?:of|to)\s+(?:the\s+)?$')


class Tree:
    """One tree: its nodes in reading order, the texts they point into (blob: hash -> bytes) and its references."""

    def __init__(self, name, rows, blob, refs=(), work=None):
        self.name, self.blob, self.refs, self.work = name, blob, refs, work
        self.by, self.kids, self.nodes = {r['node_key']: r for r in rows}, collections.defaultdict(list), []
        for r in sorted(rows, key=lambda r: r['ord']):
            self.kids[r.get('parent_key')].append(r)
        todo = self.kids[None][::-1]
        while todo:
            self.nodes.append(todo.pop())
            todo += self.kids[self.nodes[-1]['node_key']][::-1]

    def above(self, r):
        while r := self.by.get(r.get('parent_key')):
            yield r

    def words(self, r):
        h, a, b = r['segments'][0][:3]
        return ' '.join(self.blob(h)[a:b].decode('utf-8', 'replace').split())[:90]


def read(path):
    return gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes()


def load(paths):
    """Yield every tree under the paths. UK files are parsed last and together, so that they resolve each other."""
    uk = {}
    for f in (f for p in map(Path, paths) for f in (sorted(p.rglob('*')) if p.is_dir() else [p])):
        if f.name.endswith(('.xml', '.xml.gz')):
            if m := UK_ID.search(read(f)[:4000]):
                uk.setdefault(m[1].decode(), f)
        elif f.parent.name == 'tables' and f.name.startswith('node.jsonl'):
            yield from bundle(f.parent)
        elif f.name.endswith(('.json', '.json.gz')):
            d = json.loads(read(f))
            if isinstance(d, dict) and 'rows' in d and 'texts' in d:
                yield Tree(f.name, d['rows'], {k: v.encode() for k, v in d['texts'].items()}.__getitem__)
    if uk:
        sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
        from compiler.frontends.clml import adapter
        from compiler.ids import keys
        with patch('compiler.ids.canon.check_runtime'):                           # keys only link nodes here: any Python does
            for i, f in uk.items():
                out, row = {}, dict(id=i, version='', holding='', path=f.name, original_url='')
                adapter.emit(out, row, read(f), set(uk), keys, '')
                yield Tree(f.name, out['node'], out['_blobs'].__getitem__, out.get('reference', ()), adapter.work_of(i))


def bundle(tables):
    def rows(name):
        return (json.loads(line) for f in tables.glob(name + '.jsonl*') for line in read(f).splitlines())
    nodes, refs, home = collections.defaultdict(list), collections.defaultdict(list), {}
    for r in rows('node'):
        nodes[r['tree_id']].append(r)
        home[r['node_key']] = r['tree_id']
    for r in rows('reference'):
        refs[home.get(r['from_key'])].append(r)
    work = {r['tree_id']: r.get('work') for r in rows('tree')}
    for t, rs in nodes.items():
        yield Tree(work.get(t) or t, rs, lambda h: (tables.parent / 'blobs' / h).read_bytes(), refs[t], work.get(t))


def number(label):
    """'Art. 5a.' -> ('art. #.', [('#', 5, 'a')]); 'i)' reads as roman 1 or letter 9; None when not a number."""
    m = LABEL.fullmatch((label or '').strip())
    if not m:
        return None
    before, digits, inserted, letters, after = m.groups()
    style = before.lower() + '%s' + (re.sub('[–—]', '-', after.strip()) or '.')
    if digits:
        return style % '#', [('#', int(digits), inserted)]
    s, out = letters.lower(), []
    if set(s) <= set(ROMAN):
        v = [ROMAN[c] for c in s]
        out.append(('roman', sum(-a if a < b else a for a, b in zip(v, v[1:] + [0])), ''))
    if len(s) == 1:
        out.append(('letter', ord(s) - 96, ''))
    return (style % ('A' if letters.isupper() else 'a'), out) if out else None


def lists(tree):
    """Numbered parts by list and style: articles run through the whole body, other parts within their parent."""
    out = collections.defaultdict(list)
    for r in tree.nodes:
        above = list(tree.above(r))
        kinds = {a['kind'] for a in above}
        if not above or 'quote' in kinds:
            continue
        home = above[-1] if r['kind'] == 'provision' and not kinds & {'annex', 'table'} else above[0]
        for label in JOINED.split(r.get('label_raw') or ''):                      # '12 & 13' holds both numbers
            if found := number(label):
                out[home['node_key'], found[0]].append((found[1], r))
    return out.values()


def runs(items):
    """Split one list where the kind of number changes, where it returns to 1 and where a letter could be roman."""
    out = []
    for nums, item in items:
        kind, last = out[-1][-1][0][:2] if out else (None, 0)
        same = nums[0][1] != 1                                                    # an 'i' after an 'i' opens a new list
        n = next((x for x in nums if x[0] == kind and (x[1] == last + 1 or same and x[1] == last)), nums[0])
        if n[0] != kind or n[1] == 1 != last or len(nums) > 1 and n[1] not in (last, last + 1):
            out.append([])
        out[-1].append((n, item))
    return out


def lines(tree):
    """(text hash, offset, style, readings, mark, line) for each line of the source text that opens with a number."""
    spans = {}
    for r in tree.nodes:
        for h, a, b, *_ in r['segments']:
            lo, hi = spans.get(h, (a, b))
            spans[h] = min(a, lo), max(b, hi)
    for h, (at, end) in spans.items():
        for raw in tree.blob(h)[at:end].split(b'\n'):
            line = raw.decode('utf-8', 'replace')
            if (m := LINE.match(line)) and (found := number(m[1])):
                yield h, at + len(raw) - len(raw.lstrip()), *found, m[1], ' '.join(line.split())[:90]
            at += len(raw) + 1


def numbering(tree):
    """(kind, place, words) for each number skipped or printed twice inside an otherwise regular run."""
    hits, printed = [], list(lines(tree))
    for run in (run for items in lists(tree) for run in runs(items) if len(run) > 2):
        amended = any(n[2] for n, _ in run)                                       # 5a: skipped ones may be repealed
        for i in range(1, len(run)):
            ((kind, n, ins), r), ((_, p, pins), q) = run[i], run[i - 1]
            steady = (i < 2 or 0 <= p - run[i - 2][0][1] <= 1) and (i + 1 == len(run) or 0 <= run[i + 1][0][1] - n <= 1)
            if not steady or r is q or n == 1:
                continue
            place = '%s after %s' % (r['label_raw'], q['label_raw'])
            if (n, ins) == (p, pins):
                inner = next(filter(None, (number(k.get('label_raw')) for k in tree.kids[r['node_key']])), None)
                if not inner or inner[1][0][1] == 1:                              # '3(b)' after '3(a)' is no repeat
                    hits.append(('twice', place, tree.words(r)))
            elif p + 1 < n < p + 5 and not amended:
                if kind == 'letter' and n == p + 2 and chr(p + 97) in 'ijlo':     # letters that lists often leave out
                    continue
                (h, lo), (_, hi) = q['segments'][0][:2], r['segments'][0][:2]
                if any(x[0] == h and lo < x[1] < hi and any(p < v[1] < n for v in x[3]) for x in printed):
                    place += ' (the text prints it, the tree lacks it)'
                hits.append(('skipped', place, tree.words(r)))
    return hits if sum(h[0] == 'skipped' for h in hits) < 4 else []               # more: the text prints extracts


def unread(tree):
    """(kind, place, words) for each run of three or more numbers at line starts of which some open no numbered part."""
    held = {tuple(r['segments'][0][:2]) for r in tree.nodes if r.get('label_raw')}
    done, going = [], {}
    for h, at, style, nums, mark, line in lines(tree):
        run = going.get((h, style))
        n = next((x for x in nums if run and x[:2] == (run[-1][0][0], run[-1][0][1] + 1)), None)
        if not n:
            run = going[h, style] = []
            done.append(run)
        run.append((n or nums[0], (h, at) in held, mark, line))
    for run in done:
        lost = [x for x in run if not x[1]]
        if len(run) > 2 and lost:
            of = '' if len(lost) == len(run) else ' of ' + ' '.join(x[2] for x in run)
            yield 'unread', ' '.join(x[2] for x in lost) + of, lost[0][3]


def parts(tree):
    """The numbered provisions of the body ('5a') and the schedules ('schedule 2'; an unnumbered one is schedule 1)."""
    out = set()
    for r in tree.nodes:
        kinds, label = {a['kind'] for a in tree.above(r)}, re.findall(r'\w+', (r.get('label_raw') or '').lower())
        if label and r['kind'] == 'provision' and not kinds & {'annex', 'quote'}:
            out.add(label[-1])
        elif label and r['kind'] == 'annex' and 'quote' not in kinds:
            found = number(label[-1]) if len(label) > 1 else None
            out.add('schedule %s%s' % found[1][0][1:] if found else 'schedule 1')
    return out


def refs(trees):
    """(file, outcome, target, words) for each reference; 'section 5 of the X Act' is looked up in the X Act's tree."""
    held = {t.work: parts(t) for t in trees if t.work}
    for t in trees:
        for r in t.refs:
            h, a, b = r['span'][:3]
            before = ' '.join(t.blob(h)[max(0, a - 80):a].decode('utf-8', 'ignore').split()) + ' '
            words = ' '.join(before.split()[-7:] + t.blob(h)[a:b].decode('utf-8', 'replace').split())
            work, was, m = r.get('target_instrument'), r.get('resolution'), PINPOINT.search(before)
            if m and work in held and work != t.work and m[2] not in {p.split()[-1] for p in held[work]
                                                                    if (' ' in p) == (m[1].lower() == 'schedule')}:
                yield t.name, 'missing', '%s %s of %s' % (m[1].lower(), m[2], work), words
            elif was == 'not_found' and re.search(r'[a-z]-\d', r.get('ref') or ''):      # 'p00022' names no part
                yield t.name, 'missing', r['ref'], words
            elif work in held or was == 'self':
                yield t.name, 'resolved', work, words
            else:
                yield t.name, 'not held' if work or was == 'not_held' else 'unclear', work or r.get('uri'), words


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('check', choices=('numbering', 'unread', 'refs'))
    ap.add_argument('path', nargs='+')
    ap.add_argument('--all', action='store_true', help='refs: print every reference, not only the missing ones')
    a = ap.parse_args(argv)
    trees = list(load(a.path))
    if a.check == 'refs':
        rows = list(refs(trees))
    else:
        rows = [(t.name, *hit) for t in trees for hit in (numbering if a.check == 'numbering' else unread)(t)]
    hits = [r for r in rows if a.check != 'refs' or r[1] == 'missing']
    for r in rows if a.all else hits:
        print(*r, sep='\t')
    count = collections.Counter(r[1] for r in rows)
    print('%d trees' % len(trees), *('%d %s' % (n, k) for k, n in sorted(count.items())), sep=', ', file=sys.stderr)
    return 1 if hits else 0 if trees and (rows or a.check != 'refs') else 2


if __name__ == '__main__':
    sys.exit(main())
