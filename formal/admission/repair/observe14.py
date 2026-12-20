# Content-only adapter. No training, case metadata, original control statements, labels or switch by explanation.
from pathlib import Path
import hashlib,subprocess,os,re,sys,json,z3 as z,collections as C,functools
if not __debug__:raise RuntimeError('assertions required')
def H(b):return hashlib.sha256(b).hexdigest()
def seal(p):return H(Path(p).read_bytes())
def digest(v):return H(json.dumps(v,sort_keys=True,separators=(',',':')).encode())
def one(p):
 rows=[s.split() for s in Path('freeze14.sha').read_text().splitlines() if s.endswith('  '+p)];assert len(rows)==1 and seal(p)==rows[0][0]
 return Path(p).read_text()
assert seal('freeze14.sha')=='be9c0580d885228bd951dae2c7215f716d76187500acd0a7e5533781136274b3'
for f in ['shared13.sha','engine13.sha']:
 for line in one(f).splitlines():
  h,file=line.split();assert seal(file)==h
exec(one('peers14.inc'),dicts:=dict(C=C,re=re));groups,series=dicts['groups'],dicts['series']
exec(one('ops11.inc'),dicts:=dict(z=z,lru_cache=functools.lru_cache));zcheck=dicts['zcheck'];checks=one('Ops11.lean')
Z=['same','unique','bounded','future']
def direct(op,a,b):
 assert type(a)==type(b)==int and min(a,b)>=0
 return {'same':a!=b,'unique':a==b,'bounded':not 1<=a<=b,'future':a<b}[op]
def project(s):
 args={}
 def add(k,val):assert k not in args;args[k]=val
 if '\n' in s:
  labels=s.rstrip(' ').split('\n');assert len(labels)==2 and s in ('\n'.join(labels),'\n'.join(labels)+' ')
  for l in labels:assert 2<=len(l)<=4 and l[-1] in ').' and l[:-1].isascii() and l[:-1].isdigit() and l[0]!='0'
  assert labels[0][-1]==labels[1][-1]
  flat,peer=groups(s);assert len(peer)==1 and len(flat)==2;vs=series(next(iter(peer.values())))
  assert vs==[int(l[:-1]) for l in labels];x,y=vs;a=x+1
  add('Zunique',('unique',x,y));add('duplicate',f'[[{x}],[{y}]]');add('doubled',f'[[{x}],[{y}]]');add('overlap',f'[({x},{x}),({y},{y})]')
  add('defeat',f'[({x},true),({y},false)]');add('cycle',f'[({x},{y})]');add('sat',f'[[({x},true)],[({y},false)]]')
  add('diff',f'[({x},{y},-1)]');add('fixed',f'[({x},.inl true),({y},.inr ({x},false))]');add('floor',f'{y} {a}')
  add('limit',f'{y} {a}');add('jump',f'[{x},{y}]');add('gap',f'({x},{y}) [({x},{x}),({y},{y})]');add('empty',f'[({x},{a}),({y},{y})]')
  add('compare',f'[{y}] [{a}]');add('sum',f'{y} [{x},1]');add('product',f'{a} 2 2 1 {y}');add('out',f'{y} {a} {a}');add('reach',f'{x} {a} [({x},{y})]')
  return vs,args
 if re.fullmatch(r'[()][a-z0-9][()] ?|[()]?[a-z0-9] ?|[a-z0-9][()] ?',s):
  ds=[c for c in s if c in '()'];p=ds.count('(');q=ds.count(')');assert p<=1 and q<=1
  add('ZboundedL',('bounded',p+1,q+1));add('ZboundedR',('bounded',q+1,p+1));add('balance',str([1 if c=='(' else -1 for c in ds]))
  seq=str([[ord(c)]for c in ds]);tar='[[40],[41]]'
  for k in ['omission','omitted','lists']:add(k,seq+' '+tar)
  add('absentL','[40] '+seq);add('absentR','[41] '+seq);add('both',f'{p} {q}');add('neither',f'{p} {q}');add('void',str(p+q))
  return [ord(c)for c in ds],args
 m=re.fullmatch(r'([0-9]{1,2}) +([a-ząćęłńóśźż]+) +([0-9]{3,4})',s);assert m
 month={'maja':5,'grudnia':12,'stycznia':1,'marca':3,'kwietnia':4,'lutego':2,'sierpnia':8,'października':10,'września':9,'listopada':11,'lipca':7,'czerwca':6}[m[2]]
 y=int(m[3]);d=int(m[1]);w=len(m[3]);add('Zsame',('same',w,4));add('year',str(list(m[3].encode())))
 if w==4:
  add('calendar',f'{y} {month} {d}')
  leap=y%4==0 and (y%100!=0 or y%400==0);lens=[31,28+leap,31,30,31,30,31,31,30,31,30,31]
  if y>0 and 1<=d<=lens[month-1]:
   add('weekday',f'{y} {month} {d} 0 (by decide)')
   a=y-1;ordn=a*365+a//4-a//100+a//400+sum(lens[:month-1])+d
   add('Zfuture',('future',ordn,730120)) # proleptic 2000-01-01; ordinal 1 is 0001-01-01
 return [y,month,d,w],args
