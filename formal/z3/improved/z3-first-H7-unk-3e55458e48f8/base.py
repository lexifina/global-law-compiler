from inputs import *
import first_profile1 as fp
J=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def source(k,r,e,f):
 s=r['statement'].encode();b=(R.parent/e['file']).read_bytes();start=sum(map(len,b.splitlines(True)[:e['line']-1]));end=start+len(s)
 assert all(e[key]==f[key]for key in ('line','sha','label','file'))
 assert H(b)==e['sha'] and H(s)==f['formula_sha'] and b[start:end]==s and b[end:].startswith(b'\n(check-sat)')
 decl=dr.HEAD[e['file']]['decl'];assert decl.encode()in b[:start]
 return dict(id=k,label=f['label'],kind=f['type'],file=e['file'],line=e['line'],file_sha=e['sha'],span=[start,end],formula_sha=H(s),smt=s.decode(),header=decl,stem=f['stem'],deck=f['deck'])

def terms(r):
 t,D=ex.language(r);return ([t] if '(exists ' in r['statement'] else dr.parts(t)),{n:D[n] for n in sorted(dr.free(t))}
from release import release,leaves,replace
from branches import branches
from review import review,job
import replay
from fractions import Fraction as Q
from itertools import groupby
from union_limits1 import compute

def inputs():
 q=select(map(json.loads,subprocess.check_output([sys.executable,'-B',R/'standard/lookup.py'],input=Path('ids').read_bytes()).splitlines()))
 assert q==select(pq.read_table(R/'quality.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist())
 F=select(json.loads((rep/'first7.json').read_text())['rows']);C=select(map(json.loads,gzip.open(rep/'direct6.gz')))
 decks,controls=branches(rows,F);assert len(decks)==1 and len(controls)==53
 return q,F,C,decks,controls

def decode(controls):
 points={int(c['point']):c['indices'] for c in controls.values()};assert len(points)==len(controls)
 b='first:H7:H7:';domain,D=terms(rows[b+'0']);assert D=={'v':'Int'}
 def closed(t):
  assert len(t)==2 and t[0][:2]==('>=','v') and t[1][:2]==('<=','v')
  l,h=[x[2] for x in t];assert l<=h and int(l)==l and int(h)==h
  return int(l),int(h)
 l,h=closed(domain);t,_=ex.language(rows[next(iter(controls))]);pre,eq,*signed=t[1][1:];assert list(pre[1:])==domain
 def bounds(t):
  if t[0]=='not':t=t[1]
  assert t[0]=='and';return closed(t[1:])
 bands=list(map(bounds,signed));assert len(bands)==13 and [l,h]==[bands[0][0],bands[-1][1]]
 for x,a in points.items():assert [i for i,(u,v)in enumerate(bands) if u<=x<=v]==a
 assert compute(l,h,'a_only',((l,h),),tuple(bands))==((1000,1000),)
 assert terms(rows[b+'54'])[0]==[domain[1],('=','v',Q(0)),('<','v',Q(1000))]
 return bands,points

def inspect(A,D,e):
 # All conjunctions are SAT; every subset extends to the same full witness.
 M,n=fp.profile(A,D);U=(1<<len(A))-1;full=M[U];assert e['w']==full or fp.mask(A,{k:Q(v) for k,v in e['w'].items()})==U
 B=list(reversed(A));N,_=fp.profile(B,D);assert {int(f'{x:0{len(A)}b}'[::-1],2) for x in N}==set(M)
 F=sum(1<<i for i in e['facts']);assert F&U==F and e['drops']==['sat']*len(A)
 edits=[]
 for j in range(len(A)):
  new=M.get(U^(1<<j));edits.append(dict(clause=j,dropped='sat',drop_adds=new,negated_sat=new!=None,negation_killed_at=full))
 return dict(probes=n,masks=M,reverse=True,fact_mask=F,cores=[],corrections=[dict(delete=[],witness=full)],edits=edits,full=full,background=full,rest=full)

def attack(k,r,s,c,q,ctrl):
 e=json.loads(r['evidence']);A,D=terms(r);assert D=={'v':'Int'}
 a=inspect(A,D,e);z,=e['double'];assert not release(A,D,z)
 assert all(v=='sat' for v in [e['r'],e['output'],e['box'],e['goal'],e['erased'],z['status'],z['second'],*z['drop'],*z['erased']])
 assert e['formula']==s['smt'] and z['id']==k and not z['core'] and not e['core']
 assert dr.replay6(r)==c and q['query']==['sat'] and q['original']==q['remaining']==r['codes'].split()==['L014','L018']
 assert q['version']=='v3' and q['q']==0 and not q['excellent'] and q['diagnostic']=='plain'
 cached=dict(box=e['box'],goal=e['goal'],status=e['r'],core=e['core'],facts=e['facts'],drops=e['drops'],tied=e['erased'],split=z['erased'][0],slots=z['slots'],slot_core=z['core'],slot_drop=z['drop'])
 x=Q(a['full']['v']);T=('and',*A);ed=[];B=replay.read(s['smt']);w=a['full']
 # Fresh replacement retains the original witness on release. Probe both directions, then force failure at x.
 for j,(path,val) in enumerate(leaves(T)):
  atom=T
  for idx in path[:-1]:atom=atom[idx]
  op=atom[0];assert path[-1]==2 and atom[1]=='v' and op in ('<','<=','>=','=')
  def holds(v):
   tree=replace(T,path,v);got=fp.mask(tree[1:],{'v':x})==(1<<len(A))-1
   if v!=val:assert replay.all_true(replay.alter(B,path,str(val),str(v)),w)==got
   return got
  low,high=holds(val-1),holds(val+1)
  force=next((v for v in (x-1,x,x+1)if not holds(v)),None)
  ed.append(dict(path=path,at=str(val),down=low,up=high,kill=None if force==None else str(force)))
 assert len(ed)==len(z['slots'])
 if ctrl:
  assert x==Q(ctrl['point'])
  words=f"With v fixed to {x}, "+('no range contains it.' if not ctrl['indices'] else f"only range {ctrl['indices'][0]} contains it.")
 elif k.endswith(':0'):words=f'With no point fixed the domain accepts {x}; it rejects 0.';assert not replay.all_true(B,{'v':'0'})
 else:
  words='Zero is below 1000 and under the cap, but restoring the missing lower bound excludes it.'
  assert x==0 and replay.all_true(B,{'v':'0'}) and not replay.all_true(B+replay.read(rows['first:H7:H7:0']['statement']),{'v':'0'})
 p=dict(id=k,atoms=list(map(repr,A)),sorts=D,analysis=a,unit=fp.attack(A,D),positive_releases={},control=ctrl,cached=cached,
         contrast=None,same_typed_assertion=[],direct6=c['cert'],words=words,slots=ed)
 replay.check({k:B},p);return p
