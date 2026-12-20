"""Independent finite scheduling oracle + SAT replays.
Use direct sets of feasible days, not threshold tests, to label all schedules.
Tiny domain is synthetic, not evidence that the law bounds an event.
"""
import sys,json,itertools,collections,re
from pathlib import Path as P
from cm import wire,H
from release_window1 import thresholds,day,Ints
assert __debug__

def blocks():
 plan=json.load(open('release-plan.json'));out=P('release.out').read_text().splitlines();assert H(P('release.smt2').read_bytes())==plan['stream']
 queries=sorted(plan['queries'].items(),key=lambda p:p[1]['ordinal']);assert [t['expected'] for k,t in queries]==out
 stack=[];decl=[];body=[];i=0
 for line in P('release.smt2').read_text().splitlines():
  if line=='(push 1)':stack.append((decl[:],body[:]))
  elif line=='(pop 1)':decl,body=stack.pop()
  elif line.startswith('(declare-const'):decl.append(line)
  elif line.startswith('(assert '):body.append(line)
  elif line=='(check-sat)':
   key=H(('QF_LIRA\n'+'\n'.join(sorted(decl)+sorted(set(body)))+'\n').encode());k,t=queries[i];assert k==key
   if out[i]=='sat':yield k,t['users'],body[:]
   i+=1
  else:assert line=='(set-logic QF_LIRA)'
 assert not stack and not body and i==len(queries)

def compile_term(text):
 it=iter(re.findall(r'[()]|[^() ]+',text))
 def node(first):
  if first!='(':return (lambda s:int(first)) if first.isdigit() else lambda s:s[first]
  fn={'assert':lambda p:p,'and':lambda *ps:all(ps),'not':lambda p:not p,'+':lambda a,b:a+b,'<=':lambda a,b:a<=b}[next(it)]
  children=[node(q) for q in iter(lambda:next(it),')')]
  return lambda s:fn(*(c(s) for c in children))
 f=node(next(it));assert next(it,None) is None;return f

def test():
 pending={k:(users,list(map(compile_term,body))) for k,users,body in blocks()}
 witnesses={};hits=collections.Counter();n=range(5);bands=list(itertools.combinations_with_replacement(n,2))
 for (a,b),(c,d) in itertools.product(bands,repeat=2):
  for reset in [False,True]:
   name='reset A' if reset else 'common origin';case=name+' '
   times=[sorted(t for t in n if t>=x and c<=t<=d and a<=t-(x if reset else 0)<=b) for x in range(6)]
   expect=thresholds(a,b,c,d,reset)
   for h in range(6):
    history=times[:h+1];fixed=bool(set.intersection(*(set(ts) for ts in history)));adaptive=all(history)
    assert (fixed,adaptive)==tuple(bool(expect and h<=expect[i]) for i in range(2))
    if times[h]:assert day(Ints,a,c,h,reset)==min(times[h])
    hits[case+'cases']+=1;hits[case+'adaptive']+=adaptive;hits[case+'uniform']+=fixed
    hits[case+'adaptive only']+=adaptive and not fixed
    hits[case+'last delay alone false positive']+=(bool(times[h]) and not adaptive)
    for k,(users,tests) in list(pending.items()):
     if name not in {u for u,_ in users}:continue
     v=dict(a=a,b=b,c=c,d=d,h=h,x=0,u=0,v=0)
     if not all(f(v) for f in tests):continue
     for model,label in users:
      if 'drop' in label:assert not (adaptive if label.startswith('adaptive') else fixed)
      elif label=='uniform versus adaptive':assert adaptive and not fixed
      else:assert label=='background'
     witnesses[k]=dict(values=v,users=users,options=history,uniform=fixed,adaptive=adaptive);del pending[k]
 assert not pending and len(witnesses)==11
 print('Release replay',len(witnesses),dict(hits));return dict(witnesses=witnesses,counts=hits)
if __name__=='__main__':
 d=wire(test())+b'\n';mode,=sys.argv[1:]
 if mode=='stage':
  with open('schedules.json','xb') as f:f.write(d)
 else:assert mode=='check' and P('schedules.json').read_bytes()==d
