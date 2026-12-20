"""Two software methods only. Hand probes frozen for these decks, not held-out data."""
from replay import truth,parse
from share_window1 import wire,H
from attack import *

# No result, ID or mutant flag in either prediction function.
def status(A,B,D):return (check(A,D)!=None)!=(check(B,D)!=None)
def sample(A,B,D):
 if D=={'x':'Int'}:
  points=[dict(x=str(x)) for x in [-1,0,1,2,3,4,10,11,18,19,21,22,24,25,36,37,40,41,48,49,72,73,515,724,50001,75001,100000]]
 elif set(D)==set('rax'):points=[dict(r='50',x='73',a='74'),dict(r='48',x='72',a='72')]
 elif set(D)==set('vx'):points=[dict(v='1',x='37'),dict(v='0',x='36')]
 else:
  assert set(D)==set('xabcd')
  points=[dict(zip('xabcd',map(str,bits))) for bits in dr.product((False,True),repeat=5)]
 def yes(A,w):return truth(A,w)==(1<<len(A))-1
 return next((w for w in points if yes(A,w)!=yes(B,w)),None)

def compare(s,t,proof):
 work={};key={};results={}
 for i in ids:
  A,D=terms(i);P,J=parse(s[i]);assert D==J
  def add(label,B,Q,answer):
   code=H(wire([i,label]));work[code]=(A,B,D,P,Q);key[code]=(i,label,answer)
  add('reorder',A[::-1],P[::-1],False)
  add('swap',terms(t[i])[0],parse(s[t[i]])[0],True)
 # Predictions never get the key. Ordering opaque; not blind to formula content.
 for code in sorted(work):
  A,B,D,P,Q=work[code];w=sample(P,Q,D)
  results[code]=dict(plain_status=status(A,B,D),panel=w!=None,probe=w)
 frozen=H(wire(results));scores={m:collections.Counter() for m in ['plain_status','panel']}
 for code,(i,k,y) in key.items():
  r=results[code];r.update(id=i,kind=k,different=y)
  if k=='swap':assert proof[i]['contrast'] and r['plain_status']==proof[i]['flip']
  for m,c in scores.items():c['hit' if y and r[m] else 'miss' if y else 'false_alarm' if r[m] else 'clean']+=1
 assert scores['plain_status']==dict(hit=50,clean=52,miss=2) and scores['panel']==dict(hit=52,clean=52)
 return dict(predictions_sha=frozen,calls=results,scores=scores)
