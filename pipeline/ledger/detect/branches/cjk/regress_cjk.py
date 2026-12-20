"""DET2 18 Dec 2026: regression of release 'cjk' against 'current' on real national indexes (mo zh, li de, tw zh).
Every hit of 'current' must be a hit of 'cjk' with identical fields; 'cjk' may only add hits, and only in zh/ja/ko text.
Writes /data/lint/work/det2/reg/result.json. Run in detect/ on the lint server at nice 12."""
import gzip, json, subprocess, shutil, collections as C, sys
from pathlib import Path
OUT = Path('/data/lint/work/det2/reg'); OUT.mkdir(parents=True, exist_ok=True)
def run(rel, cc):
    out = OUT / rel / cc
    if out.exists(): shutil.rmtree(out)
    r = subprocess.run(['./bin/detect', '--release', rel, '--index', '/data/lint/index/' + cc, '--cc', cc, '--unit', cc + '-det2reg', '--out', str(out)],
                       capture_output=True, text=True, timeout=1800)
    assert r.returncode == 0, r.stderr[-500:]
    hits = set(); n = 0
    for f in out.glob('*/*/hits.gz'):
        for line in gzip.open(f, 'rt'):
            m = json.loads(line); m.pop('url', None); hits.add(json.dumps(m, sort_keys=True, ensure_ascii=False))
    done = [json.loads(p.read_text()) for p in out.glob('*/*/done.json')]
    return hits, sum(d['n'] for d in done), r.stdout.strip()[-200:]
res = {}; bad = False
for cc in sys.argv[1:] or ['mo', 'li', 'tw']:
    cur, ncur, _ = run('current', cc); cjk, ncjk, _ = run('cjk', cc)
    lost = cur - cjk; added = [json.loads(x) for x in sorted(cjk - cur)]
    by = C.Counter((a['k'], a['lang'], a['rule']) for a in added)
    res[cc] = dict(provisions=[ncur, ncjk], current=len(cur), cjk=len(cjk), lost=len(lost), added=len(added),
                   added_by=[list(k) + [v] for k, v in by.items()], added_non_cjk=sum(a['lang'] not in ('zh', 'ja', 'ko') for a in added),
                   examples=[dict(k=a['k'], rule=a['rule'], words=a.get('words'), anchor=a.get('anchor')) for a in added[:6]])
    bad |= bool(lost) or res[cc]['added_non_cjk'] > 0
    print(cc, json.dumps({k: v for k, v in res[cc].items() if k != 'examples'}, ensure_ascii=False), flush=True)
(OUT / 'result.json').write_text(json.dumps(res, ensure_ascii=False, indent=1))
sys.exit(1 if bad else 0)
