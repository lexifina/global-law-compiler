# Producer-only regression checks for retired declarations. stdlib; run without -O.
from pathlib import Path
import json, hashlib, sys, datetime, collections, os
os.chdir(Path(__file__).resolve().parent)
if not __debug__: raise RuntimeError('enable checks')
phase, = sys.argv[1:]; assert phase in ('predict','publish','verify')
H=lambda b:hashlib.sha256(b).hexdigest()
sha=lambda f:H(Path(f).read_bytes())
load=lambda f:json.loads(Path(f).read_text())
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'))+'\n'
owner='proofimp-lean-20261217-0115 2026-12-17T02:12:36Z\n'
parent='419f53d11cf6dfda700050b5a54ca73182a9ed9cfec71b56384d1360544bb957'
def guard():
 if phase!='verify':assert Path('../../../LOCKS/lean-sharing-helpers.lock').read_text()==owner
 assert sha('../manifest.jsonl')==parent
 assert sha('queue.json')=='7effbf1c6e95a29588f68f9d2d08fcea321c9ec402da67c7b12280b61d9af67f'
 assert sha('../hashes.json')=='f7adcd23027423818a27cfc74f779644e47153777c683e97b833da2050c3127e'
 for f,h in load('../hashes.json').items(): assert sha('../'+f)==h,f
guard()
def freeze(f,data,when='predict'):
 if phase==when:
  with open(f,'xb') as out:out.write(data.encode())
 assert Path(f).read_bytes()==data.encode(),f
ids=load('queue.json')['ids']; assert load('queue.json')['group']=='lean-sharing-helpers'
assert len(set(ids))==len(ids)==109 and ids==load('../ids.json')
M=[json.loads(x) for x in Path('../manifest.jsonl').read_text().splitlines()]
assert sorted(m['original_id'] for m in M)==sorted(ids)
M={m['original_id']:m for m in M}
C={r['label']:r for r in load('../controls.json') if r['mode']=='pick'}
# Only instrument existing definitions, with three new arithmetic projections,
# one forest continuation and one list reduction using the existing pick.
src=Path('../src/Run.lean').read_text()
marker='  | _, _ => "bad row"'
assert src.count(marker)==1
extra='''  | "month", [y,m] => toString (Juris.monthDays y m)
  | "ord", [y,m,d] => toString (Juris.ordinal y m d)
  | "limit", [y,m,d,w] => digit (decide (Juris.ordinal y m d % 7 ≠ w))
  | "wood", s::bits =>
    let forest := bits.foldr (fun b ns => Forest.more (leaf (b==1)) ns) Forest.empty
    top (execute (siblings forest [.merge]) [s==1])
  | "list", flags =>
    let pairs := flags.map fun i =>
      (Shared.Side.mk 0 1900 2025 2026 false 18, Shared.Side.mk i 1900 2025 2026 false 21)
    digit ((pairs.filterMap fun p => Shared.pick p.1 p.2).isEmpty)
  | "cut", [y,p,a,x] => digit (decide ((x : Int) ≤ Shared.cut ⟨0,0,0,y,p==1,a⟩))
'''
freeze('Probe.lean',src.replace(marker,extra+marker))
def admitted(y,p,a,x):
 return x<=y and any(x+n+(1-p)==y for n in range(a,max(0,y-x)+1))
def scan(v):
 k,l,h,y,p,a,K,L,U,Y,P,A=v
 dom=list(range(max(l,L),min(h,U)+1)) if k==K else []
 diff=[x for x in dom if admitted(y,p,a,x)!=admitted(Y,P,A,x)]
 return dict(common=len(dom),separators=diff)
def ageval(v):return next(iter(scan(v)['separators']),-1)
def length(y,m):
 if m not in range(1,13):return 31 # out-of-domain implementation default, not calendar semantics
 a=datetime.date(400+y%400,m,1)
 return ((a+datetime.timedelta(days=31)).replace(day=1)-a).days
def ordval(y,m,d):
 if 0<y<10000 and 0<m<=12 and 0<d<=length(y,m):return datetime.date(y,m,d).toordinal()-1
 # Non-dates: arithmetic projection, not a reachability claim
 return sum(365+int(length(i,2)==29) for i in range(1,y))+sum(length(y,i) for i in range(1,m))+max(0,d-1)
def predict(mode,v):
 if mode=='list':return int(0 not in v)
 if not v or mode=='pick' and len(v)!=12:return 'bad row'
 if mode=='pick':return ageval(v)
 if mode=='cut':return int(admitted(*v))
 if mode=='month':return length(*v)
 if mode=='ord':return ordval(*v)
 if mode in ('date','limit'):
  y,m,d,w=v
  if mode=='date':
   if w>=7:return 'bad index'
   if y==0 or not 1<=m<=12 or not 1<=d<=length(y,m):return -1
   return int(datetime.date(400+y%400,m,d).weekday()!=w)
  return int(ordval(y,m,d)%7!=w)
 if mode=='trace':return ''.join(str((v[0]+sum(v[j:]))%2) for j in range(1,len(v)+1))
 if mode=='sign':
  b,p,s=v;return ''.join(str(int(i==j)) for i,j in [(p,s),(b,p),(b,s)])
 if mode=='tree':
  if len(v)==1:return 'bad row'
  return int((v[0] and not v[1]) or any(v[2:]))
 if mode=='wood':return int(any(v))
 raise ValueError(mode)
