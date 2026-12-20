from cards import *
import time,traceback,os

def graph(g,raw,engine):
 if not isinstance(g,dict) or not g:return ['L003','L004']
 active=set();memo={}
 def roots(n):
  if n in active:raise RuntimeError('L004')
  if n in memo:return memo[n]
  active.add(n); ancestors={n}
  for m in g[n]:ancestors.update(roots(m))
  active.remove(n);memo[n]=ancestors;return ancestors
 for n in g:roots(n)
 if roots(engine)&roots('calendar/ranges')!={raw}:return ['L014','L003']
 if roots('review')!={raw,'review'}:return ['L004']
 return []

def diagnose(c,expected):
 bad=[];engine='Lean' if expected['kind']=='Lean' else 'Z3'
 for name,ref in [('graph','witness'),('failureGraph','failure')]:
  try:bad+=graph(c.get(name),rootnode(expected[ref]['id']),engine)
  except RuntimeError:bad.append('L004')
  except Exception:bad.append('L003')
  if J(c.get(name))!=J(expected[name]):bad.append('L014')
 fields=dict(id='L018',sentence='L001',scope='L021',uses='L010',extracted='L008',checked='L003',facts='L008',witness='L018',failure='L011',failureMeaning='L011',expected='L001',tools='L014',falsifier='L002',direction='L021',statement='STATEMENT',kind='PROFILE')
 assert set(expected)<=set(fields)|{'graph','failureGraph'}
 for k in expected:
  if k in fields and J(c.get(k))!=J(expected[k]):bad.append(fields[k])
 if set(c)!=set(expected):bad.append('PROFILE')
 return bad

def check(c,p):
 if not __debug__:return ['UNKNOWN'],{}
 if not c:return ['NO-CARD'],{}
 if not isinstance(c,dict) or not isinstance(p,str):return ['PROFILE'],{}
 if c.get('kind') not in ('SMT','Lean'):return ['PROFILE'],{}
 if c.get('kind')=='Lean':
  from general import prove
  return prove(c,p)
 bad=[];i=c.get('id');a=c.get('failure',{});j=a.get('id')
 if type(i)!=int or type(j)!=int or i not in keys:return ['L018'],{}
 if not (HERE/'cards'/f'{i}.smt2').is_file():return ['L009' if (HERE/'cards'/f'{i}.json').exists() or i in (93,117) else 'PROFILE'],{}
 op=parse(get(i),keys[i]);ans=decide(op)
 if not j in keys or keys[j]!=keys[i] or decide(parse(get(j),keys[j]))==ans:return ['L011'],{}
 expected=card(i,j)
 bad=diagnose(c,expected)
 want=program(op)
 if p!=want:
  # Not a safe match: diagnostics for common edits, never evaluate foreign code.
  bad.append('STATEMENT')
  if p.count('(declare-const')>want.count('(declare-const') or p.count(':named print_')<want.count(':named print_'):bad.append('L015')
  if p.count('(set-logic')>1 or p.count('(check-sat)')>3:bad.append('L009')
  if '(assert false)'in p:bad+=['L005','L012','L013']
  if '(assert true)'in p:bad+=['L002','L007']
  if p.count('(assert ')>want.count('(assert '):bad.append('L006')
 # check distinct use of locked tuples and compare exact statements against the pinned bank
 for f in (HERE/'cards').glob('*.smt2'):
  if f.stem!=str(i) and f.read_text()==p:bad.append('L009')
 if bad:return sorted(set(bad)),{}
 ev=evidence([i,j]);results=[]
 for x,rows0 in ev.items():
  # Run edits of the submitter and recheck the original twin
  for n,(v,r,h) in enumerate(rows0 if x==i else rows0[:1]):
   d=test(v,r);results.append(dict(i=x,edit=n,text=h,result=r,**d))
 return [],dict(id=i,steps=results)

def run(obj):
 start=time.monotonic()
 try:codes,info=check(obj['card'],obj['program'])
 except Exception as e:
  cause=str(e)[:72];codes=[cause.split()[0] if cause.startswith('L0') else 'UNKNOWN'];info={'reason':type(e).__name__+': '+cause}
 return dict(result='FAIL' if codes else 'PASS',codes=codes,seconds=round(time.monotonic()-start,4),evidence=info)

def unique(pairs):
 o=dict(pairs)
 if len(o)!=len(pairs):raise ValueError('duplicate field')
 return o
if __name__=='__main__':
 if len(sys.argv)!=3:print('FAIL NO-CARD: gate/run FILE CARD.json');sys.exit(2)
 try:obj={'card':json.loads(P(sys.argv[2]).read_bytes(),object_pairs_hook=unique),'program':P(sys.argv[1]).read_bytes().decode()}
 except Exception:print('FAIL NO-CARD or unreadable input');sys.exit(2)
 r=run(obj);print(J(r));sys.exit(int(bool(r['codes'])))
