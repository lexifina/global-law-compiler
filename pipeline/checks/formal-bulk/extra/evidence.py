"""Supplementary, content-addressed evidence for files rooted below a subfolder or staged directory.
Does not modify receipts or cached checks. Requires policy and full text hash; rejects changed indexes.
"""
import raw,time
from raw import *
from audit import save
version=hashlib.sha256(Path(__file__).read_bytes()+Path('raw.py').read_bytes()).hexdigest()[:18]
def folder(d,m):
 u=d['unit'];repo=m.get('corpus_repo');home=None
 if u.startswith('fr-jo-r') and repo=='france-law':home=root/'corpora'/repo/'journal-officiel'
 elif u.startswith('us-fr-r') and repo=='united-states-federal-register-law':home=root/'nat2/corpora'/repo/'federal-register'
 elif d['part']=='intl' and repo==u:home=root/'intl/stage'/repo
 return home

def guard(p):
 q=p.resolve();safe(q)
 if q.is_relative_to((root/'intl/stage').resolve()) and '.git' not in q.parts:return q
 return good(q)

def alt(d,m,row,t):
 home=folder(d,m);assert home
 return source(d,dict(m,landing_source=str(home)),row,t)
raw.source=alt;raw.good=guard
qa=Path('qa');obs=qa/'overlay';obs.mkdir(exist_ok=True)
def recover(b,hs):
 path=obs/(b+'.json');start=time.process_time();idx=index(b);x=json.load(open('index/'+b+'.json'))['status'][0];tag=str([version,x]);dct=json.load(path.open()) if path.exists() else {}
 memo=dct['results'] if dct.get('version')==tag else {};changed=Counter();ds={(d['part'],d['unit']):d for d in rows(b)};todo=defaultdict(set)
 for h in hs:
  k=h['part'],h['unit'];d=ds[k]
  if d['part']!='intl' and not d['unit'].startswith(('fr-jo-r','us-fr-r')):continue
  for fp,(s,v) in h['sources'].items():
   if s=='no_file' and ':'.join((*k,fp)) not in memo:todo[k].add(fp)
 for (p,u),want in todo.items():
  d=ds[p,u];m=json.load((root/d['path']/'META.json').open());home=folder(d,m)
  if home is None:continue
  if not home.is_dir():continue
  rs={r[0]:r for r in facts(b,p,u,want,idx)};out,c=rows_for(d,rs);changed.update(c)
  for fp,(_,_,s,v) in out.items():memo[':'.join((p,u,fp))]=[s,v,str(home.relative_to(root))]
 if changed:
  cpu=round(time.process_time()-start,3);print(b,len(todo),cpu,dict(changed),flush=True);save(path,dict(results=memo,version=tag,cpu=dct.get('cpu',0)+cpu))
 return memo

def run():
 c=Counter();aa=defaultdict(list);rev=json.load(open(qa/'current.json'))
 for h in map(json.loads,gzip.open(qa/'current.gz')):
  if not h['file_ok']:aa[h['b']].append(h)
 ok={};hist=Counter()
 for b,hs in aa.items():
  memo=recover(b,hs)
  for h in hs:
   roots=[];fresh={}
   for fp,(s,v) in h['sources'].items():
    if s in MATCH:continue
    ev=memo.get(':'.join((h['part'],h['unit'],fp)))
    if not ev or ev[0] not in MATCH:break
    fresh[fp]=ev;roots.append('staged' if ev[2].startswith('intl/stage/') else 'source')
   else:
    if not h['err'] and h['lean_ok'] and h['cross']!='conflict':
     ok[h['id']]=fresh;hist.update(set(roots));c[h['g']]+=1
 print(len(ok),hist,flush=True);save(qa/'overlay.json',dict(version=version,receipt=rev['sha256'],extra=ok,counts=c,evidence=hist,cpu=sum(json.load(p.open())['cpu'] for p in obs.glob('b*.json'))))
if __name__=='__main__':run()