lines={};plan=[]
def probe(tag,mode,*args):
 assert all(isinstance(x,int) and x>=0 for x in args)
 line=' '.join([mode,*map(str,args)])
 ref=H(line.encode());ans=str(predict(mode,args)); assert tag not in tests
 if ref in lines:assert lines[ref]==(line,ans)
 lines[ref]=(line,ans);tests[tag]=ref
 return ans
def fix(n):
 r=C[n]; v=r['args']; u=v.copy(); result=scan(v)
 assert result['common']==r['domain'] and (result['separators'] or [-1])[-1]==r['last']
 baseline=probe('fixed','pick',*v);assert baseline==r['expected']
 if n=='sameNumberNotEnough':u[10]=u[4]
 elif baseline!='-1':u[6]+=1
 elif v[0]!=v[6]:u[6]=v[0]
 elif n=='cell64':u[11]=21
 elif n=='cell67':u[7]=2005
 elif n in ('cell66','distinctYearsNotEnough'):u[8]=2026
 else:
  assert v[1]==v[2]==v[7]==v[8]
  for x in range(2000,2027):
   u[1]=u[2]=u[7]=u[8]=x
   if ageval(u)!=-1:break
 flip=probe('changed','pick',*u)
 assert (baseline=='-1')!=(flip=='-1'),(n,v,u)
 for label,a,expected in [('fixed',v,baseline),('changed',u,flip)]:
  assert probe(label+'_swap','pick',*(a[6:]+a[:6]))==expected
  assert probe(label+'_drop_age','pick',*a[:-1])=='bad row'
 fields=['left.'+k for k in 'key low high year passed age'.split()]+['right.'+k for k in 'key low high year passed age'.split()]
 return dict(diff={k:[a,b] for k,a,b in zip(fields,v,u) if a!=b},original=result,changed=scan(u))
def shared(n):
 if n=='years':
  for tag,a in [('born',[2026,1,0,2026]),('pending',[2026,0,0,2026]),('age_one',[2026,1,1,2026]),('future',[2026,1,0,2027])]:probe(tag,'cut',*a)
  probe('erased','cut');return
 if n=='blocks':
  # empty list is a legal input, not a parser error
  for tag,a in [('empty',[]),('different_key',[1]),('matched_key',[0]),('mixed',[1,0]),('swapped',[0,1])]:probe(tag,'list',*a)
  return
 if n in ('sound','earliest','complete'):
  names={'sound':[0,1],'earliest':[0,1,66],'complete':[0,1,64,67]}[n]
  table={}
  for i in names:
   key='cell'+str(i); v=C[key]['args'];probe(key,'pick',*v);table[key]=scan(v)
  assert table['cell0']['separators']==[2005,2006,2007] and table['cell1']['common']==0
  if n=='earliest':
   v=C['cell0']['args'].copy();v[1]=2007;assert probe('only_last_left','pick',*v)=='2007'
  probe('erased','pick');return table
 return fix(n)
def dates(n):
 a=(1,1,1);zero=(0,1,1);m0=(1,0,1);d0=(1,1,0);m13=(1,13,1);feb=(1,2,30);late=(10000,1,1)
 cases={'daysPos':[m0,a,(1,2,1),(4,2,1)],'turn':[m0,a,(4,2,1),m13],
  'annual':[zero,a,(4,1,1)],'yearStart':[zero,a,late],
  'inMonth':[(0,2,1),(1,2,1),(1,2,0),(1,2,28),feb],
  'firstOf':[zero,m0,a,(1,12,1),m13], 'elapsedOrdinal':[a,(1,1,2)],
  'dayLimit':[a,(1,2,28),feb], 'dayProof':[zero,m0,d0,m13,feb,a,late],
  'week':[zero,m0,d0,m13,feb,a,late,(1,1,8)],'badWeek':[(1,1,8)],'badDate':[feb,(1,2,28)]}
 summary={}
 for y,m,d in cases[n]:
  k=f'{y}/{m}/{d}';ordinal=ordval(y,m,d);w=ordinal%7
  def row(t,mode,*v):return probe(k+' '+t,mode,*v)
  basis=row('correct_residue','date',y,m,d,w); flipped=row('next_residue','date',y,m,d,(w+1)%7)
  assert (basis,flipped) in [('-1','-1'),('0','1')]
  count=int(row('ordinal','ord',y,m,d));days=int(row('length','month',y,m))
  record={'valid_in_step_domain':basis!='-1','n':count,'day_within_upper':d<=days}
  if n in ['turn','annual']:
   annual=n=='annual';mm=12 if annual else m
   end=int(row('end','ord',y,mm,length(y,mm)))
   after=int(row('successor','ord',y+annual,1 if annual else m+1,1))
   record['consecutive']=after==end+1;assert record['consecutive']==(y>0 and m>0)
  if n=='elapsedOrdinal':
   record['without_elapsed']={'invented_n':count+1,'matches_ordinal':False}
  if n in ('week','badWeek'):
   assert row('unrestricted_match','limit',y,m,d,w)=='0'
   if d==8:
    assert count==7 and row('illegal','date',y,m,d,7)=='bad index'
    assert row('unrestricted_alias','limit',y,m,d,7)=='1'
    record['alias']={'k':0,'w':7,'elapsed':7,'residue':0}
  summary[k]=record
 probe('erased','date');return summary
