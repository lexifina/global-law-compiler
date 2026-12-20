"""Same-passage replay on frozen, labelled samples. Labels are never arguments to the detectors.
Attribution only for an alarm intersecting the expected span/marker with the expected direction and type.
The logical backends test local, necessary conditions on a shared extraction. Not independent legal readings.
"""
from cases import *
import rules as r,wave_bridge as w, z3 as z
import calendar,subprocess,sys,csv,datetime
from functools import lru_cache
app={k:['script','tree'] for k in ['Repeated word','Numbers and dates','List numbering','Punctuation','Dead references','Outdated name','Past expiry']}
for k in ['Repeated word','Numbers and dates']:app[k]+=['comparison']
for k in ['Numbers and dates','List numbering','Punctuation','Past expiry']:app[k]+=['Z3','Lean']
# input is a constraint on the two printed values, not the answer. Return unsatisfiability.
@lru_cache(None)
def zcheck(op,x,y):
 s=z.Solver();s.set(timeout=1000);a,b=z.Ints('a b');s.add(a==x,b==y,{'same':a==b,'unique':a!=b,'bounded':z.And(1<=a,a<=b),'future':a>=b}[op]);result=s.check();assert result!=z.unknown
 return result==z.unsat

def lean(eqs,phase):
 f=Path(f'bench/Check_{phase}.lean');src='''def check : Nat → Nat → Nat → Bool
  | 0, a, b => decide (a ≠ b)
  | 1, a, b => decide (a = b)
  | 2, a, b => decide (a < 1 ∨ b < a)
  | _, a, b => decide (a < b)
''';tups=sorted(eqs);names=['same','unique','bounded','future']
 for i,(op,x,y) in enumerate(tups):
  assert x>=0 and y>=0
  term=f'check {names.index(op)} {x} {y}'
  src+=f'#eval {term}\nexample : {term} = {str(zcheck(op,x,y)).lower()} := by decide\n'
 put(f,src);p=subprocess.run([str(Path.home()/'.elan/bin/lean'),'-j1',str(f)],capture_output=True,text=True,timeout=120)
 if p.returncode:raise RuntimeError((p.stdout+p.stderr)[:700]);
 ans=p.stdout.splitlines();assert len(ans)==len(tups) and set(ans)<=set(['true','false']),ans[:5]
 return dict(zip(tups,[x=='true' for x in ans]))

def loc(x,t):
 a,b=x['offset'],x['end'];why=x['why'];quote=re.match(r"'(.+?)': ",why,re.S)
 if quote:
  s=quote[1];j=t.find(s,a,b)
  if j>=0:return j,j+len(s)
  return -1,-1
 return a,b

def overlaps(a,b,i,j):return a<j and b>i


# candidate enumerator and peer groups
marks=re.compile(r'(?m)^([ \t]{0,18})(\(?)([A-Za-z]{1,4}|\d{1,3})([).])(?:[ \t]|$)')
def groups(t):
 peer=C.defaultdict(list);flat=[]
 for m in marks.finditer(t):
  if m[2] and m[4]!=')':continue
  s=m[3];sty='n' if s.isdigit() else 'l' if s.islower() else 'u';q=m[1],m[2],sty,m[4]
  peer[q].append(m);flat.append(m)
 return flat,peer

def series(a):
 roman='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx'.split();u=[m[3].lower() for m in a];uses=sum(s in roman for s in u)>=3 and any(len(s)>1 for s in u)
 return [int(s) if s.isdigit() else roman.index(s)+1 if uses and s in roman else ord(s)-96 if len(s)==1 else 0 for s in u]

def clauses(t,i,j):
 start=max(t.rfind(ch,0,i) for ch in '\n;:')+1;end=min([j+q for ch in '\n;:' if (q:=t[j:].find(ch))>=0]+[len(t)])
 return t[max(start,i-240):min(j+150,end)]

current=re.compile(r'conform|application|prévu|visé|en vertu|au sens|défini|respect|au titre|pursuant|under|within the meaning|referred|accordance|im Sinne|gemäß|nach |ai sensi|previst|de acuerdo|art[íi]cul|anexo|artigo|termos|ćlank|in artikel',re.I)
cur=list(csv.DictReader(open('deps/currencies.csv')))
expiry=re.compile(r'(?i)\b(?:expires?|expire[sd]?|cease to have effect|lapse|sunset|until)\b.{0,80}?([a-z]{3,9})\s+(\d{1,2}),?\s+(\d{4})')

