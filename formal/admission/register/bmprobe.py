# Independent day-based interpretation stress, scenario only. Entry date cohorts and first applicable birthday. NOT a check of legal applicability.
from pathlib import Path as P
import sys,os,datetime,copy,hashlib,json,re,time,itertools as it
r=P('proofs/register').resolve();os.chdir('compose');sys.path.insert(0,'.');from run import *
D=datetime.date;t=time.monotonic();H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();src=P('review8/bm.json');files=sorted(P().glob('*.py'))+[src];hashes={str(f):H(f)for f in files};raw=json.loads(src.read_bytes());a,b,c=[raw['pp'][i]['text']for i in (16,23,27)];first=a.index('(3A) Any other');last=a.index('[Section 12',first);x=a[first:last];y=c[c.index('(2) Any other contributor'):];y=y[:y.index('Provided that')];z=b[b.index('19 (1)'):];assert x.count('not less than eight years')==3 and 'contributed continuously to the Fund for 8 years or more'in z and 'within 60 days'in x
assert re.findall('on or before [^ ]+ March ....|from 1 April ....',x)==re.findall('on or before [^ ]+ March ....|from 1 April ....',y)==['on or before 31 March 2033','from 1 April 2033','from 1 April 2035']
assert re.findall('attains the age of ([^ ]+)',y)==['sixty-eight','sixty-nine','seventy']and re.findall('attained the age of ([^ ]+)',x)==['sixty','sixty-one','sixty-two']
alt=copy.deepcopy(raw);alt['pp'][16]['text']=a[:first]+x.replace('eight years','six years')+a[last:];edits=[]
for j,txt,src0 in [(16,x,a),(23,z[:240],b),(27,y,c)]:
 for m in re.finditer(r'\b(?:[0-9]+|sixty(?:-[a-z]+)?|eight|seventy|before|from|less|unless|more|within|after|April|March|attained)\b',txt):
  p=src0.index(txt)+m.start();s=m[0];w=str(int(s)+1)if s.isdecimal()else {'April':'May','March':'February','before':'after','from':'to','less':'more','unless':'if','more':'less','within':'after','after':'before','attained':'passed'}.get(s,'fifty');act=copy.deepcopy(raw);act['pp'][j]['text']=src0[:p]+w+src0[p+len(s):];_,R,_,_=solve(act);edits.append([j,p,s,w,len(R)]);assert not R
assert len(edits)>=20
april=lambda y:D(y,4,1);anniv=lambda date,n:date.replace(year=date.year+n);tick=lambda d:2*(d.year-1900)+(d.month==10)
# All trigger-eligible birthdays are in 1964..1973 (Apr 2027 .. Oct 2034, ages 60 to under 64). Over-interval and outside age checks.
obs=[];cores=[];solver=[];checks=0;witness=[];deps=[]
for variant,act in enumerate([raw,alt]):
 p,R,box,_=solve(act);assert len(R)==2 and box['result']=='sat'
 for tier,row in enumerate(R):
  q=row['question'];fs=[f for _,f in q.test];assert len(fs)==13 and row['verdict']=='UNKNOWN'and not row['hit'];bg=[p.bg[i][1]for i in row['background_indices']];eng=Engine(p)
  def ck(ex,parts):
   y=eng.check(row['background_indices'],[(str(j),f)for j,f in enumerate(parts)])['result'];assert y==cvc_check(p,bg+parts)and y!='unknown'and (not ex or ex==y);solver.append(y);return y
  ans='unsat'if variant else 'sat';ck('sat',[]);ck('sat',fs[:-2]);ck('sat',fs[:-2]+[NOT(q.f)]);ck(ans,fs);ck(ans,fs+[AND(*fs[:4])]);assert ans==row['positive']['result']
  for _,f in q.contrast:ck('sat',[f]);ck('unsat',[f,q.f]);ck('sat',[f]+fs[:-2])
  deps.append([i for i in range(13)if ck(None,fs[:i]+fs[i+1:])!=ans]);s=fs.copy()
  if variant:
   ids=row['positive']['core_ids'];ck('unsat',[fs[int(i[1:])]for i in ids if i[0]=='t']);cores.append([row['positive']['core'],deps[-1]])
  env={v:True for v in p.vars(q.f)};vs={v.measure:v for v in env};assert len(vs)==len(env)==9
  flags=[v for v in env if v.unit=='bool'];assert len(flags)==2;counts=[0]*7;example={}
  for birth_year,hire_year,mo in it.product(range(1958,1980),range(2025,2042),(4,10)):
   born=april(birth_year);hire=D(hire_year,mo,1);days=[anniv(born,n)for n in (68,69,70)]
   def matches(d):return [d<=D(2033,3,31),d>=april(2033),d>=april(2035)]
   def birthday(latest):return min((d for i,d in enumerate(days)if (max(k for k,m in enumerate(matches(d))if m)==i if latest else matches(d)[i])),default=None)
   dep=birthday(True);other=birthday(False);qual=april(2027)<=hire<april(2035)and matches(hire)[tier]and hire>=anniv(born,60+tier)and hire<anniv(born,64)
   env[vs['birth year index']]=birth_year-1900;env[vs['born']]=tick(born);env[vs['hired']]=tick(hire)
   for d,letter in zip(days,'abc'):env[vs['age date from §22(2)('+letter+')']]=tick(d)
   short=anniv(hire,6 if variant else 8)>days[tier];dur=anniv(hire,8);eligible=qual and dep==days[2];fixed=eligible and short and dur<=dep
   for retire in days:
    env[vs['ordinary retirement']]=tick(retire);common=eligible and dep==retire
    for n,(f,expect)in enumerate(zip([q.f]+[z for _,z in q.contrast],[short and dur<=retire,not short and dur<=retire,short and dur>retire],strict=True)):
     assert evaluate(p,f,env)==(common and expect);checks+=1
     if common and expect:counts[n]+=1
    if fixed and retire==dep:
     for v in flags:
      env[v]=False;assert not evaluate(p,q.f,env);env[v]=True;checks+=1
   if fixed:
    # earliest birthday under overlapping 'from' windows, ignoring whether the alternative retirement falls in (c)
    if other and dur<=other:counts[3]+=1
    if anniv(hire,6 if variant else 8)>dep:counts[4]+=1
    assert other==days[1]
    if len(example)<4:example[str((born.isoformat(),hire.isoformat()))]=[dep.isoformat(),other.isoformat(),dur<=other]
   if qual and short and other and dur<=other:counts[5]+=1
   if qual and short and dep and dur<=dep:counts[6]+=1
  obs.append([variant,tier,counts]);witness.append(example)
assert hashes=={str(f):H(f)for f in files};out=dict(sha=hashes,seconds=time.monotonic()-t,rejected=edits,checks=checks,counts=obs,cores=cores,drops=deps,examples=witness,dual=solver);print(len(edits),checks,obs,deps,len(solver),out['seconds']);print(cores);(r/'bmprobe.json').write_text(json.dumps(out,indent=1,ensure_ascii=False))
