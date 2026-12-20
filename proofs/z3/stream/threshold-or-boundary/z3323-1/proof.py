# proof-id: pf-6bc0ca9e5736
# Python 3; z3-solver 5.5.0, cvc5 1.5.0. See prereg/1.md for exact premises.
import json,re,sys,hashlib,z3,cvc5
from pathlib import Path
seed=int(sys.argv[1]); P=json.loads(Path('places.json').read_text());assert P['status']=='RESOLVED'
for a,p in zip(P['files'],P['record']['places'],strict=True):
 assert hashlib.sha256(a['quoted'].encode()).hexdigest()==p['quote_sha256'] and a['key']==p['provision_key']
q,w,method,fallback=[a['quoted'] for a in P['files']]
assert '100 puan' in q and 'katsayıları aşağıdaki tabloda' in q
weights=list(map(int,re.findall(r'%(\d+)',w)));assert weights==[40,60]
rows={g:(int(x),int(y),int(float(v.replace(',','.'))*2)) for x,y,g,v in re.findall(r'(?m)^(\d+)-(\d+) \| (\w+) \| ([\d,]+)$',q)}
assert len(rows)==9
print(seed,z3.get_version_string(),cvc5.__version__)
def check(mode,change):
 R=rows.copy()
 if change=='delete':del R['BA']
 if change=='repair':R['BA']=(85,89,R['BA'][2]) # counterfactual only
 # Each row has a mark. At every interior mark 81..83 one doubled coefficient
 # must serve every applicable row. No assumption of global coverage.
 f=[]
 for g,(l,h,d) in R.items():
  if mode=='descending':l,h=sorted((l,h))
  m=z3.Int('witness_'+g);f.extend([0<=m,m<=100,l<=m,m<=h])
  for i in range(81,84):
   mark=z3.Int('score_'+str(i)); coef=z3.Int('twice_'+str(i))
   f.extend([100*mark==sum(b*i for b in weights),z3.Implies(z3.And(l<=mark,mark<=h),coef==d)])
 s=z3.Solver();s.set(timeout=3000,random_seed=seed);s.add(*f)
 smt='(set-logic QF_LIA)\n'+s.sexpr()+'\n(check-sat)'
 t=cvc5.Solver(cvc5.TermManager());t.setOption('tlimit-per','3000');parser=cvc5.InputParser(t)
 parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,smt,'test');output=''
 while True:
  cmd=parser.nextCommand()
  if cmd.isNull():break
  output+=cmd.invoke(t,parser.getSymbolManager())
 a=str(s.check());b=output.strip();print(mode,change,a,b)
 assert a==b==('unsat' if change=='held' else 'sat')
for mode in ['ordered','descending']:
 for change in ['held','delete','repair']:check(mode,change)