def evaluate(x,t):
 a,b=loc(x,t);kind=x['kind'];l=(x['lang'] or '').split('-')[0].split('_')[0];cc=x['cc'];u=set();expr=[];att=False;engine=[]
 def credit(m):u.add(m)
 def match(i,j):return overlaps(i,j,a,b)
 def atom(op,i,j):expr.append((op,int(i),int(j)))
 why=x['why'];w0=t[a:b]
 if kind=='Repeated word':
  for m in r.rep.finditer(t):
   if match(*m.span()):credit('script');att=True
  for k,i,j,q in w.words(t,l,cc):
   if match(i,j):credit(k)
  engine=[v['score'] for v in r.run(t,l,cc,1&r.mask(t)) if match(v['a'],v['b'])]
 elif kind=='Numbers and dates':
  ty='year' if 'a year of' in why else 'week' if ' is not a ' in why else 'num' if 'words say' in why else 'day'
  for k,v in w.amounts(t,l):
   if v.k!=ty or not match(v.s,v.e):continue
   att=True
   if k=='standards':
    if ty=='num':credit('comparison')
   elif k=='expression':atom('bounded' if ty=='day' else 'same',v.x,v.y)
   else:credit(k)
  for v in r.run(t,l,cc,4&r.mask(t)):
   if match(v['a'],v['b']) and {'weekday':'week','year length':'year','invalid date':'day','values disagree':'num'}[v['rule']]==ty:credit('script');engine.append(v['score'])
  # An explicitly named month pins the following 3–5 digit token as the year candidate.
  for rev,rx in enumerate((r.dmy,r.mdy)):
   if ty!='year':continue
   for m in rx.finditer(t):
    if not match(*m.span()) or m[2-rev].lower() not in r.dates.get(l,[{}])[0]:continue
    att=True;atom('same',len(m[3]),4)
    if len(m[3])!=4:
     credit('script')
     if m.start(3)>m.end(2) and 1<=int(m[1+rev])<=31 and not re.match(r'[./-]\d',t[m.end():]):credit('tree')
 elif kind=='List numbering':
  ident=why.rsplit('(',1)[-1].strip(') ');mks,by=groups(t)
  def wanted(m):return match(*m.span()) and m[3]==ident
  if any(wanted(m) for m in mks) and sum(m[3]==ident for m in mks)>=2:credit('script')
  for ms in by.values():
   ns=series(ms)
   for i in range(len(ns)-1):
    m,n=ms[i:i+2]
    if not(wanted(m) or wanted(n)) or not ns[i] or not ns[i+1]:continue
    att=True;atom('unique',ns[i],ns[i+1])
    if ns[i]==ns[i+1] and (i and ns[i-1]==ns[i]-1 or i+2<len(ns) and ns[i+2]==ns[i]+1):credit('tree')
  engine=[v['score'] for v in r.run(t,l,cc,8&r.mask(t)) if v['k']=='seq' and v['anchor']==ident and any(wanted(m) and v['a']<=m.start()<v['b'] for m in mks)]
 elif kind=='Punctuation':
  direction='(' if 'opened and never' in why else ')';bad=[i for i,y in r.badpar(t) if y==direction and a<=i<b]
  # test line balance and direction; tree checks the whole enclosing source block
  for line in re.finditer(r'[^\n]+',t):
   if not match(*line.span()):continue
   p,q=line[0].count('('),line[0].count(')');d=(p-q)*(1 if direction=='(' else -1)
   if not p+q:continue
   att=True
   if d>0 and direction in t[max(a,line.start()):min(b,line.end())]:credit('script')
   # identify a surplus of this side anywhere in the target interval of this line
   before=t[line.start():max(a,line.start())];after=t[min(b,line.end()):line.end()];opposite=')' if direction=='(' else '('
   local=t[max(a,line.start()):min(b,line.end())]
   if direction in local:atom('bounded',before.count(direction)+local.count(direction)+after.count(direction)+1,line[0].count(opposite)+1)
  if len(bad)==1 and any(m['a']==bad[0] for m in r.brackets(t,l)):credit('tree')
  engine=[v['score'] for v in r.run(t,l,cc,2&r.mask(t)) if match(v['a'],v['b']) and v['anchor']==direction]
 elif kind=='Dead references':
  celex=(x['target'] or '').removeprefix('CELEX ')
  for v in r.eu.find(t,l):
   if not match(v['start'],v['end']) or v['celex']!=celex:continue
   att=True
   if v['status'] not in r.retired:continue
   credit('script');ctx=clauses(t,v['start'],v['end'])
   # attach a positive reference cue in the same clause
   if current.search(ctx) and not r.historical.search(ctx):credit('tree')
  engine=[v['score'] for v in r.run(t,l,cc,16&r.mask(t)) if match(v['a'],v['b']) and v['anchor']==celex]
 elif kind=='Outdated name':
  for c in cur:
   stop=c['withdrawn_on'] or c['replaced_on']
   if c['country']!=cc or not stop or stop>x['asof']:continue
   forms=[re.escape(f) for f in c['names'].split('|')]
   if cc=='br':forms+=['cruzeiros?']
   if cc=='pt':forms+=[r'\d\$\d{2}']
   for m in re.finditer(r'(?:\b(?:'+'|'.join(forms)+r')(?![a-z]))',t,re.I):
    if not match(*m.span()) or not (c['currency_name'] in why or c['currency'] in why or stop in why):continue
    att=True;credit('script');pre=t[max(0,m.start()-40):m.start()]
    if re.search(r'\d[.,\d ]*\s*$',pre) and not r.historical.search(clauses(t,*m.span())):credit('tree')
 elif kind=='Past expiry':
  for m in expiry.finditer(t):
   if not match(*m.span()):continue
   try:d=datetime.date(int(m[3]),r.dates['en'][0][m[1].lower()],int(m[2]))
   except (ValueError,KeyError):continue
   if d.isoformat() not in why:continue
   att=True;atom('future',d.toordinal(),datetime.date.fromisoformat(x['asof']).toordinal())
   if d.isoformat()<x['asof']:
    credit('script');ctx=clauses(t,*m.span()).lower()
    if 'this ' in ctx and re.search(r'expire|lapse',ctx) and not re.search(r'unless|\[|\]',ctx):credit('tree')
 else:raise ValueError(kind)
 return dict(mask=sorted(u),arguments=expr,aligned=att,sub=ty if kind=='Numbers and dates' else None,score=max(engine,default=0))