def program(k,v):
 if k.startswith('Z'):return f'check {Z.index(v[0])} {v[1]} {v[2]}'
 return 'sign14 ('+theorem(k)+' '+v+')'
def theorem(k):return 'gap_verified' if k=='gap' else ('absent' if k in ('absentL','absentR') else k)+'_spec'
def env():
 return dict(LEAN_PATH=str(Path('src/formal').resolve()),PATH=str(Path('tool/bin').resolve())+':/usr/bin:/bin',HOME=os.environ['HOME'])
def lean(script):
 r=subprocess.run(['lean','-j1','--stdin'],input=script,env=env(),text=True,capture_output=True,timeout=75)
 if r.returncode or r.stderr:raise ValueError((r.stdout+r.stderr)[:750]);
 return r.stdout.splitlines()
def audit(names):
 lines=lean('import Juris\nopen Juris\n'+''.join('#print axioms '+n+'\n'for n in names));assert len(lines)==len(names)
 for n,line in zip(names,lines):
  assert line.startswith("'Juris."+n+"' "),line
  tail=line.split("' ")[1];p='depends on axioms: ['
  if tail!='does not depend on any axioms':assert tail.startswith(p) and tail.endswith(']') and set(tail[len(p):-1].split(', '))<={'propext','Classical.choice','Quot.sound'},tail
 return lines

def execute():
 data=list(map(json.loads,one('blind14.jsonl').splitlines()));cases={};ops={};names=set();projections={}
 for r in data:
  assert set(r)=={'id','text'} and re.fullmatch('[0-9a-f]{64}',r['id']) and r['id'] not in cases
  s=r['text']
  if s not in projections:projections[s]=project(s)
  reading,args=projections[s];calls={k:program(k,v)for k,v in args.items()}
  for k,v in args.items():
   if k.startswith('Z'):ops[calls[k]]=v
   else:names.add(theorem(k))
  cases[r['id']]=dict(reading=reading,calls=calls)
 assert list(cases)==sorted(cases) and len(cases)==1562 and len(names)==29
 axioms=audit(sorted(names))
 # Run-local only. No reads from prior results. Exact typed calls, exact module, one fixed toolchain/process.
 terms=sorted(set(t for c in cases.values()for t in c['calls'].values()));header='import Juris\nopen Juris\n'+checks+'\ndef sign14 {b : Bool} {P : Prop} (_ : b = true ↔ P) : Bool := b\n'
 script=header+''.join('#eval '+t+'\n' for t in terms);answers=lean(script)
 assert len(answers)==len(terms) and set(answers)=={'true','false'},(len(answers),len(terms),next((a for a in answers if a not in ('true','false')),'length'))
 vals=dict(zip(terms,[a=='true'for a in answers]));directs={t:direct(*v)for t,v in ops.items()};solver={t:zcheck(*v)for t,v in ops.items()}
 assert all(vals[t]==directs[t]==solver[t] for t in ops)
 for case in cases.values():case['signs']={k:vals[v]for k,v in case['calls'].items()}
 result=dict(cases=cases,direct=directs,solver=solver,lean=vals,axioms=axioms,program=digest(script),observer=seal(__file__),input=seal('blind14.jsonl'),z3=z.get_full_version(),freeze=seal('freeze14.sha'))
 p=Path('observed14.json');s=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
 if p.exists():assert p.read_text()==s
 else:
  with p.open('x')as f:f.write(s)
 print(len(projections),len(terms),len(ops),len(axioms),seal(p))
if __name__=='__main__':execute()
