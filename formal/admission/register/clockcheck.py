from pathlib import Path as P
import sys,re,json,hashlib,datetime as dt,copy,itertools,collections
sys.path.insert(0,'compose');from run import solve,Engine,cvc_check,NOT;import z3
src=P('compose/review6/fm.json');sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();assert sha(src)=='d33c53b9bdfeb2b0d2795a0f32b496eb1fd2c6d2c5158cc11bcf9d73efc7c66a'
raw=json.loads(src.read_bytes());pp=raw['pp'];assert sha(P('compose/dates.py'))=='c6a28151b6eebcfbf37407f52dae693712bebe57653fbce8fed674ba155ca41d'
def spans(leaf,pat,expected):
 out=[]
 for m in re.finditer(pat,pp[leaf]['text']):out.append((leaf,m.start(1),m.end(1),int(m[1])))
 assert [v for a,b,c,v in out]==expected;return out
sp=spans(1,r'occur (\d+) days after receipt',[50,50]);refs=['303.6','305.6','306.5','707.1','707.3']
for ix,val in ((6,[60]),(9,[60]),(10,[45]),(19,[60,30])):sp+=spans(ix,r'(?:not less than|least) (\d+)\s+days\s+prior',val) if ix!=19 else spans(ix,r'[Nn]ot less than (\d+) days\s+prior',val)
assert 'first Tuesday following' in pp[1]['text']
C=collections.Counter();obs=[];held={};td=lambda n:dt.timedelta(days=n)
def test(k=-1,n=0):
 a=copy.deepcopy(raw);base=[v for *_,v in sp];tag='as held';diff=None
 if k>=0:
  l,b,c,v=sp[k];w=a['pp'][l]['text'];a['pp'][l]['text']=w[:b]+str(n)+w[c:];base[k]=n;tag=f'{k}:{v}->{n}';diff=dict(leaf=l,byte=len(w[:b].encode()),old=v,new=n)
 p,rows,bg,_=solve(a);assert bg['result']=='sat';e=Engine(p);out={}
 for z in rows:
  q=z['question'];name=q.kind
  if not name.startswith('special:'):continue
  _,route,ref=name.split(':');i=['presidency','death before swearing'].index(route);j=refs.index(ref)+2;lag=base[i];lead=base[j];assert z['verdict']=='UNKNOWN'and not z['hit'] and not z['reason'].startswith('solver'),(tag,name,z['reason'])
  assert all(z[u]['result']=='sat' for u in ['slice','negative','live0','live1','live2']);sl=[p.bg[l][1] for l in z['background_indices']];negcheck=cvc_check(p,sl+[NOT(q.f)]);assert negcheck=='sat',(tag,name,negcheck)
  pos=z['positive'];ok=pos['result'];poscheck=cvc_check(p,sl+[q.f]);assert ok==poscheck,(tag,name,ok,poscheck);C['pair']+=1
  vs=p.vars(q.f);assert len(vs)==6
  unit=lambda label:next(v for v in vs if label in v.measure)
  def ev(label):return e.z[unit(label)]
  s=z3.Solver();s.set(timeout=500);s.add(*map(e.expr,sl));f=e.expr(q.f);w=ev('receipt weekday');d=ev('actual election');nom=ev('initially');task=ev(' — ');cases=[]
  for b in vs:
   if b.unit=='bool':s.add(e.z[b])
  # Force both actors/conditions active and restrict weekdays before negative check. Require a lawful election date, no anticipation, vary only task.
  for day in range(1,8):
   zero=dt.date(2024,2,25)+td(day);assert zero.isoweekday()==day;due=zero+td(lag)
   if due.strftime('%a') in ('Sat','Sun'):
    while due.strftime('%a')!='Tue':due+=td(1)
   D=(due-zero).days;last=(due-td(lead)-zero).days;cases.append(last>=0)
   def ck(goal,want):
    got=str(s.check(w==day,goal));assert got==('sat' if want else 'unsat'),(day,tag,name,got,goal);C['fixed']+=1
   # Bidirectional equivalence; quantified by seeking any countermodel on this weekday.
   ck(z3.Xor(f,z3.And(d==D,nom==lag,task>=0,task<=last)),False);ck(z3.And(z3.Not(f),d==D,nom==lag,task==max(last+1,0)),True)
  assert ('sat' if any(cases) else 'unsat')==ok and z['signal']==(not any(cases))
  if z['signal']:assert set(pos['core_ids'])==set('t'+str(i)for i in range(4)) and len(set(pos['support']))==2 and z['core_recheck']=='unsat'
  out[name]=dict(primary=ok,week=cases,core=pos.get('core'),story=pos.get('story'))
  if k<0:
   held[name]=out[name];C[ok]+=1;C['weekend_hit']+=int(not all(cases) and any(cases));neg=z['negative'];C['negIneligible']+=int(not all(neg['values'].get(b.key()) for b in vs if b.unit=='bool') or neg['values'].get(unit('receipt weekday').key()) not in range(1,8))
  else:
   same=held[name]['primary']==ok;assert same or k in (i,j);C['same' if same else 'flipped']+=1;C['newWeekend']+=int(not all(cases) and any(cases))
 assert len(out)==10;obs.append(dict(tag=tag,diff=diff,answers=out));print(tag,dict(C),flush=True)
test()
for k in range(7):
 for n in ([56,57,60,1,999] if k<2 else [49,52,53,54,999]):test(k,n)
P('proofs/register/clocktest.tmp').write_text(json.dumps(obs));
for ix,frm,to in [(1,'Tuesday','Monday'),(1,'after receipt','after issue'),(6,'each election','each regular election'),(19,'actual date','local date'),(10,'45\ndays','45 days'),(9,'at\nleast','at\nmost')]:
 a=copy.deepcopy(raw);s=a['pp'][ix];assert frm in s['text'],frm;s['text']=s['text'].replace(frm,to,1);assert not any(r['question'].kind.startswith('special:')for r in solve(a)[1]);C['reject']+=1
P('proofs/register/clockcheck.json').write_text(json.dumps(dict(hashes={str(f):sha(f) for f in [src,*[P('compose',s+'.py')for s in ('ir','compose','dates','run','solve','extract','prose')]]},counts=C,tests=obs)));print(dict(C))
