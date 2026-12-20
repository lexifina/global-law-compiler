"""B1 for the judgment manifestations of the Cellar holding, not the parallel deposit.

Use b1.py steps with --stage <folder containing metadata.jsonl and texts/>.
"""
import gzip
import hashlib
import json
import os
from pathlib import Path
import random
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT/'compiler/tests'), str(ROOT/'compiler/frontends')]
from courts_repo import b1 as B, rules_cellar as C, countscan

HELD = Path('/data/lint')/C.HOLDING
UNITS = r'(?:points?|paragraphs?|paragraphes?|articles?|sections?|parties|parts?)\b'
SELF = re.compile(r'\b(?:(?:this|the present) judgment (?:contains|includes|comprises|consists of|has)|'
                  r'(?:le présent|cet) arrêt (?:comporte|comprend|contient|se compose de|compte)) '
                  r'(?:(?:a total of|un total de) )?(?:\w+[ -]){1,3}'+UNITS, re.I)
LOOSE = re.compile(r'\b(?:total (?:of|de)|consists of|contains|comprises|comporte|comprend|contient|'
                   r'se compose de|compte) (?:\d+|\w+-\w+) '+UNITS, re.I)


def classify(data):
    s = ' '.join(data.decode().split())
    direct = SELF.findall(s)
    loose = LOOSE.findall(s)
    return dict(cls='declared' if direct else ('unknown' if loose else 'proven_none'),
                keys=[], count_keys=[], self=direct[:5], loose=loose[:5])


# Registered text digests (not CELEX numbers). A new rendering needs a fresh reading.
COUNT_BY_SHA = {
    '616f5359610dbe516738ddb4f750834735a3654bd18430fa4ae1e439732b0e4e':
        'sections of Chapter II of the cited regulation (Jurisdiction)',
    '27d8b9682c2632a0094cef7ae1a86ced7162d76bdc76eb103bb7219457bd142c':
        'articles of the contested directive',
    '370813969f3a037eecb22cf5ad0db0147e3dd390c1b5344f2969947f57f97e12':
        'total articles of that directive',
}


def screen(items, reviewed=COUNT_BY_SHA):
    ret = countscan.scan(items, classifier=classify)
    ret['method'] = ('every eligible manifestation (count_coverage=false in the metadata), '
                     'registered UTF-8 text with whitespace collapsed, EN and FR SELF and LOOSE '
                     'expressions of courts_repo/b1_cellar.py, including across page and line breaks')
    read = [dict(d, read_as=reviewed[d['sha256']]) for d in ret['unknown_ids'] if d['sha256'] in reviewed]
    remaining = [d for d in ret['unknown_ids'] if d['sha256'] not in reviewed]
    no_pattern = ret['proven_no_declaration']
    ret.update(unknown_ids=remaining, unknown=len(remaining), read_not_declaration=read,
               proven_no_declaration=no_pattern + len(read),
               proven_split=dict(no_pattern=no_pattern, read_not_declaration=len(read)))
    return ret


def inputs(stage, pin=C.PIN):
    stage = C.open_holding(stage)
    manifest = stage/'metadata.jsonl'
    data = manifest.read_bytes()
    if hashlib.sha256(data).hexdigest() != pin:
        raise ValueError('holding version differs')
    records, hashes, eclis = {}, set(), set()
    for line in data.splitlines():
        m = json.loads(line)
        if m['count_coverage'] is not False:
            raise ValueError('recheck applicability')
        r = C.prepare_row(m)
        path = stage/r['_path']
        if path.is_symlink() or B.CB.sha_file(path) != r['sha256']:
            raise ValueError('unbound source')
        key = r['court_id']+'/'+r['decision_id']
        if key in records or r['ecli'] in eclis or r['sha256'] in hashes:
            raise ValueError('duplicate decision, ECLI or source')
        hashes.add(r['sha256'])
        eclis.add(r['ecli'])
        records[key] = dict(r, _file=str(path))
    return records


