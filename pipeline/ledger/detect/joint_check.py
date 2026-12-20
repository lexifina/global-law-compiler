"""Check one joint pass contract, separate from production detector. No writes, no sampling.
Read-only; validates receipts and per-unit counts against our plans/retry/manifest.
--rows also reconciles gzip flags (read on pilot, respect resource limits).
--modules performs an isolated smoke test of CURRENT plugins, not a release.
"""
import argparse,collections,gzip,hashlib,importlib,inspect,json,re,sys
from pathlib import Path
C=collections.Counter
ROOT=Path(__file__).resolve().parent
MOD=ROOT/'modules'
MAN=ROOT/'plans/retry/manifest.json'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def schema(checks):
 import pyarrow as pa,pyarrow.compute as pc
 for k,a in checks.items():
  assert k and a['name'].strip() and a['gate'],k
  l=a['langs'];assert l=='*' or isinstance(l,list) and l and all(re.fullmatch('[a-z]{2}',s) for s in l),(k,l)
  pc.match_substring_regex(pa.array(['',None,'— Test 4']),pattern=a['gate'])

def smoke(names):
 import pyarrow as pa,pyarrow.compute as pc
 sys.path.insert(0,str(MOD))
 info={};allc={}
 for name in names:
  assert name in ('text','cross','logic','refs')
  p=MOD/(name+'.py');sha=digest(p)
  m=importlib.import_module(name)
  assert p==Path(m.__file__) and sha==digest(p)
  assert isinstance(m.VERSION,str) and m.VERSION
  assert m.CHECKS and not (m.CHECKS.keys()&allc.keys()),m.CHECKS.keys()&allc.keys()
  schema(m.CHECKS);allc.update(m.CHECKS)
  tests=0
  for lang in {'und','en','pt','ja'}.union(*(set(a['langs']) for a in m.CHECKS.values() if a['langs']!='*')):
   for t in ('','4. Article 3 — test, 10° 45′ 7″. 1 Jan. 2024','改正前の 1. 2.'):
    active={k for k,d in m.CHECKS.items() if (d['langs']=='*' or lang in d['langs']) and pc.match_substring_regex(pa.array([t]),pattern=d['gate'])[0].as_py()}
    for k,a,b,s,w in m.scan(t,lang,'acts','x','a',cc='xx',title='test',enabled=active):
     assert k in active and 0<=a<b<=len(t) and isinstance(s,int) and 0<=s<=100 and isinstance(w,str),k
    tests+=1
  info[name]=dict(sha=sha,version=m.VERSION,checks=len(m.CHECKS),calls=tests)
 print(json.dumps(dict(modules=info,distinct_checks=len(allc))))

def key(x):return x['part'],x['unit']
def counts(r,plan):
 lv=C();lang=C();admitted=set()
 for level,l,reason,n in r['counts']:
  assert n>0
  lv[level]+=n
  if not reason:lang[l]+=n;admitted.add((level,l))
 assert lv==C(plan['levels']),('levels',key(r))
 return lang,admitted

def line(x,ck,eligible):
 k=x['k'];l=x['lang'];d=ck[k];a=x['a'];b=x['b'];s=x['score'];pos=x['position'];t=x['words']
 assert (x['level'],l) in eligible and (d['langs']=='*' or l in d['langs']),('language or level',k)
 assert re.fullmatch('[0-9a-f]{24}',x['sha']) and isinstance(s,int) and 0<=s<=100,('score/hash',k)
 assert 0<=a<b and 0<=pos<=a and len(t)==min(400,b-a),('span',k)
 assert x['evidence'][pos:pos+len(t)]==t,('context',k)
 return b-a>400
