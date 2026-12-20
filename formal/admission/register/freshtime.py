from pathlib import Path as P
import sys,json,hashlib,os,datetime as dt,copy,re,z3,cvc5,collections,subprocess as SP,time
r=P('proofs/register').resolve();os.chdir('compose');sys.path.insert(0,'.')
sha=lambda b:hashlib.sha256(b).hexdigest(); h=lambda p:sha(P(p).read_bytes());D=json.loads(P('clock.json').read_text());assert h('clock.json')=='7bc04ffe4ffa493fde6650d77a0008bb6d3cc591360fd0d5474a311500a3ac64';assert h('review6/fm.json')==D['src'] and h('review6/fm.txt')==D['reader']
R=json.loads(P('review6/fm.json').read_text());E=P('review6/fm.txt').read_bytes();T=[p['text'].encode()for p in R['pp']]
for k,u in D['references'].items():
 a,b=u['span'];c,d=u['at_reader'];p,=[p for p in T if sha(p)==u['clause_sha']];assert p[a:b]==E[c:d]==u['slice'].encode()and sha(p[a:b])==u['sha']
A=dict(w='Int',n='Int',d='Int',t='Int',applies='Bool',route='Bool');preamble='(set-logic QF_LIA)\n'+''.join(f'(declare-const {k} {v})\n' for k,v in A.items());counts=collections.Counter();log=[]
def dual(tag,fs,want):
 script=preamble+''.join('(assert '+f+')\n'for f in fs);s=z3.Solver();s.set(timeout=1500);s.from_string(script);a=str(s.check())
 tv=cvc5.TermManager();sv=cvc5.Solver(tv);sv.setOption('tlimit-per','1500');u=cvc5.InputParser(sv);u.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,script,'held')
 while True:
  cmd=u.nextCommand()
  if cmd.isNull():break
  assert not cmd.invoke(sv,u.getSymbolManager()).startswith('(error')
 b=str(sv.checkSat());assert a==b==('sat' if want else 'unsat'),(tag,a,b,script);counts['dual']+=1;log.append([tag,a,str(s.model())if want else '',sha(script.encode())])
def neg(f):return '(not '+f+')'
def conj(fs):return '(and '+' '.join(fs)+')'
def table(w,n):
 a=dt.date(2007,1,w);b=a+dt.timedelta(days=n)
 if b.weekday()>4:
  while b.weekday()!=1:b+=dt.timedelta(days=1)
 return (b-a).days
for v,y in [('results',60),('clean',53),('fault',54)]:
 q=D[v];feasible=y<=53
 for name in ('compiled','general'):
  f=q[name];label=v+'-'+name
  for mask in range(16):
   fs=f[:4]+[e for j,e in enumerate(f[4:]) if mask>>j&1];dual([label,mask],fs,feasible or mask!=15)
  for j in range(4):dual([label,'struct',j],f[:j]+f[j+1:],feasible)
  for j in range(4,8):
   val=q['generic_deletions'][j-4];vals=[f'(= {k} '+(s.lower() if not s.startswith('-')else '(- '+s[1:]+')')+')'for k,s in val.items()];dual([label,'check generic witness',j],vals+f[:j]+[neg(f[j])]+f[j+1:],name=='general' or j!=4 or table(int(val['w']),int(val['n']))-int(val['n'])==table(int(val['w']),50)-50)
   dual([label,'contrary',j],f[:j]+[neg(f[j])]+f[j+1:],True)
  # if every Monday-start example works, every legal calendar? No. check all weekdays with ordinary weekdays and Tuesday shift.
  for i in range(1,8):dual([label,'weekday',i],f+[f'(= w {i})'],table(i,50)>=y)
 dual([v,'calendar insensitive after freeing lag'],q['compiled'][:4]+[q['compiled'][5],neg(q['general'][5])],True)
 dual([v,'calendar agreement with lag'],q['compiled'][:6]+[neg(q['general'][5])],False)
 # SAT at 53 only Friday. Careful: two inconsistent formulas imply each other.
 dual([v,'route ignored'],q['general'][:2]+q['general'][4:]+['(not route)','(not applies)'],feasible)
print(counts,flush=True)
from dates import asks
from testdates import extract
from solve import Engine,cvc_check
mut=[]
for n in [0,1]:
 for i in range(33,76):
  if i==[50,60][n]:continue
  c=copy.deepcopy(R);p=c['pp'][[1,19][n]];s=p['text'].encode();a,b=D['references'][('lag','notice')[n]+'_number']['span'];p['text']=(s[:a]+str(i).encode()+s[b:]).decode()
  x,y=(50,i) if n else(i,60);t=[table(w,x)for w in range(1,8)];assert max(t)==x+3
  ir=extract(c);q=list(asks(ir))[3];z=Engine(ir).answer(q);assert q.kind=='special:presidency:707.1' and z['verdict']=='UNKNOWN';expect='sat' if max(t)>=y else 'unsat';fs=[ir.bg[j][:2]for j in z['background_indices']]+q.test
  assert cvc_check(ir,[f for _,f in fs])==z['positive']['result']==expect;counts['edit '+expect]+=1;mut.append([x,y,t,expect])
for z in D['tests']:
 x,y=z['clock'],z['advance'];assert z['observed']==z['cvc']==next(row[-1] for row in mut if row[:2]==[x,y])
print(counts);(r/'freshtime.json').write_text(json.dumps(dict(hashes={k:h(k)for k in ['clock.json','clockcheck.py','ir.py','dates.py','solve.py']},counts=counts,probes=log,edits=mut)))
