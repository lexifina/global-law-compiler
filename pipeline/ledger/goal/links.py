"""Synthetic dependency preflight, not a law reader. Inputs supplied by a trusted caller.
Only exact keys and point dependencies, no implicit ranges or unindexed aliases.
"""
import json,hashlib,re
from collections import defaultdict

def digest(x):return hashlib.sha256(json.dumps(x,separators=(',',':'),sort_keys=True).encode()).hexdigest()
def req(ok):
 if not ok:raise ValueError('inconsistent event, source or receipt')
def ident(x):return type(x)==str and re.fullmatch('[a-z0-9]+',x)
def uniq(xs):return type(xs)==list and all(ident(k) for k in xs) and len(set(xs))==len(xs)

def validate(e):
 req(e['fixture'] is True and type(e['complete'])==bool and type(e['rev'])==type(e['previous'])==int and e['rev']==e['previous']+1 and e['rev']>=1 and ident(e['epoch']))
 req(type(e['units'])==list and e['units'] and uniq([x['unit'] for x in e['units']]))
 for x in e['units']:
  req(x['keys'] and uniq(x['keys']) and uniq(x['labels']) and type(x['date'])==int and type(x['refs'])==list)
  for k,d,labels in x['refs']:req(ident(k) and type(d)==int and labels and uniq(labels))
 return {x['unit']:x for x in e['units']}

def solve(E,D,prior=None):
 idx=defaultdict(list)
 for u,x in E.items():
  for key in x['keys']:idx[key].append(u)
 answers={}
 for u,x in E.items():
  if u not in D:answers[u]=list(prior['answers'][u]);continue
  a=[]
  for key,d,labels in x['refs']:
   z=idx[key]
   if not z:a.append('unresolved');continue
   if len(z)>1:a.append('ambiguous');continue
   y=E[z[0]]
   a.append('date' if d!=y['date'] else 'labels' if set(labels)-set(y['labels']) else 'ok')
  answers[u]=a
 return answers

def build(e):
 E=validate(e);req(e['rev']==1)
 return dict(source=digest(e),answers=solve(E,E),rechecked=sorted(E))

def update(old,prior,pin,new,withdrawals):
 req(pin==digest(prior) and prior['source']==digest(old));A=validate(old);B=validate(new)
 req(new['previous']==old['rev'] and set(prior['answers'])==set(A))
 req(len(withdrawals)==len(set(withdrawals)) and set(withdrawals)==set(A)-set(B))
 if not old['complete'] or not new['complete'] or old['epoch']!=new['epoch']:D=set(B)
 else:
  rev=defaultdict(set); keys=defaultdict(set)
  for U in [A,B]:
   for u,x in U.items():
    keys[u].update(x['keys'])
    for key,d,labels in x['refs']:rev[key].add(u)
  D={u for u in A.keys()|B.keys() if A.get(u)!=B.get(u)};q=list(D)
  while q:
   for key in keys[q.pop()]:
    for parent in rev[key]-D:
     D.add(parent);q.append(parent)
  D.intersection_update(B)
 return dict(source=digest(new),answers=solve(B,D,prior),rechecked=sorted(D))
