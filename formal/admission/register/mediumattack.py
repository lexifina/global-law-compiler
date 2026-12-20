# Held PL amendment only. Reviewer selects phrase windows; calculate by explicit day tables and integral ranges, not the composer's structures.
from pathlib import Path as P
import sys,os,time,hashlib,copy,re,json,itertools as it,datetime
r=P('proofs/register').resolve();os.chdir('compose');sys.path.insert(0,'.');from run import *
t=time.monotonic();H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();src=P('review7/pl.json');files=sorted(P().glob('*.py'))+[src];hashes={str(f):H(f)for f in files};raw=json.loads(src.read_bytes());D=copy.deepcopy
s=raw['pp'][0]['text'];cut=s[s.index('3) dwa lub'):s.index('(trzecia zasada łączenia)')];phrase='po dniu 18 grudnia 2017';assert s.count('na ich budowę wydano '+phrase)==1
assert re.findall(r'(\d+) MW',cut)==['1','50','50','50'];assert re.findall(r'(\d+) grudnia (\d+) r\.',cut)==[('19','2018'),('18','2017'),('20','2018')]
for j in [7,9]:
 w=raw['pp'][j]['text'];assert re.findall(r'(\d+) grudnia (\d+) r\.',w)[:3]==[('20','2018'),('19','2017'),('20','2018')];assert re.findall(r'(\d+) MW',w)==(['5','50','1','5']if j==7 else ['5','1','5'])
def perturb(j,old,new):
 a=D(raw);q=a['pp'][j];assert old in q['text'];q['text']=q['text'].replace(old,new,1);return a
new=perturb(0,'na ich budowę wydano '+phrase,'na ich budowę wydano przed dniem 19 grudnia 2017');edits=[]
for j,txt in [(0,cut),(7,raw['pp'][7]['text']),(9,raw['pp'][9]['text'])]:
 for m in re.finditer(r'\d+(?= MW| grudnia| r\.)',txt):
  a=D(raw);q=a['pp'][j];pos=q['text'].index(txt)+m.start();b=pos+len(m[0]);q['text']=q['text'][:pos]+str(int(m[0])+1)+q['text'][b:];p,rows,_,_=solve(a);edits.append([j,pos,m[0],len(rows)]);assert not rows
assert len(edits)>=20
obs=[];tests=0;cores=[];examples=[];drops=[]
for which,a in enumerate([raw,new]):
 p,rows,b,proof=solve(a);assert b['result']=='sat'and len(rows)==4
 for i,row in enumerate(rows):
  q=row['question'];ok=i%2;assert row['verdict']=='UNKNOWN'and not row['hit'];assert row['positive']['result']==('unsat'if which else 'sat')
  # Reconstruct actual background, eligibility and two headline propositions. Negation restricted to subject, date box and application fields.
  bg=[p.bg[k][1]for k in row['background_indices']];head=[f for n,f in q.test[:3]];fs=[f for n,f in q.test];eng=Engine(p)
  def ck(aux,ex=None):
   y=eng.check(row['background_indices'],[(str(j),f)for j,f in enumerate(aux)])['result'];assert y==cvc_check(p,bg+aux) and y!='unknown';assert not ex or ex==y;return y
  ck(head,'sat');ck(head+[NOT(q.f)],'sat');ck(fs,row['positive']['result']);ck(fs+[AND(*head)],row['positive']['result']);ck([fs[3],fs[4]],row['positive']['result'])
  # controls, both clauses enforced, and both side constraints removed separately
  for _,f in q.controls:ck([f],'sat');ck([q.f,f],'unsat')
  if which:
   ids=row['positive']['core_ids'];cores.append(row['positive']['core']);ck([fs[int(id[1:])]for id in ids if id[0]=='t'],'unsat')
  else:examples.append(row['positive']['values'])
  drop=[ck(fs[:j]+fs[j+1:])for j in range(len(fs))];drops.append(drop)
  if which:assert drop==['sat' if j in (3,4)else 'unsat' for j in range(len(fs))]
  # Complete permit and start date rectangle and full small-MW domain for arithmetic consequences (other totals and unit sizes probed separately).
  vs=p.vars(q.f);assert len(vs)==6
  Pm,X,W,A=([v for v in vs if v.measure==k][0]for k in ('building permit','put into service','each','effective per source'));flags=[v for v in vs if v.unit=='bool'];assert len(flags)==2
  env={v:True for v in flags};date=lambda y:datetime.date(y,12,1).toordinal();cnt=0
  for permit,start in it.product(range(1,33),repeat=2):
   env[Pm]=date(2017)+permit-1;env[X]=date(2018)+start-1
   # independent arithmetic with permit 19 Dec exclusive upper boundary on early case
   old=start in range(1,21 if permit<19 else 20);special=permit<19 if which else permit>=19;combined=start in range(21 if special else 20,33)
   for w in range(1,25):
    env[W]=w;env[A]=w*(2 if ok else 1);v=evaluate(p,q.f,env);tests+=1
    expect=old and combined and w in [3,4,5] if ok else not old and not combined and w<=5
    assert expect==v;cnt+=v
    if v:
     for flag in flags:
      env[flag]=False;assert not evaluate(p,q.f,env);env[flag]=True;tests+=1
     for bad in [w*2 if not ok else w,0,50]:env[A]=bad;assert not evaluate(p,q.f,env);tests+=1
  obs.append([which,q.kind,cnt]);assert cnt==(0 if which else 54 if ok else 70)
assert hashes=={str(f):H(f)for f in files};out=dict(sha=hashes,seconds=time.monotonic()-t,rejected=edits,checks=tests,counts=obs,cores=cores,drops=drops,examples=examples);print(len(edits),tests,obs,cores,drops,out['seconds']);(r/'mediumattack.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