def other(n):
 if n=='checked':
  for b in range(2):
   for p in range(2):
    for s in range(2):probe(f'{b}{p}{s}','sign',b,p,s)
  probe('erased','sign')
  assert lines[tests['001']][1]=='010' and lines[tests['010']][1]=='001'
  return {'digits':'claim, cert, sign equality','omit_h':'001','omit_cert':'010','both':['000','111']}
 if n in ('closed','line','only','polarity'):
  D={}
  for s in (0,1):
   for bits in {'closed':['1','11','10','00'],'line':['','01','11'],'only':['','10','11'],'polarity':['0','1']}[n]:
    tag=str(s)+':'+bits;tr=probe(tag,'trace',s,*map(int,bits))
    def agrees(t):return len(t)==len(bits)+1 and t[-1]==str(s) and all((a!=b)==(c=='1') for a,b,c in zip(t,t[1:],bits))
    assert agrees(tr) and not agrees(tr[1:])
    D[tag]=dict(closed=tr[0]==str(s),missing_head=tr[1:],short_agrees=False)
    if len(tr)==3:
     alt=tr[0]+str(1-int(tr[1]))+tr[2];assert not agrees(alt);D[tag]['wrong_middle']=alt
  probe('erased','trace');return D
 if n=='forest':
  for tag,v in [('empty',[0]),('continuation',[1]),('first',[0,1,0]),('last',[0,0,1]),('both_false',[0,0,0])]:probe(tag,'wood',*v)
  probe('erased','wood');return
 assert n in ['nested','exactTrace','compile']
 D={}
 for g,h in [(0,0),(0,1),(1,0),(1,1)]:
  k=f'{g}{h}';out=probe(k,'tree',g,h)
  if n=='compile':
   assert probe(k+' zero','tree',g,h,0)==out
   assert probe(k+' one','tree',g,h,1)=='1'
  if n=='exactTrace':D[k]=dict(v=int(out),rejected_v=1-int(out))
  if n=='nested':D[k]=dict(ignore_h=g,changed=str(g)!=out)
 probe('erased_h','tree',1);return D
for i in ids:
 m=M[i];n=i.split(':')[1];f=m['family'];tests={}
 assert m['retired'] and not m['counted'] and m['after']['q']==m['before']['q']==0
 assert len(m['codes'])==19 and len(m['angles_producer_only'])==5
 details=(shared if f=='common-year' else dates if f=='steps' else other)(n)
 assert len({lines[k][1] for k in tests.values()}-{'bad row','bad index'})>=2,i
 plan.append(dict(original_id=i,canonical=m['canonical'],family=f,refs=tests,contrast=details,disposition=m['disposition']))
byid={r['original_id']:r for r in plan}
for r in plan:
 if r['canonical']:
  target=byid[r['canonical']];assert not target['canonical'] and target['refs']==r['refs'] and target['contrast']==r['contrast']
freeze('predictions.json',enc(dict(parent=parent,probes=lines,items=plan)))
freeze('stream',''.join(lines[k][0]+'\n' for k in sorted(lines)))
print('plan',len(plan),'unique probes',len(lines),'uses',sum(len(r['refs']) for r in plan))
if phase=='predict':sys.exit()
assert sha('predictions.json')==Path('pre.sha').read_text().split()[0]
assert Path('answers').read_bytes()==''.join(lines[k][1]+'\n' for k in sorted(lines)).encode()
actual=dict(zip(sorted(lines),Path('answers').read_text().splitlines(),strict=True))
for r in plan:
 r.update(parent=parent,observations={k:actual[v] for k,v in r['refs'].items()})
guard()
freeze('coverage.jsonl',''.join(map(enc,plan)),'publish')
files='audit.py queue.json Probe.lean predictions.json stream pre.sha answers receipt coverage.jsonl'.split()
freeze('bundle.json',enc({f:sha(f) for f in files}),'publish')
print('verified',collections.Counter(r['family'] for r in plan),collections.Counter(r['disposition'] for r in plan),sha('coverage.jsonl'))
