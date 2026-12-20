"""Audit second pass on signed propositions, not assuming that SAT is an alarm.
Run after build.py. Expected directions are manual, additional to replay & two solvers.
"""
import re,json,hashlib,collections
import pyarrow as pa,pyarrow.parquet as pq
from pathlib import Path as P
pa.set_cpu_count(1);pa.set_io_thread_count(1)
b=P('proofs/register');sha=lambda x:hashlib.sha256(x).hexdigest()
C=collections.Counter
examples=collections.defaultdict(list)
for folder,pre in [('z3','first'),('nation','nation'),('intl','intl')]:
 p=P('formal-wave/wlform-'+folder+'/examples.jsonl')
 for i,s in enumerate(p.read_bytes().splitlines(),1):
  x=json.loads(s);examples[pre+':'+x['id']].append(dict(file=str(p),line=i,hash=sha(s),question=x['question'],rank=x['result'],guard=x['limits'],twin=x['twin'],steps=x['steps']))
# Sign strings in saved query order. Test against answers, not against prose regenerated from them.
# s=possible; u=no assignment. These are not predicted report classifications.
Z={
'Z1':('ssuusu','one completed age: overlap 18,19; not outside special range or at 20; cut moved to 20 removes overlap'),
'Z2':('susuu','one fine: figures leave empty interval even in reals; words permit amounts. Last asks figures again'),
'Z3':('ssuuus','one real duration: 3 in both closed bands; unique, no gaps. Open first removes tie, earlier start adds another'),
'Z4':('ssuuu','old/new count: nondecrease OK; strict only from lower reading, assigning both old counts conflicts, 399 too low'),
'Z5':('sssuuus','population and signatures: two neighbours work, only 5000 unlisted, 8000 signatures exceed roll. Later start also drops 5001'),
'Z6':('ssuuus','real capacity and exception: only ordinary 25 missed. Special contradicts definition of gap, independently of capacity. Raise high cut loses 25.5'),
'Z7':('ssuu su'.replace(' ',''),'whole population: only 1000 unlisted; later start drops 1001 too; earlier closes gap'),
'Z8':('ssuus','cents: disagreement with two 99-cent runs impossible; no whole gap until second cut moves'),
'roll':('s','signatures over roll become feasible only after removing that bound here')}
N={
'N5':('ss','one prior-win count: exclusion exists at both cuts, only its first point moves. No minimum queried; confine to 0..10'),
'N6':('su','real hours: request before 72 permits decision after it, latest 48 + 24 cannot. Request, decision and hold on common clock'),
'F1':('su','one action type: 1 outside grant of 0; extension covers both. Reader decides grants, not solver'),
'F2':('su','direct on/off: x=0, conjunction with true vs false. No search over coverage or field occupation; second status branch absent'),
'F3':('us','direct on/off: [515,725) cents blocked solely by false. Coverage is a reader decision, not modelled overlap'),
'M1':('us','whole cents exceed default but within maximum; +1 makes possible. Annex or special maximum not modelled'),
'M2':('us','whole yen: no excess for supplied equal maxima. Under general cap only, excess possible. Choice of cap external'),
'X1':('us','one free Boolean copied to two paths; cycle twin replaces it by two independent fixed points. No section tracing here'),
'T1':('su','one clock, whole hours: positive confirmation lag admits later handover, no lag in formula removes it. Not proof of fastest journey')}
for k in range(1,5):N['N'+str(k)]=('us','one whole age: symmetric difference empty, raising second threshold separates. Office, day and eligibility fixed outside')
# Neighbour tests should encode exactly which rows fire.
def cells(k,x):
 def bands(ends,starts):return [a<=x<=z for a,z in zip(starts+[u+1 for u in ends[1:-1]],ends)]
 return {1:[x>=18,x<20],2:[x>=50000,x<=10,x<=10000000],3:[x<=3,3<=x<=6,x>6],4:[x>600,x>400],5:bands([4999,10000,50000,150000,300000,1000000],[4000,5001]),6:[x<25,x>25],7:bands([999,2000,3000,10000,15000,20000,35000,50000,100000,300000,500000,700000,1000000],[1,1001]),8:[x<=2500000,2500100<=x<=5000000,5000100<=x<=10000000,x>10000000]}[k]
