"""Separate plain replay; no use of build imports or generator metadata in computations."""
import json,gzip,collections,copy,hashlib,itertools
from fractions import Fraction as F
from pathlib import Path as P
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(P(p+'.json').read_bytes())
C=collections.Counter

def stream():
 # Check every lookup by recovering the active formula stack from actual emitted bytes.
 db=read('cache');ans=P('panel.out').read_text().splitlines();lines=iter(P('panel.smt2').read_text().splitlines())
 assert next(lines)=='(set-logic QF_LIRA)';stack=[];ordered=[]
 for line in lines:
  if line=='(push 1)':stack.append([])
  elif line=='(pop 1)':stack.pop()
  elif line=='(check-sat)':
   assert len(stack)==2;st=stack[0]+stack[1]
   h=H(('QF_LIRA\n'+''.join(x+'\n' for x in sorted(set(st),key=lambda x:(not x.startswith('(declare-'),x)))).encode())
   assert db[h]['ordinal']==len(ordered) and db[h]['users'] and ans[len(ordered)]==db[h]['expected'] in ('sat','unsat');ordered.append(h)
  else:
   assert line.startswith(('(declare-const ','(assert '));stack[-1].append(line)
 assert not stack and set(ordered)==set(db) and len(ordered)==len(ans)==len(db)
 calls=C(x[0] for v in db.values() for x in v['users']);assert set(calls)==set(P('ids').read_text().splitlines())
 return C(ans),sum(calls.values())

def replay():
 # Enumerate disjoint cells directly, rational test by exact cross products; no ordered-count generator.
 u=read('projections');nworks=0;edited=0
 for key,r in u['sensitivity'].items():
  l,h=map(F,key.split('..'));data=r['population']['signatures'];first={};strict={}
  def hits(y,d,gt=False):
   return y*l.denominator>=l.numerator*d+int(gt) and y*h.denominator<h.numerator*d
  def code(y,n,p,c):return ''.join(str(int(hits(y,d))) for d in (n,p,c))
  limit=max([x['least_members'] for x in data.values()]+[v['n'] for v in r['all_vote'].values()]);assert 1<=limit<=24
  for n in range(1,limit+1):
   for a,b,no in itertools.product(range(n+1),repeat=3):
    c=n-a-b;y=c-no
    if y<0 or c==0:continue
    first.setdefault(code(y,n,n-a,c),n)
    if not a+b:
     for op in ['>','>=']:
      if hits(y,n,op=='>'):strict.setdefault(op,n)
  assert set(first)==set(data) and '101' not in first and len(data)==7
  for k,t in data.items():
   a,b,no,y=t['cells'];assert min(a,b,no,y)>=0
   c=no+y;p=b+c;n=a+p;assert c and t['example']==[n,p,c,y] and first[k]==n==t['least_members'] and k==code(y,n,p,c)
   nworks+=1
  for op,t in r['all_vote'].items():
   assert strict[op]==t['n'] and hits(t['y'],t['n'],op=='>');edited+=1
 return nworks,edited

def accepts(m,q,d):
 return (m['original_id']==q['id']==d['id'] and m['new_id'] is None and m['status']=='retired_plain' and
  m['Q_before']==m['Q_after']==q['q']==0 and not (m['excellent_before'] or m['excellent_after'] or q['excellent']) and
  m['points']==q['points'] and m['evidence']==q['evidence'] and m['original_codes']==q['original'] and
  m['gates']=={k:q[k] for k in ['verified','failed','strength','remaining']} and m['why'] and m['change'] and
  m['attack_sha256']==H(json.dumps(d,sort_keys=True,separators=(',',':')).encode()))

def challenge():
 seen=C();attacks=map(json.loads,open('attacks.jsonl'));manifest=map(json.loads,open('manifest.jsonl'))
 for m,(q,a),d in zip(manifest,map(json.loads,gzip.open('sources.jsonl.gz')),attacks,strict=True):
  assert accepts(m,q,d) and d['twins']['flip']['observed']!=d['twins']['stable']['observed']==d['twins']['mutant_on_original']==q['query'][0]
  for k,v in [('new_id','copy'),('Q_after',80),('excellent_after',True),('gates',{}),('points',{}),('original_id','other')]:
   assert not accepts({**m,k:v},q,d);seen[k]+=1
  t=copy.deepcopy(d);t['twins']['flip']=t['twins']['stable'];assert not accepts(m,q,t);seen['swap evidence']+=1
 assert set(seen.values())=={76};return seen
print('solver stream',stream(),'plain replays (bits, endpoints)',replay(),'blocked metadata edits',challenge())