def process(phase,source):
 dst=Path('bench/'+phase+'.jsonl');assert not dst.exists() or phase=='dev'
 rows=[];ticks=C.Counter();eqs=set();start=time.monotonic()
 for x,t in source:
  a=time.process_time();item=evaluate(x,t);ticks[x['kind']]+=time.process_time()-a;eqs.update(item['arguments']);rows.append({**{k:x[k] for k in ['key','kind','status','lang','cc','level','context','passage','N','length']},**item})
 tm=time.monotonic();zans={q:zcheck(*q) for q in sorted(eqs)};zt=time.monotonic()-tm;tm=time.monotonic();lans=lean(eqs,phase);lt=time.monotonic()-tm
 for row in rows:
  for name,ans in [('Z3',zans),('Lean',lans)]:
   if any(ans[q] for q in row['arguments']):row['mask'].append(name)
 put(dst,''.join(json.dumps(x)+'\n' for x in rows));p=dict(at=now(),rows=len(rows),languages=len(set(x['lang'] for x in rows)),seconds=time.monotonic()-start,cpu=ticks,arguments=len(eqs),Z3=zt,Lean=lt,agreement=sum(zans[q]==lans[q] for q in eqs),sha=hashlib.sha256(dst.read_bytes()).hexdigest());put('bench/'+phase+'.log',p);print(p)
 if phase=='dev':
  for k in app:
   for g in ['copy','rejected']:
    a=[x for x in rows if x['kind']==k and x['status']==g];print(k,g,len(a),'aligned',sum(r['aligned'] for r in a),'scanner',sum(r['score']>0 for r in a),dict(C.Counter(m for r in a for m in r['mask'])))
if __name__=='__main__':
 s=sys.argv[1];assert s in ('dev','test','sealed');process(s,cases(s))
