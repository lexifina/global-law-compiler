"""Second syntax/evaluation implementation; same author and same producer input.
Not a second law reader. Checks positive witnesses; does not certify UNSAT."""
import operator as op,re,json
from fractions import Fraction as Q
from pathlib import Path

def read(s):
 tokens=iter(re.findall(r'[()]|[^()\s]+',s))
 def node(x):
  if x!='(':
   if x in ('true','false'):return x=='true'
   return Q(x) if x[0].isdigit() else x
  L=[]
  while (item:=next(tokens))!=')':L.append(node(item))
  return L
 tree=node(next(tokens));assert list(tokens)==[] and tree[0]=='assert' and len(tree)==2
 def flatten(v):
  if type(v)==list and v[0]=='and':
   for x in v[1:]:yield from flatten(x)
  else:yield v
 top=tree[1]
 out=[]
 for a in flatten(top):
  if type(a)==list and a[0] in ("<=","<",">=",">"):
   out.extend([a[0],x,y] for x,y in zip(a[1:],a[2:]))
  else:out.append(a)
 return out

funcs={'xor':op.xor,'=':op.eq,'<':op.lt,'>':op.gt,'<=':op.le,'>=':op.ge,'*':op.mul,'mod':op.mod,'-':op.neg,'not':op.not_,'and':lambda *a:False not in a,'or':lambda *a:True in a}
def truth(form,w):
 def calc(v):
  if type(v)==str:return env[v]
  if type(v)!=list:return v
  return funcs[v[0]](*(calc(x) for x in v[1:]))
 env={k:({'True':True,'False':False}[v] if v in ('True','False')else Q(v))for k,v in w.items()}
 result=[calc(t)for t in form];assert all(type(x)==bool for x in result)
 return sum((1<<i)for i,b in enumerate(result)if b)

funcs.update({'+':op.add,'distinct':op.ne})
import copy,hashlib

def parse(s):
 text=s['header']+s['smt'];a=text.index('(assert');head=text[:a]
 names=re.findall(r'\(declare-const (\w+) (\w+)\)',head);assert len(names)==len(dict(names))>0
 return read(text[a:]),dict(names)

def alter(A,u,v):
 F=['and']+copy.deepcopy(A);node=F;path=u['path']
 for t in path[:-1]:node=node[t]
 assert u['value']==str(node[path[-1]]) and v['value']!=u['value']
 y=v['value'];node[path[-1]]=y=='True' if y in ('True','False') else Q(y)
 return F[1:]

def validate(forms,p):
 A,D=forms[p['id']];B,E=forms[p['twin']];U=(1<<len(A))-1
 assert D==E==p['type'] and len(A)==len(p['atoms'])==len(p['edits'])
 def checked(X,w):
  assert set(w)==set(D)
  for k,v in w.items():
   assert (v in ('True','False'))==(D[k]=='Bool')
   if D[k]=='Int':assert Q(v).denominator==1
  return truth(X,w)
 def separation(c,X):
  if c is not None:
   w=c['input'];assert (checked(A,w)==U)==c['before']!=c['after']==(checked(X,w)==(1<<len(X))-1)
 for m,w in p['masks'].items():assert checked(A,w)==int(m)
 if p['full'] is not None:assert checked(A,p['full'])==U
 for key in ('background','rest'):
  if p[key] is None:continue
  mask=sum(1<<t for t in p['facts']);mask=mask if key=='background' else U^mask
  assert checked(A,p[key])&mask==mask
 for k,u in enumerate(p['edits']):
  if u['added'] is not None:assert checked(A,u['added'])==U^(1<<k)
 separation(p['contrast'],B)
 for slot in p['slots']:
  for edit in slot['edited']:
   C=alter(A,slot,edit)
   if edit['sat']:assert checked(C,edit['witness'])==U
   separation(edit['difference'],C)

def run():
 S={s['id']:parse(s) for s in map(json.loads,open('sources.jsonl'))};total=0
 for p in map(json.loads,open('evidence.jsonl')):
  validate(S,p);total+=len(p['masks'])
 print('standalone witness replay, masks',total)
if __name__=='__main__':run()

def panel_check():
 from itertools import combinations
 S={s['id']:parse(s) for s in map(json.loads,open('sources.jsonl'))}
 P={p['id']:p for p in map(json.loads,open('evidence.jsonl'))};count=0
 for family in json.load(open('basis.json')).values():
  def changed(w):
   hits=set()
   for i in family['group']:
    A,D=S[i];p=P[i];assert set(w)==set(D)
    for k,v in w.items():
     assert (v in ('True','False'))==(D[k]=='Bool')
     if D[k]=='Int':assert Q(v).denominator==1
    yes=lambda t:truth(t,w)==(1<<len(t))-1
    y=yes(A)
    if y!=yes(S[p['twin']][0]):hits.add(i+'/swap')
    for u in p['slots']:
     for v in u['edited']:
      if y!=yes(alter(A,u,v)):hits.add(i+'/slot.%d=%s'%(u['slot'],v['value']))
    for k in range(len(A)):
     if y!=yes(A[:k]+A[k+1:]):hits.add(i+'/drop.%d'%k)
   return frozenset(hits)
  sets=[changed(w) for w in family['representatives']];U=set().union(*sets)
  assert len(set(sets))==family['distinct_sets']==len(sets) and len(U)==family['distinguishable']
  hits=[changed(t['input']) for t in family['probes']];n=family['minimum'];count+=n
  assert len(hits)==n and set().union(*hits)==U
  for x,t in zip(hits,family['probes']):assert sorted(x)==t['separates']
  if family['disjoint']:
   a=set(family['disjoint']);assert len(a)==n and a<=U and all(len(s&a)<=1 for s in sets)
  else:
   assert [list(k) for k in combinations(range(len(sets)),n-1)]==[v['indices']for v in family['one_short']]
   for v in family['one_short']:assert v['missed'] in U and not any(v['missed'] in sets[i] for i in v['indices'])
 print('panel witnesses and lower certificates replayed',count)
if __name__=='__main__':panel_check()