def review(d,rows=False):
 p=d/'contract.json';p_hash=digest(p);c=json.loads(p.read_text());ck=c['checks'];h=c['hashes'];schema(ck)
 assert h['manifest.json']==digest(MAN),'different manifest'
 assert h['scope.re']==digest(ROOT/'scope.re'),'different policy'
 assert {'joint.py',*(k+'.py' for k in c['versions'])}<=h.keys()
 plans={key(x):x for x in json.loads(MAN.read_text())['units']}
 totals=C();seen=set();bad=C();missing=[];partial=[];reject=C();changed=[];hits=C();gated=C();excluded=C()
 expected={f's{n:04}' for n in range(c['shards'])}
 found={f.stem for ext in ('.gz','.json') for f in d.glob('s[0-9]*'+ext)}
 assert not found-expected,('extra files',sorted(found-expected)[:3])
 for prefix in sorted(expected):
  fp=d/(prefix+'.json');fg=d/(prefix+'.gz')
  if not (fp.is_file() and fg.is_file()):
   missing.append(prefix)
   if fp.is_file() or fg.is_file():partial.append(prefix)
   continue
  rec={};pairs={};wanted=C();actual=C();skip=set()
  for r in json.loads(fp.read_text()):
   u=key(r);assert u not in seen,('duplicate',u)
   plan=plans[u];seen.add(u);rec[u]=r;totals['held_plan']+=sum(plan['levels'].values())
   if 'err' in r:bad['error']+=1;skip.add(u);continue
   assert plan['sig']==r['old'] and plan['cc']==r['cc'],('plan',u)
   if r['sig']!=r['old']:changed.append(u)
   if r['diff']:bad['level_diff']+=1;skip.add(u);continue
   lang,pairs[u]=counts(r,plan)
   assert set(r['hits'])|set(r['fault'])|set(r['candidates'])<=ck.keys()
   if r['fault']:bad['fault_unit']+=1
   for lv,l,e,n in r['counts']:reject[e or 'accepted_by_runner']+=n
   for k,n in r['candidates'].items():
    ls=ck[k]['langs'];m=sum(lang.values()) if ls=='*' else sum(lang[x] for x in ls)
    assert 0<=r['fault'].get(k,0)<=n<=m,('gate count',k,u)
    gated[k]+=n
   for k,n in r['hits'].items():
    assert n>=0 and r['candidates'].get(k,0)>0,('no candidate',k,u)
    wanted[u,k]=n;hits[k]+=n
    if r['fault'].get(k) or r['sig']!=r['old']:excluded[k]+=n
  if rows:
   with gzip.open(fg,'rb') as g:
    for b in g:
     x=json.loads(b);u=key(x);r=rec[u]
     if u in skip:totals['skip_rows']+=1;continue
     assert r['cc']==x['cc'];totals['clipped']+=line(x,ck,pairs[u]);actual[u,x['k']]+=1
   assert wanted==actual,('mismatched receipt',prefix,(wanted-actual).most_common(2),(actual-wanted).most_common(2))
 assert len(seen)<=c['n'] and (missing or len(seen)==c['n'])
 assert digest(p)==p_hash
 if c['mode']=='all' and not missing:assert plans.keys()==seen
 return dict(mode=c['mode'],rows_checked=rows,contract_sha=digest(p),versions=c['versions'],changed_source_since_scan=[f for f,sha in h.items() if f==Path(f).name and (MOD/f).is_file() and sha!=digest(MOD/f)],selection_pinned='pilot.files' in h,checks=len(ck),planned=c['n'],received=len(seen),missing=len(missing),partial=len(partial),changed_units=len(changed),issues=bad,totals=totals,reported_counts=reject,candidates=sum(gated.values()),raw_flags=sum(hits.values()),quarantine_flags=sum(excluded.values()))

if __name__=='__main__':
 pa=argparse.ArgumentParser(description=__doc__);pa.add_argument('directory',type=Path,nargs='?');pa.add_argument('--rows',action='store_true');pa.add_argument('--modules',nargs='+');a=pa.parse_args()
 if a.modules:smoke(a.modules)
 else:
  if not a.directory:pa.error('pass a contract directory or --modules')
  x=review(a.directory,a.rows);print(json.dumps(x));sys.exit(2 if x['issues'] or x['missing'] or x['changed_units'] else 0)
