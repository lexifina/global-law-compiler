from inputs import *
from share_window1 import wire
from functools import lru_cache

@lru_cache(None)
def read(path,h):
 b=path.read_bytes();assert H(b)==h,path;return b

def formula(r,u):
 e=json.loads(r['evidence']);b=read(R.parent/e['file'],e['sha']);s=r['statement'].encode()
 start=sum(map(len,b.splitlines(True)[:e['line']-1]));end=start+len(s)
 assert all(e[k]==u[k] for k in ('file','sha','line','label')) and e['formula']==r['statement']
 assert H(s)==u['formula_sha'] and b[start:end]==s and b[end:].startswith(b'\n(check-sat)')
 header='' if s.startswith(b'(declare-') else dr.HEAD[e['file']]['decl']
 assert header.encode() in b[:start] and (not header or header.strip()=='(declare-const x Int)')
 return dict(**u,header=header,start=start,end=end,smt=s.decode())

def collect():
 assert __debug__ and ids==json.load(open('ids.json'))
 read(R/'STANDARD.md','75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110')
 reader=R/'standard/lookup.py';read(reader,'ac65c334047b311005c5aaac885335c2e414fda22e497ffffc126bd8ae45c635')
 q=select(map(json.loads,subprocess.check_output([sys.executable,'-B',reader],input=Path('ids').read_bytes()).splitlines()));assert q==select(map(json.loads,open('lookup')))
 assert q==select(pq.read_table(R/'quality.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist())
 d=json.loads(read(rep/'nation9.json','afa673ea58a02df3ad8662925ccecc53d3f67a1ad0c886f3e866dbe7422ea43f'));f=select(d['rows']);assert len(d['rows'])==52
 tier=select(pq.read_table(R/'register/tiers.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist())
 route={r['id']:r for r in map(json.loads,gzip.open(rep/'route4.gz')) if r['id'] in ids};direct=select(map(json.loads,gzip.open(rep/'direct6.gz')))
 twins={};src={}
 for a,b in zip(d['rows'][::2],d['rows'][1::2]):
  assert a['deck']==b['deck'] and not a['changed'] and b['changed'];x,y=a['id'],b['id'];twins[x]=y;twins[y]=x
 spans=set()
 for name,v in d['decks'].items():
  assert v['corpus']==(name!='N6')
  for s in v['spans']:
   path=R.parents[1]/s['file'];b=read(path,s['sha']);l,h=s['start'],s['end']
   assert 0<=l<h<=len(b)==s['size'] and H(b[l:h])==s['span']
   if v['corpus']:spans.add((path,l,h))
 assert len(spans)==69
 for i in ids:
  t=q[i];assert not t['excellent'] and t['q']==0 and t['version']=='v3' and t['diagnostic']=='plain'
  assert t['remaining']==t['original']==rows[i]['codes'].split()
  assert dr.replay6(rows[i])==direct[i]
  digest=H(wire([rows[i],tier[i]]));assert H(wire([digest,route.get(i),direct[i]]))==t['evidence'],i
  src[i]=dict(**formula(rows[i],f[i]),audit_tier_sha=digest,direct=direct[i],route=route.get(i))
 return src,q,twins,d['decks']