def prepare(out, stage, pin=C.PIN):
    table = inputs(stage, pin)
    per = {}
    for r in table.values():
        c = r['court_id']
        per.setdefault(c, dict(eligible=0))['eligible'] += 1
    o = Path(out)
    (o/'in').mkdir(parents=True, exist_ok=True)
    seed = B.CB.SEED
    el = sorted(table)
    draw = sorted(random.Random(seed).sample(el, min(len(el), B.CB.N)))
    lines = ''.join(x+'\n' for x in el).encode()
    with gzip.GzipFile(o/'eligible.txt.gz', 'wb', mtime=0) as g:
        g.write(lines)
    (o/'sample.txt').write_text(''.join(x+'\n' for x in draw))
    (o/'seed.txt').write_text(str(seed))
    counts = {}
    pins = dict(holding=C.HOLDING, metadata_sha256=pin, metadata='metadata.jsonl')
    for c in sorted(per):
        rows = [table[i] for i in draw if table[i]['court_id'] == c]
        if not rows:
            continue
        counts[c] = len(rows)
        with gzip.GzipFile(o/'in'/(c+'.jsonl.gz'), 'wb', mtime=0) as g:
            for row in rows:
                g.write((json.dumps(row, sort_keys=True)+'\n').encode())
        info = dict(pins, court_id=c, seed=seed, sampled=len(rows), **per[c])
        (o/'in'/(c+'.pin.json')).write_text(json.dumps(info, sort_keys=True))
    meta = dict(eligible_rows=len(el), eligible_sha256_of_uncompressed=hashlib.sha256(lines).hexdigest(),
                eligible_gz_sha256=B.CB.sha_file(o/'eligible.txt.gz'), sample_sha256=B.CB.sha_file(o/'sample.txt'),
                sample=len(draw), per_court=per, pins=pins, sample_per_court=counts, courts=sorted(counts))
    (o/'prepare.json').write_text(json.dumps(meta, indent=1, sort_keys=True))
    print(json.dumps(counts))


def acquisition(b, d):
    c, key = d['decision_id'].split('/', 1)
    if C.COURTS[key[5:7]] != c:
        raise ValueError('decision court mismatch')
    t, = [t for t in b.rows('tree') if t['tree_id'] == d['tree_id']]
    ren, = [r for r in b.rows('rendition') if r['rendition_id'] == t['rendition']]
    tx, = [x for x in b.rows('text') if x['text_sha256'] == ren['text']]
    a, = [a for a in b.rows('acquisition') if a['source_sha256'] == tx['source_sha256']
          and a['acquisition_id'] == tx['acquisition'] == ren['acquisition']]
    ext = {'application/pdf': '.pdf', 'text/html': '.html'}[a['media_type']]
    if a['holding'] != C.HOLDING or a['path'] != 'texts/'+key+ext:
        raise ValueError('decision path mismatch')
    return a


def manifest(o, stage):
    pins = json.loads((Path(o)/'prepare.json').read_text())['pins']
    result = json.loads((Path(o)/'stated_scan.json').read_text())
    if (pins['metadata_sha256'] != C.PIN or result['unknown'] or result['applicable'] or
            result['scanned'] != len(inputs(stage))):
        raise ValueError('recheck source or count evidence')
    B.bundle(o, stage, eligible_method='every row in metadata.jsonl (CJ, TJ and FJ judgments), '
             'unique CELEX, ECLI and manifestation; id = '+B.ID_FORM, input_pins=pins,
             **{'stage': dict(local_copy=os.path.abspath(stage),
                             note='byte-checked against the pinned holding; paths name '+str(HELD))})


def configure():
    B.SCRIPT = 'b1_cellar.py'
    B.ID_FORM = 'cjeu-cellar-<court>/<CELEX>'
    B.SCOPE = {'parallel court deposit': 'not an input; only the Cellar manifestation is read'}
    B.CB.CORPORA = B.HELD = str(HELD)
    B.CB.COUNT_BASIS = ('not_declared: no count field or provision total of this judgment; '
                        'citations to other judgments are not totals')
    B.CB.decision_acquisition = acquisition
    B.CB.shard_commits = B.shard_commits
    B.CB.sample_coverage = B.sample_coverage


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('step', choices=['prepare', 'build', 'compare', 'planted', 'countscan', 'bundle'])
    ap.add_argument('--out', required=True)
    ap.add_argument('--dest', default='trees')
    ap.add_argument('--stage', default=str(HELD))
    ap.add_argument('--name-root')
    a = ap.parse_args()
    configure()
    o = os.path.abspath(a.out)
    B.CB.NAME_ROOT = a.name_root
    B.CB.STAGE = os.path.abspath(a.stage)
    if a.step == 'prepare':
        return prepare(o, B.CB.STAGE)
    if a.step == 'countscan':
        table = inputs(B.CB.STAGE)

        def extracted():
            for k, r in sorted(table.items()):
                rec = C.record(r['court_id'], r)
                yield k, C.text(Path(r['_file']).read_bytes(), rec['media_type'])[0]

        sc = screen(extracted())
        (Path(o)/'stated_scan.json').write_text(json.dumps(sc, sort_keys=True, indent=1))
        print({k: sc[k] for k in ('scanned', 'applicable', 'proven_no_declaration', 'unknown')})
        return
    B.CB.COURTS3 = tuple(json.loads((Path(o)/'prepare.json').read_text())['courts'])
    {'build': lambda: B.CB.build(o, a.dest), 'compare': lambda: B.compare(o),
     'planted': lambda: B.planted(o), 'bundle': lambda: manifest(o, B.CB.STAGE)}[a.step]()


if __name__ == '__main__':
    main()