def intl(k,lab):
 a=lab.split();tail=a[-1]
 if k.startswith('B'):
  h,m=[bool(int(u))for u in a[:2]]
  return {'place':h,'descent':m,'both':h and m,'neither':not(h or m),'twin both':False}[' '.join(a[2:])],'same child assumed; place/descent are two switches, not citizenship conditions. Twin excludes place while requiring it'
 if k in ('E1','E2'):
  if a[0]=='difference':v=int(tail)<500
  else:v=int(a[0])>(0 if tail=='local' else 500)
  return v,'one loss: local only in (0,500], twin matches higher floor. Integer units, conversion and remedy assumed'
 if k=='E3':
  eu=a[:2]==['False','False']
  return {'local':True,'EU':eu,'twin':eu,'difference':not eu,'twin difference':False}[' '.join(a[2:])],'known maker and response switches; local acceptance constant. Last asks rule and logical denial under different spelling'
 if k=='T4case':return int(a[2]) >= (16 if tail=='after' else 14 if a[0]=='BR'else 15),'one age, before/after cut supplied, no dates or exceptions inside'
 cut=int(a[1]);age=None if a[3]=='None'else int(a[3]);p=age is None or age>=cut;q=age is None or age>=16
 if k=='Tdecl':return dict(local=p,declared=q,difference=p and (cut<16 if age==None else not q))[tail],'one age, local against declared 16; only the more permissive direction'
 return p and (cut<15 if age==None else age<15),'one age, local against floor 15; conventional target, not declaration or school-leaving test. Twin cut 14 admits 14'
def assess(r,d):
 f=r['family'];pre,k=f.split(':');j=d.get('i');label=d['label'];x=examples.get(f,[]);control=None
 if pre=='first':
  if k.startswith('H'):
   h=int(k[1]);x=examples['first:Z'+str(h)];control='Cell control for '+str(h)
   if '->'in label:
    t,ls=label.split(' -> ');assert [p for p,u in enumerate(cells(h,int(t)))if u]==json.loads(ls)
   ok=True;why='feasibility or sampled row vector, not complete search. Last removes a limit; not necessarily a verdict flip'
  else:
   signs,why=Z[k];ok=signs[j]=='s'
   if k=='roll':control='Remove roll';x=examples['first:Z5']
 elif pre=='nation':
  if k=='hours':
   lo,hi=map(int,re.findall(r'x (\d+)',d['formula']));ok=lo>hi;why='whole hour strictly above second bound up to first';control='hours sensitivity'
  else:
   j=int(P(d['file']).stem[-1]);signs,why=N[k];ok=signs[j]=='s';control=['scenario','twin'][j]
 elif pre=='intl':ok,why=intl(k,label)
 elif pre=='w07':ok=label=='clean';why='fixed sequence, only repaired list passes both consecutive and distinct here. Neither tests intended numbering convention'
 elif pre=='w01':
  ok=r['id'].endswith(':0');why=dict(equal='one value: equality on chosen terms, original side sometimes reconstructed',replay='range at 30 and 31, NOT printed day one',sum='fixed tally against printed total then edit; no test of list completeness')[k]
 elif pre=='w06':ok=True;why='rational lower boundary separates two chosen tests by construction after pairing, no eligibility test'
 else:raise ValueError(pre)
 return dict(id=r['id'],family=f,control=control,query=label or control,sat_means=why,predicted='sat'if ok else'unsat',observed=d['r'],references=x,scope='Manual check of mathematical direction in stated scenario only. External guards unverified.')
def run():
 R=pq.read_table(b/'audit.parquet',use_threads=False).to_pylist();S=[]
 for r in R:
  if r['kind']=='Z3'and r['family'].split(':')[0]in ('first','nation','intl','w01','w06','w07'):
   d=json.loads(r['evidence']);S.append(assess(r,d))
 print(len(S),C(t['predicted']for t in S),len(set(t['family']for t in S)),sum(bool(t['references'])for t in S));bad=[t['id']for t in S if t['predicted']!=t['observed']];print('mismatches',len(bad),bad[:7]);assert len(S)==576 and not bad
 with (b/'hand.jsonl').open('w')as out:
  for t in S:print(json.dumps(t,ensure_ascii=False),file=out)
if __name__=='__main__':run()
