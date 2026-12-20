"""F1 recall: stage the located official corrections as unread flags (detector `correction-unapplied`).  Each is a
place where our held text still shows words that a published rectification notice declared wrong ("onde se lê X
deve ler-se Y").  The notice is official evidence, but nothing is counted until a reader checks that X is the
place the notice means and that the official consolidated text carries Y.  usage: unapplied.py"""
import json, hashlib, duckdb
O = '/data/lint/work/flagging/recall/out/'; P = '/data/lint/work/flagging/recall/pool/'
c = duckdb.connect(config={'threads': 2, 'memory_limit': '2GB'})
meta = {a: (u, 'primary' if pr else 'secondary', y, t) for a, u, pr, y, t in c.execute("select act_id, official_url, \"primary\", year, title from read_parquet('/data/lint/index/pt/acts.parquet')").fetchall()}
n = 0; seen = set()
with open(P + 'correction_unapplied_pt.jsonl', 'w') as fh:
    for l in open(O + 'located_pt.jsonl'):
        r = json.loads(l)
        if r.get('state') != 'located' or r['kind'] == 'unusable': continue
        k = (r['prov'], r['off'], r['x'][:200])
        if k in seen: continue
        seen.add(k)
        u, lvl, y, _ = meta.get(r['target'], (None, 'secondary', None, None))
        nt = meta.get(r['notice'], (None, None, None, r['notice']))
        key = 'f1cu:' + hashlib.sha256(f"{r['prov']}|{r['off']}|{r['x']}".encode()).hexdigest()[:32]
        fh.write(json.dumps(dict(key=key, cc='pt', level=lvl, lang='pt', act=r['target'], prov=r['prov'], part='national', unit='pt',
            kind='Other, to classify later', words=r['x'][:300], url=u,
            why=f"Official rectification {nt[3] or r['notice']} ({nt[0] or ''}) says this reads «{r['y'][:200]}»; held text still has the words it declared wrong. Kind of error corrected: {r['kind']}.",
            first=None, checked=[], found_by=['comparison'], status='flag', scope='law', observations=1.0, ambiguous=False, detector='correction-unapplied',
            version='0.1', also=[], proved_by=[], notice=r['notice'], corrected_to=r['y'][:300], corrected_kind=r['kind'], offset_normalised=r['off'], act_year=y), ensure_ascii=False) + '\n'); n += 1
print('flags', n)
