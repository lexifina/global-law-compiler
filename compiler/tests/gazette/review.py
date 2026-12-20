"""Independent source-first checks for the Gazette B1 draw.

Run: python -m compiler.tests.gazette.review SHARD FLAGS.json
The latter is a mapping of eligible id to previous verifier observations
(subclass, original span and absolute byte). Never infer success from key
turnover. This is regression evidence, not an independent verdict.
"""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re


def _owner(owners, b):
    found = [o for o in owners if o[0] <= b < o[1]]
    if len(found) != 1:
        raise ValueError(f'{b}: expected one owner, got {len(found)}')
    return found[0]


def confirm(data, owners, flag, b):
    a, e, k, r, q = _owner(owners, b)
    text = data[a:e].decode()
    ok = b == a and q != 'parse_partial'
    if flag == 'FR signature':
        nxt = e + len(data[e:]) - len(data[e:].lstrip())
        s, z, sk, _, sq = _owner(owners, nxt)
        ok &= (k == 'furniture' and text == '---' and sk == 'signature' and s == nxt
               and data[s:z].startswith(b'Fait ') and sq != 'parse_partial')
    elif flag in ('FR footnote', 'FR note'):
        ok &= (k == 'note' and r == 'publication_note'
               and bool(re.match(r'\(\d+\)' if flag == 'FR footnote' else r'Nota\b', text, re.I)))
    elif flag == 'FR annexe':
        ok &= k == 'annex' and bool(re.match(r'##+\s+Article Annexe\b', text, re.I))
    elif flag == 'FR heading':
        ok &= ((k == 'heading' and bool(re.match(r'## Article\s+\S', text))) or
               (k == 'provision' and text == '## Article'))
    elif flag == 'US false Section 410':
        ok = k == 'preamble' and a < b and q != 'parse_partial' and data[b:e].startswith(b'Section 410')
    elif flag == 'DE folio':
        ok &= k == 'furniture' and text.startswith('Bundesgesetzblatt Jahrgang ') and '\n' not in text
    elif flag == 'US heading':
        ok &= k == 'heading' and text == '## Authority and Issuance'
    else:
        raise ValueError(f'unhandled class {flag}')
    if not ok:
        raise ValueError(f'{flag} at {b}: unexpected owner {k} {a}:{e} {r} {q}')
    return k


# Find the title's agreement number independently from body offsets. No
# reliance on the adapter's matching expression, segmentation or metadata.
_AGREEMENT = re.compile(rb'bereinkommens\s+Nr\.\s*([0-9]+)\b')
_START = re.compile(rb'(?m)^[ \t]*Bekanntmachung\s+(?=\S+\s+den\s+Geltungsbereich\b)')


def notices(data, owners):
    title = _AGREEMENT.search(data.partition(b'\n')[0])
    if not title:
        return 0, 0
    starts = [(m.start()+len(m[0])-len(m[0].lstrip()), num[1]) for m in _START.finditer(data)
              if (num := _AGREEMENT.search(data, m.end(), m.end()+120))]
    if len(starts) < 2 or sum(n == title[1] for _, n in starts) != 1:
        return 0, 0
    for i, (b, n) in enumerate(starts):
        a, e, k, r, q = _owner(owners, b)
        if n == title[1]:
            if a != b or k != 'provision' or (i+1 < len(starts) and e > starts[i+1][0]):
                raise ValueError(f'{b}: wrong target notice boundary')
        elif (k, r, q) != ('note', 'adjacent_notice', 'parse_partial'):
            raise ValueError(f'{b}: unmarked neighbouring notice')
    return 1, len(starts)-1


def audit(p, flags):
    nodes = defaultdict(list)
    file = {json.loads(row)['tree_id']: json.loads(row)['eligible_id'] for row in (p/'stats.jsonl').open()}
    for row in (p/'tables/node.jsonl').open():
        n = json.loads(row)
        if n['kind'] not in ('instrument', 'division'):
            for h, a, b, *_ in n['segments']:
                nodes[file[n['tree_id']], h].append((a, b, n['kind'], n.get('ext', {}).get('role'), n['quality']))
    counts = Counter()
    for (item, h), owners in nodes.items():
        data = (p/'blobs'/h).read_bytes()
        if hashlib.sha256(data).hexdigest() != h:
            raise ValueError(f'wrong digest {h}')
        counts['blobs'] += 1
        matched, adjacent = notices(data, owners)
        counts['shared_pages'] += matched
        counts['adjacent'] += adjacent
        for f in flags.get(item, []):
            if f['span'][0] != h:
                raise ValueError(f'source change at {h}')
            kind = confirm(data, owners, f['subclass'], f['byte'])
            counts['replayed'] += 1
            counts[f['subclass'] + ': ' + kind] += 1
    if counts['replayed'] != sum(map(len, flags.values())):
        raise ValueError('not all offsets checked')
    return counts


if __name__ == '__main__':
    import sys
    print(json.dumps(audit(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text())), sort_keys=True))
